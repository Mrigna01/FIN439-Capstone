# Capstone Locked Changed-Input Record handoff

## Publish the capstone baseline

In GitHub, create a new empty repository named `FIN439-Capstone` under your account. Leave the README, license, and .gitignore initialization options unchecked. If the repository is private, grant the instructional team access. Use the URL of this new **capstone** repository in the commands below.

```sh
cd ~/Documents/FIN439-Capstone
git remote -v
git check-ignore .env
git ls-files -- .env
git add -A -- .
git diff --cached --name-only
```

`git remote -v` should be empty at initial setup. `git check-ignore .env` should print `.env`, and `git ls-files -- .env` should print nothing. Review the staged diff locally and confirm it contains no credentials, private material, or unintended files. Then commit and publish the capstone baseline. Replace `YOUR-GITHUB-OWNER` with the owner you used when creating the repository.

```sh
git commit -m "Publish capstone baseline and validation evidence"
git remote add origin https://github.com/YOUR-GITHUB-OWNER/FIN439-Capstone.git
git push origin HEAD:main
git rev-parse HEAD
```

Open the new repository's `main` branch on GitHub and confirm that it shows this baseline commit.

## Capture the baseline before locking the prediction

The app can run the corporate-to-portfolio path without a new AI call. In **Manual fallback**, paste the original recorded JSON from the [genuine run](ai-amendment-evidence-template.md#actual-response-received) and confirm it against the unchanged fictional amendment. Use the same response and confirmation for both runs. The app recomputes the valuation from its local DUOL inputs and passes the output into sizing. The UI offers no valuation-input editor. For a corporate input already read by the model, the smallest setup is a local one-input edit in the capstone after locking the prediction. Restart Streamlit for each run and keep the archived inputs recoverable from Git.

Choose one independently editable input on the integrated path. Keep the quote evidence, other model inputs, ETF settings and amendment fixed. If your intended input has no independent entry point, establish and commit one deterministic override before locking the prediction and leave it at baseline for the baseline run. The current guard ties amendment values to their source quotes. Changing an extracted amendment value alone would test the validation gate, whereas testing a changed amendment with a passing extraction would require a new matching response.

With AI tools closed, record the unchanged baseline first. From the capstone folder, launch:

```sh
env -u GENAI_API_KEY .venv/bin/python -m streamlit run app.py
```

Save the baseline screenshot or report with the input and its units, component dates, displayed corporate and portfolio outputs, committee action, baseline commit, and timestamp. Keep the selected changed input unapplied.

## Write and publish your prediction with AI closed

Create `docs/capstone-locked-prediction.md` and fill in this template yourself:

```md
# Capstone Locked Changed-Input Prediction

Authored at (UTC):
Baseline Git commit and output location:
Run command or app path and settings:
Material input and file or control:
Baseline value, units, and convention:
Changed value, units, and convention:
Inputs held fixed:
Expected corporate output and direction:
Expected portfolio output and direction:
Relevant threshold and expected committee action:
My reasoning:
AI was closed while I wrote this prediction:
```

Stage the prediction and any saved baseline evidence. Use the actual baseline evidence path if you saved a separate file.

```sh
git add -- docs/capstone-locked-prediction.md
# If you saved a new baseline artifact, also run git add -- with its actual path.
git diff --cached --name-only
git commit -m "Lock my capstone changed-input prediction"
git push origin HEAD:main
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

Confirm that the first hash from `git ls-remote` matches `git rev-parse HEAD`. Open `https://github.com/YOUR-GITHUB-OWNER/FIN439-Capstone/commit/FULL-PREDICTION-SHA` in a browser and check that the prediction file and its filled-in contents are visible. Save that immutable commit URL. Wait for this verification before applying or running the change.

## Run and save the result after verification

Apply your one selected input change. Use the same launch command, settings and saved response. Capture the exact edit, execution time, corporate and portfolio outputs, binding limit or blocking reason where applicable, and committee action. Keep the prediction file intact. Save the changed-run output and any screenshot in a separate result record, link the baseline artifacts and prediction commit, and compare the actual directions and decision with your prediction. If they differ, record what you found when tracing the discrepancy. Preserve both the prediction and the actual result, then link them from the capstone validation record.
