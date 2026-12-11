# Capstone recording guide

Record with your face on camera, enable transcripts, and upload each video to YouTube as Unlisted or Public. The segment lengths are planning targets. The [submission manifest](submission-manifest.md) lists the recorded videos, actual durations, evidence timestamps and corrected transcript links. Speak the two opening statements in each outline.

## Video 1 — How I built it with AI (maximum 6:00)

**Opening AI statement.** I used Codex to integrate my prior projects, build and test the app and its review controls, and draft materials. I used ChatGPT for the original manual amendment extraction and Purdue GenAI Studio for a separate restriction review.

**Opening ownership statement.** The analysis and the decision are mine. This is for education, not investment advice.

1. **Opening and scope (0:00–0:45 planned).** Speak both statements. In the running app, show the default 75% SGOV / 25% VT paper pilot and funding hold. Explain that Codex helped connect the valuation and portfolio engines.
2. **Original manual run (0:45–2:10).** Under **DUOL Amendment Review**, choose **Original amendment** and **Manual fallback**. Paste the original saved ChatGPT JSON. Point to the quote with “25 basis points of total portfolio NAV.” Explain your documented denominator check and acceptance. Confirm on screen and show **1.0606% DUOL**, **25 bp ($2,500)** and paper review only.
3. **Separate ambiguous restriction (2:10–4:30).** Switch **Fictional amendment case** to **Additional treasurer restriction**. Select **Manual fallback** and paste the retained Purdue API response from the restriction evidence file. Say that this is a replay of actual Purdue output. Read the exact passage and the model’s interpretation and question. Explain that you agreed with the treasurer’s role and revised the question to stay within the clause’s scope. Read your revised question: “Has the treasurer assessed whether the proposed allocation could affect the next scholarship payment?” Show that the warning persists, the app offers no sizing confirmation, and the ETF baseline remains. Show that the raw response quoted the whole amendment. The guard matches that text verbatim and displays the added passage for review.
4. **Close (4:30–5:30).** The model interprets wording and proposes a question for a human. The guard checks quote attribution and shape. Deterministic policy keeps the unresolved case from sizing. State the two approved recommendations. Keep the original human denominator check, the separate Purdue response, and authored fixtures distinct.

## Video 2 — Technical overview (maximum 10:00)

**Opening AI statement.** I used Codex to integrate my prior projects, build and test the app and its review controls, and draft materials. I used ChatGPT for the original manual amendment extraction and Purdue GenAI Studio for a separate restriction review.

**Opening ownership statement.** The analysis and the decision are mine. This is for education, not investment advice.

- **About 2 minutes.** Show README startup and the app layout. Distinguish valuation and quote date (September 21), ETF data endpoint (September 30), and the November 19 replay. Explain adjusted ETF prices versus the unadjusted stock close.
- **About 2 minutes.** Trace `duol/model.py` to `amendment.py` to the VT-funded size. Explain the three limits, the 25 bp whole-NAV denominator, the 75% reserve allocation and the funding hold.
- **About 2 minutes.** Trace `request_extraction()`, `validate_extraction()` and `confirmed_terms()`. Show how the adjusted-quote fixture blocks DUOL while ETF checks survive.
- **About 2½ minutes.** Show the immutable prediction and the saved changed-run screenshot. Explain the 74% to 72% gross-margin input, $106.33 low value, 28.84% downside, 0.8668% paper weight and unchanged action. Explain the scope of the observed checks. Use the captured results without changing the archived model input during recording.
- **About 1 minute.** Explain the 4.12% versus 5.50% forward screen and what evidence would be required for funded use.

## Video 3 — Committee presentation (maximum 8:00)

**First frame and opening.** Keep the Streamlit app running on screen with your face on camera while you speak both opening statements.

**Opening AI statement.** I used Codex to integrate my prior projects, build and test the app and its review controls, and draft materials. I used ChatGPT for the original manual amendment extraction and Purdue GenAI Studio for a separate restriction review.

**Opening ownership statement.** The analysis and the decision are mine. This is for education, not investment advice.

- **About 1½ minutes.** Show the live default, 75% SGOV / 25% VT on paper, and the 4.12% forward result against 5.50%. Ask the committee to retain the ETF-only pilot and hold funding.
- **About 2 minutes.** Show the live hypothetical review by pasting the saved genuine JSON and confirming against the fictional text. State 23.57% downside, 1.0606% paper weight and 25 bp ($2,500) binding loss. Show that DUOL replaces VT and the scholarship reserve remains intact.
- **About 1½ minutes.** Use the saved stress screenshot and distinguish 0.8668% DUOL from the baseline candidate. Explain that the illustrative paper action held and that funded checks are unresolved.
- **About 2 minutes.** Ask separately for approval of supervised paper review. State the limits on use and the conditions for revisiting the financial action or withdrawing approval of the tool.

After recording, check captions for DUOL, SGOV, VT, NAV, FCFF, the numbers above, and the distinction between percentage points and basis points. Save or link the corrected transcripts and fill the manifest index.
