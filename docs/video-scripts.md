# Capstone recording guide

Record with your face on camera, enable transcripts, and upload each video to YouTube as Unlisted or Public. The segment lengths are planning targets. YouTube URLs, actual durations, final timestamps and corrected transcript links are pending. Speak the two opening statements in each outline. Keep the capstone draft decisions subject to your approval.

## Video 1 — How I built it with AI (maximum 6:00)

**Opening AI statement.** I used Codex to integrate my previous projects, build and test the review workflow, and draft materials. I used ChatGPT to extract terms from a fictional amendment through the app’s manual fallback.

**Opening ownership statement.** The analysis and the decision are mine. This is for education, not investment advice.

- **About 1 minute.** State the committee question and show the reused valuation and ETF engines. Explain the link from DUOL Low-case value to a paper position limit.
- **About 2 minutes.** Show the saved exact prompt and original ChatGPT response. Explain your question about the 25 bp denominator. Point to the words “total portfolio NAV” and say why you accepted the extraction. Show source confirmation and the 1.0606% paper result.
- **About 1½ minutes.** Explain what the guard checks and the difference between a genuine model response, authored test fixtures and the later live API smoke check. Mention that the live check stopped at extraction validation.
- **About 1 minute.** Describe your own AI-off prediction and the subsequent commit and run sequence using saved evidence. Close with what the AI contribution changed in the workflow.

## Video 2 — Technical overview (maximum 10:00)

**Opening AI statement.** I used Codex to build and test the integration and draft materials. I used ChatGPT to extract the fictional amendment terms for source confirmation.

**Opening ownership statement.** The analysis and the decision are mine. This is for education, not investment advice.

- **About 2 minutes.** Show README startup and the app layout. Distinguish valuation and quote date (September 21), ETF data endpoint (September 30), and the November 19 replay. Explain adjusted ETF prices versus the unadjusted stock close.
- **About 2 minutes.** Trace `duol/model.py` to `amendment.py` to the VT-funded size. Explain the three limits, the 25 bp whole-NAV denominator, the 75% reserve allocation and the funding hold.
- **About 2 minutes.** Trace `request_extraction()`, `validate_extraction()` and `confirmed_terms()`. Show how the adjusted-quote fixture blocks DUOL while ETF checks survive.
- **About 2½ minutes.** Show the immutable prediction and the saved changed-run screenshot. Explain the 74% to 72% gross-margin input, $106.33 low value, 28.84% downside, 0.8668% paper weight and unchanged action. Explain the scope of the observed checks. Use the captured results without changing the archived model input during recording.
- **About 1 minute.** Explain the 4.12% versus 5.50% forward screen and what evidence would be required for funded use.

## Video 3 — Committee presentation (maximum 8:00)

**First frame and opening.** Keep the Streamlit app running on screen with your face on camera while you speak both opening statements.

**Opening AI statement.** I used Codex to integrate and test this app and draft materials. I used ChatGPT to extract the hypothetical amendment terms and checked them against the source myself.

**Opening ownership statement.** The analysis and the decision are mine. This is for education, not investment advice.

- **About 1½ minutes.** Show the live default, 75% SGOV / 25% VT on paper, and the 4.12% forward result against 5.50%. Ask the committee to retain the ETF-only pilot and hold funding.
- **About 2 minutes.** Show the live hypothetical review by pasting the saved genuine JSON and confirming against the fictional text. State 23.57% downside, 1.0606% paper weight and 25 bp ($2,500) binding loss. Show that DUOL replaces VT and the scholarship reserve remains intact.
- **About 1½ minutes.** Use the saved stress screenshot and distinguish 0.8668% DUOL from the baseline candidate. Explain that the illustrative paper action held and that funded checks are unresolved.
- **About 2 minutes.** Ask separately for approval of supervised paper review. State the limits on use and the conditions for revisiting the financial action or withdrawing approval of the tool.

After recording, check captions for DUOL, SGOV, VT, NAV, FCFF, the numbers above, and the distinction between percentage points and basis points. Save or link the corrected transcripts and fill the manifest index.
