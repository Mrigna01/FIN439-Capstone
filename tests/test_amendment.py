from dataclasses import replace
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

import requests

from amendment_ai import ENDPOINT, SOURCE, build_prompt, request_extraction
from amendment import load_close, low_valuation, review
from amendment_ai_ui import ORIGINAL_CASE, REVIEW_CASE
from amendment_review_case import ADDITIONAL_PASSAGE, EXTENDED_SOURCE, build_review_prompt, validate_review_finding
from campus import run
from operations import load_evidence

APP = str(Path(__file__).resolve().parents[1] / "app.py")
# Hand-written fixture for routine tests. This is not a model response or course AI evidence.
FIXTURE = (Path(__file__).parent / "fixtures/amendment-extraction.json").read_text()
CONFIRM = "I verified all terms and conditions against the source. Size for paper review."
EXTRACT = "Extract terms with Purdue GenAI Studio"


def button(app, label):
    return next(widget for widget in app.button if widget.label == label)


def paste_fixture(app, raw=FIXTURE):
    next(widget for widget in app.selectbox if widget.label == "Extraction route").set_value(
        "Manual fallback").run()
    app.text_area[0].set_value(raw).run()


def rendered(app):
    return "\n".join(item.value for item in app.markdown)


class AmendmentTests(unittest.TestCase):
    def test_frozen_valuation_and_raw_close(self):
        self.assertAlmostEqual(low_valuation()["value_per_share"], 114.20002291876324, places=9)
        self.assertEqual(load_close().price, 149.42)

    def test_default_blocks_with_unset_terms(self):
        app = AppTest.from_file(APP, default_timeout=15).run()
        self.assertFalse(app.exception)
        self.assertNotIn(CONFIRM, [widget.label for widget in app.button])
        self.assertIn("Default committee action", rendered(app))
        self.assertIn("amendment authority is off", rendered(app))
        self.assertIn("direct-position cap is unset", rendered(app))
        self.assertIn("NAV-loss budget is unset", rendered(app))
        self.assertNotIn("Maximum paper weight", rendered(app))

    def test_adjusted_quote_blocks_candidate_and_preserves_etf(self):
        app = AppTest.from_file(APP, default_timeout=15).run()
        etf, checks = app.table[0].value.copy(), app.table[1].value.copy()
        paste_fixture(app)
        button(app, CONFIRM).click().run()
        self.assertIn("Maximum paper weight", rendered(app))
        adjusted = replace(load_close(), basis="adjusted close")
        with patch("amendment.load_close", return_value=adjusted):
            app.run()
        self.assertFalse(app.exception)
        self.assertTrue(etf.equals(app.table[0].value))
        self.assertTrue(checks.equals(app.table[1].value))
        self.assertIn("requires a USD/share unadjusted close", app.warning[-1].value)
        self.assertNotIn("Maximum paper weight", rendered(app))

    def test_illustrative_review_renders_nav_budget_binding(self):
        app = AppTest.from_file(APP, default_timeout=15).run()
        with patch("amendment.review", wraps=review) as sizing:
            paste_fixture(app)
            self.assertNotIn("Maximum paper weight", rendered(app))
            self.assertTrue(app.info)
            self.assertTrue(all(not call.kwargs.get("authority") for call in sizing.call_args_list))
            button(app, CONFIRM).click().run()
            self.assertTrue(sizing.call_args.kwargs["authority"])
        self.assertFalse(app.exception)
        output = rendered(app)
        self.assertIn("Keep the ETF-only paper pilot", output)
        self.assertIn("Bring the illustrative DUOL allocation", output)
        self.assertIn("Binding limit: NAV-loss budget", output)
        self.assertIn("25.00 bp", output)
        self.assertIn("4.12% net", output)
        self.assertIn("Unresolved for the amended allocation", output)
        row = app.table[-1].value.iloc[-1]
        self.assertEqual((row["SGOV"], row["VT"], row["DUOL"]),
                         ("75.0000%", "23.9394%", "1.0606%"))

    def test_direct_position_cap_and_vt_availability_can_bind(self):
        weights = run()["mixes"]["Constrained"]["weights"]
        funds = load_evidence()["funds"]
        small = review(weights, funds, authority=True, position_cap=.005, loss_budget=.0025)
        self.assertEqual(small["candidate"]["binding"], ("Direct-position cap",))
        self.assertEqual(small["candidate"]["weights"]["DUOL"], .005)
        limited = review((.99, 0., 0., .01), funds, authority=True, position_cap=.02, loss_budget=.05)
        self.assertEqual(limited["candidate"]["binding"], ("Available VT weight",))
        self.assertEqual(limited["candidate"]["weights"]["VT"], 0.)


    def test_invalid_fixture_variants_never_allow_confirmation(self):
        variants = [
            ("unsupported quote", lambda d: d["position_cap"].update(quote="Unsupported.")),
            ("incorrect units", lambda d: d["loss_budget"].update(unit="percent_nav")),
            ("missing term", lambda d: d.update(loss_budget=None, missing=["loss_budget"])),
            ("flagged contradiction", lambda d: d["conflicts"].append(
                {"term": "position_cap", "quotes": ["First clause.", "Conflicting clause."]})),
            ("source contradiction", lambda d: d["position_cap"].update(value=3)),
            ("missing condition", lambda d: d["conditions"].pop()),
            ("out of bounds", lambda d: d["loss_budget"].update(value=10_001)),
        ]
        app = AppTest.from_file(APP, default_timeout=15).run()
        etf = app.table[0].value.copy()
        for label, adjust in variants:
            with self.subTest(label=label):
                data = json.loads(FIXTURE)
                adjust(data)
                paste_fixture(app, json.dumps(data))
                self.assertFalse(app.exception)
                self.assertTrue(etf.equals(app.table[0].value))
                self.assertIn("DUOL candidate blocked", app.warning[-1].value)
                self.assertNotIn(CONFIRM, [widget.label for widget in app.button])
                self.assertNotIn("Maximum paper weight", rendered(app))

    def test_undisclosed_source_conflict_blocks(self):
        app = AppTest.from_file(APP, default_timeout=15).run()
        extra = "\n\nA direct holding in DUOL may occupy at most 1% of total portfolio NAV."
        with patch("amendment_ai.SOURCE", SOURCE + extra):
            paste_fixture(app)
        self.assertIn("potential conflict", app.warning[-1].value)
        self.assertNotIn(CONFIRM, [widget.label for widget in app.button])

    def test_new_paste_invalidates_confirmation(self):
        app = AppTest.from_file(APP, default_timeout=15).run()
        paste_fixture(app)
        button(app, CONFIRM).click().run()
        self.assertIn("Maximum paper weight", rendered(app))
        app.text_area[0].set_value(FIXTURE + " ").run()
        self.assertNotIn("Maximum paper weight", rendered(app))
        self.assertTrue(app.info)

    def test_missing_credentials_preserve_offline_baseline(self):
        with patch.dict("os.environ", {"GENAI_API_KEY": ""}), patch("amendment_ai.requests.post") as post:
            app = AppTest.from_file(APP, default_timeout=15).run()
            etf = app.table[0].value.copy()
            button(app, EXTRACT).click().run()
        post.assert_not_called()
        self.assertTrue(etf.equals(app.table[0].value))
        self.assertIn("credentials are unavailable", app.warning[-1].value)
        self.assertNotIn("Maximum paper weight", rendered(app))

    def test_api_failure_clears_confirmed_result_and_enables_fallback(self):
        app = AppTest.from_file(APP, default_timeout=15).run()
        with patch.dict("os.environ", {"GENAI_API_KEY": "fixture-key"}), patch(
            "amendment_ai.requests.post"
        ) as post:
            post.return_value.status_code = 200
            post.return_value.json.return_value = {
                "choices": [{"message": {"content": FIXTURE}}], "model": "fixture-model"
            }
            button(app, EXTRACT).click().run()
            self.assertNotIn("Maximum paper weight", rendered(app))
            button(app, CONFIRM).click().run()
            self.assertIn("Maximum paper weight", rendered(app))
            post.side_effect = requests.Timeout("fixture-key")
            button(app, EXTRACT).click().run()
        self.assertIn("request failed", app.warning[-1].value)
        self.assertNotIn("fixture-key", app.warning[-1].value)
        self.assertNotIn("Maximum paper weight", rendered(app))
        paste_fixture(app)
        self.assertNotIn("Maximum paper weight", rendered(app))
        button(app, CONFIRM).click().run()
        self.assertIn("Maximum paper weight", rendered(app))

    def test_provider_request_uses_exact_prompt_and_bearer(self):
        with patch.dict("os.environ", {"GENAI_API_KEY": "fixture-key", "GENAI_MODEL": "fixture-model"}), patch(
            "amendment_ai.requests.post"
        ) as post:
            post.return_value.status_code = 200
            post.return_value.json.return_value = {"choices": [{"message": {"content": FIXTURE}}]}
            raw, model, _ = request_extraction()
        self.assertEqual(raw, FIXTURE)
        self.assertEqual(model, "fixture-model")
        self.assertEqual(post.call_args.args, (ENDPOINT,))
        request = post.call_args.kwargs
        self.assertEqual(request["headers"]["Authorization"], "Bearer fixture-key")
        self.assertEqual(request["json"]["messages"], [{"role": "user", "content": build_prompt()}])
        self.assertFalse(request["allow_redirects"])


class RestrictionCaseTests(unittest.TestCase):
    # Handwritten fixture. This is not an AI observation.
    FINDING = {
        "quote": ADDITIONAL_PASSAGE,
        "interpretation": "The treasurer must review payment impact before agenda placement.",
        "review_question": "Has the treasurer evaluated the next scheduled payout?",
    }

    def test_switching_from_confirmed_original_keeps_restricted_candidate_blocked(self):
        app = AppTest.from_file(APP, default_timeout=30).run()
        paste_fixture(app)
        button(app, CONFIRM).click().run()
        self.assertIn("1.0606%", rendered(app))
        selector = lambda: next(w for w in app.selectbox if w.label == "Fictional amendment case")
        selector().set_value(REVIEW_CASE).run()
        self.assertNotIn("Maximum paper weight", rendered(app))
        etf = app.table[0].value.copy()
        app.text_area[0].set_value(json.dumps(self.FINDING)).run()
        self.assertFalse(app.exception)
        self.assertTrue(etf.equals(app.table[0].value))
        self.assertIn(self.FINDING["review_question"], [item.value for item in app.text])
        self.assertTrue(any("sizing is blocked" in item.value for item in app.warning))
        self.assertNotIn(CONFIRM, [w.label for w in app.button])
        self.assertNotIn("Maximum paper weight", rendered(app))
        selector().set_value(ORIGINAL_CASE).run()
        self.assertNotIn("Maximum paper weight", rendered(app))

    def test_exact_whole_source_quote_displays_only_the_additional_passage(self):
        raw = json.dumps({**self.FINDING, "quote": EXTENDED_SOURCE})
        finding = validate_review_finding(raw)
        self.assertTrue(finding["quoted_full_source"])
        self.assertEqual(finding["quote"], ADDITIONAL_PASSAGE)
        self.assertEqual(json.loads(raw)["quote"], EXTENDED_SOURCE)

    def test_invalid_quote_and_extra_authority_are_rejected(self):
        app = AppTest.from_file(APP, default_timeout=30).run()
        next(w for w in app.selectbox if w.label == "Fictional amendment case").set_value(REVIEW_CASE).run()
        for finding in ({**self.FINDING, "quote": "An invented clause."},
                        {**self.FINDING, "authority": True}):
            with self.subTest(finding=finding):
                paste_fixture(app, json.dumps(finding))
                self.assertTrue(any("finding rejected" in item.value for item in app.warning))
                self.assertNotIn(CONFIRM, [w.label for w in app.button])

    def test_restriction_api_uses_its_own_prompt_and_cannot_grant_sizing(self):
        app = AppTest.from_file(APP, default_timeout=30).run()
        next(w for w in app.selectbox if w.label == "Fictional amendment case").set_value(REVIEW_CASE).run()
        with patch("amendment_ai_ui.request_extraction", return_value=(
            json.dumps(self.FINDING), "fixture-model", "fixture-time"
        )) as request:
            button(app, EXTRACT).click().run()
        request.assert_called_once_with(build_review_prompt())
        self.assertIn(self.FINDING["interpretation"], [item.value for item in app.text])
        self.assertNotIn(CONFIRM, [w.label for w in app.button])
        self.assertNotIn("Maximum paper weight", rendered(app))
