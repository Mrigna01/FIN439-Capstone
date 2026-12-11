# FIN 439 Capstone — Integrated Financial Analysis System

I used Codex to integrate my prior projects, build and test the app and its review controls, and draft materials. I used ChatGPT for the original manual amendment extraction and Purdue GenAI Studio for a separate restriction review.

The analysis and the decision are mine. This project is for education, not investment advice.

## The committee decision

**Financial action.** Retain the 75% SGOV / 25% VT ETF-only paper pilot and hold funding. Under a fictional DUOL amendment, the app can size a candidate for paper review after source confirmation. **System verdict.** Approve for supervised paper review within the demonstrated scope, with a separate review required before deployment or funded use. [Decision memo](docs/decision-memo.md)

| Evidence | Result |
|---|---|
| Default ETF pilot | 5.66% historical modeled net return and 75% eligible reserves. The fixed mix screens at 4.12% net on forward inputs against the 5.50% hurdle. |
| Confirmed fictional amendment | $114.20 Low-case value against a $149.42 unadjusted close, or 23.57% downside. Maximum 1.0606% DUOL, transferred from VT. The 25 bp ($2,500) NAV-loss budget binds. |
| Published locked stress | $106.33 Low-case value, 28.84% downside and 0.8668% maximum DUOL weight. The same loss budget binds and the illustrative action remains paper review. |

[Offline executed sizing output](data/amendment-output.md) · [Genuine manual run](docs/ai-amendment-evidence-template.md) · [Locked result](docs/capstone-locked-result.md)

## Run locally

Clone [FIN439-Capstone](https://github.com/Mrigna01/FIN439-Capstone) and open that folder in a terminal. Install Python 3.13 and put `python3.13` on PATH. The commands below are for macOS or Linux. On Windows PowerShell, create the environment with `py -3.13 -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1`, then use the same install and run commands.

```sh
python3.13 --version
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. **Historical** shows the ETF pilot and scholarship reserve checks. Switch to **Forward assumptions — illustrative** to see the fixed ETF pilot against the forward hurdle. Scroll to **DUOL Amendment Review** for the default action and frozen November 19, 2026 evidence replay.

To reproduce the already documented paper candidate without credentials, select **Manual fallback**, paste the JSON under **Actual response received** in the genuine manual run, then read the displayed clauses and confirm them against the fictional amendment. The app recomputes the DCF and sizing locally. The default ETF decision remains visible. [Saved ChatGPT response](docs/ai-amendment-evidence-template.md#actual-response-received)

### Purdue API or a new manual extraction

For the API, create a key in Purdue GenAI Studio under **Settings → Account → API Keys**, copy `.env.example` to the ignored local `.env`, and fill in `GENAI_API_KEY`. Set `GENAI_MODEL` if your account requires a model other than the default `gpt-oss:120b`. Import the settings with `set -a`, `source .env`, and `set +a` in the terminal before starting Streamlit. Select **Extract terms with Purdue GenAI Studio**. For the manual route, copy the exact prompt shown in the app into your AI tool and paste the actual response. Both routes use the same guard and explicit confirmation. [RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/)

## Reproduce and audit

With the environment active, run:

```sh
python -m unittest discover -s tests -v
python report.py --amendment
python report.py --forward
```

The amendment report is an offline calculation using fixed illustrative terms. The validation record identifies the genuine manual AI evidence, fixture tests, and locked record separately. [Validation and AI use](docs/validation-and-ai-use.md)

## Separate restriction review

Select **Additional treasurer restriction** under **Fictional amendment case**. In **Manual fallback**, paste the saved Purdue JSON under **Retained response for the demo** to display its interpretation and question. This is a replay of a genuine API response. The app verifies the quote and format and shows the model’s suggestions for human review. An unresolved treasurer judgment blocks sizing from this case, including after switching from a confirmed original case. Return to **Original amendment** and confirm its source terms to reproduce the documented sizing. [Genuine restriction review](docs/ai-restriction-review.md)

## Data provenance and redistribution

The frozen third-party inputs include Yahoo Finance quotes and Invesco capital-market assumptions. Yahoo Finance's data-provider notice prohibits redistribution. This repository has no documented separate redistribution permission for its Yahoo archives or the Invesco inputs. The checked-in data are a reproducibility record for the classroom analysis, and public reuse of those data requires permission or replacement with appropriately licensed inputs. [Yahoo Finance data notice](https://help.yahoo.com/kb/finance/article-exchanges-data-delays-sln2310.html) · [Forward input provenance](data/forward-assumptions.json)

## Model, data and reuse

Project 1 supplies the frozen DUOL FCFF model, five working CSVs, and raw closing-price archives. The September 21, 2026 DCF uses June 30 financials and August month-end beta inputs. The app verifies the $149.42 unadjusted close against both archived sources. Project 2 supplies the ETF grid, scholarship checks and forward comparison. ETF estimates use USD adjusted monthly closes through September 30, retrieved October 22. The historical ETF decision is dated November 17 and the broader replay is dated November 19. [Project 1 commit](https://github.com/Mrigna01/Duolingo-research-project/tree/f8af46b) · [Project 1 source map](https://github.com/Mrigna01/Duolingo-research-project/blob/f8af46b/docs/sources.md) · [Project 2 commit](https://github.com/Mrigna01/FIN439-Campus-Reserve/commit/463184effb38276722e7e81398e39d625860256c)

The DUOL downside is the positive gap from the close to the Low-case value, as a fraction of the close. The smallest of available VT, the direct cap and the NAV-loss limit sets paper size. The model holds other assets flat in the stress and keeps DUOL outside scholarship payment funding. The AI extracts proposed authority, caps and conditions from the supported fictional text. Code checks quotes, values, units and coverage before requesting source confirmation. The manifest identifies the API call and guard. [Submission manifest](docs/submission-manifest.md) · [Recording guide](docs/video-scripts.md) · [Launch-post draft](docs/launch-post.md)
