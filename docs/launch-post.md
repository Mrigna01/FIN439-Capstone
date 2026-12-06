# Launch-post draft — What changes when a valuation reaches the portfolio?

I used Codex to integrate my Duolingo valuation and scholarship reserve projects, build and test the review controls, and draft this post. I used ChatGPT to extract terms from a fictional investment mandate amendment through the app’s manual fallback.

The analysis and the decision are mine. This project is for education, not investment advice.

In my FIN 439 capstone, I built a Streamlit app around a question a scholarship committee could ask. If we are already testing an ETF portfolio on paper, how much room could we make for a direct equity holding without asking the scholarship reserve to take on that risk? The example uses a fictional $1 million reserve and Duolingo as the proposed holding. The committee has two decisions to make. One concerns the allocation. The other concerns how much authority to give the tool that produced it.

## Start with the scholarship reserve

The historical portfolio screen favors 75% SGOV and 25% VT for a paper pilot. The model estimates a 5.66% net annual return from the historical sample, with 75% of the portfolio in reserve-eligible holdings. On the November 19 forward assumptions, the same fixed allocation screens at 4.12% net against a 5.50% annual hurdle. The portfolio can serve as a paper baseline while the treasurer verifies the funding case. The app keeps the historical screen, the forward assumptions and the scholarship payment illustration visible because each answers a different question.

A direct stock position needs an explicit change in mandate. In the fictional amendment, any DUOL weight comes from VT, leaving SGOV and the scholarship payment funding in place. The hypothetical terms set a 2% direct-position cap and a Low-case loss budget of 25 basis points of total portfolio NAV. Those two limits can produce different answers about the amount the committee should consider.

## Connect the valuation to a position size

I reused the Duolingo cash-flow model from my first project and the reserve portfolio engine from my second. The app reruns the Low case and checks the price basis before it sizes the holding. The frozen valuation produces $114.20 per share against a $149.42 unadjusted September 21 close. Marking DUOL down to that value, with the other holdings held flat, produces a 23.57% downside estimate for the stock under that scenario.

The app takes the smallest of three limits: available VT weight, the direct-position cap, and the weight that would use the NAV-loss budget in the scenario. The loss budget binds, so the maximum hypothetical paper weight is 1.0606% DUOL. VT declines to 23.9394%, and the marked loss is $2,500, or 25 basis points of the full portfolio. This is a conditional loss estimate for one scenario. The result tells the committee how much exposure fits under the stated rule.

## Check the amendment before applying the numbers

The generative AI feature turns ordinary prose into proposed terms the app can verify. It extracts authority, caps and conditions and supplies a verbatim quote for each claim. The guard checks source coverage, meanings, values, units and bounds. The user confirms the displayed terms against the amendment before sizing is enabled.

Purdue API credentials were unavailable for my documented run, so I used the exact prompt in ChatGPT and pasted its response into the app. I checked the denominator behind the 25 basis points. The amendment explicitly used total portfolio NAV, so I accepted the extraction as returned. That denominator is what lets the model translate a stock-level mark-down into a portfolio-level position limit. The saved prompt, response and screenshot let a reviewer follow the decision from the original sentence to the paper allocation.

## Lock the prediction before running the change

For the capstone test, I wrote my prediction with AI closed and committed it before execution. I changed the 2030 gross-margin base input from 74% to 72% while holding the quote and amendment fixed. The DUOL Low-case value fell to $106.33 and the modeled downside rose to 28.84%. The maximum paper weight fell to 0.8668% of NAV. The loss budget still bound and the proposal remained eligible for paper review. The test links an operating driver to the size the committee would see. The screenshots support the displayed screens, while liquidity, account permissions, turnover and the amended portfolio’s annual return remain open.

My proposed financial action is to retain the ETF-only paper pilot and hold funding. My proposed system verdict is to approve supervised paper review within the demonstrated scope. I would revisit those decisions with refreshed forward estimates, an approved mandate and verified execution evidence, or withdraw paper-use approval if a guard or reproduction check failed. The committee can inspect the underlying valuation, see which limit binds and ask what would change the result before it decides whether to act.

[Capstone repository](https://github.com/Mrigna01/FIN439-Capstone) · [Published locked-test evidence](https://github.com/Mrigna01/FIN439-Capstone/commit/1d5c4443fdc8dc9647237946e07ba6880dc478a4)
