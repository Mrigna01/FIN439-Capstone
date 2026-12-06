"""Streamlit interaction for the guarded amendment review."""

import streamlit as st

from amendment_ai import SOURCE, ReviewError, build_prompt, request_extraction, validate_extraction


def confirmed_terms():
    """Return verified sizing arguments only after explicit source confirmation."""
    st.markdown("**Generative AI amendment review**")
    st.caption("Fictional amendment for hypothetical paper review. Actual committee approval is separate.")
    st.text(SOURCE)
    route = st.selectbox("Extraction route", ("Purdue GenAI Studio API", "Manual fallback"),
                     key="amendment_route", on_change=st.session_state.pop,
                     args=("confirmed_amendment", None))
    with st.expander("Exact prompt for API and manual fallback"):
        st.code(build_prompt(), language=None)
    if route == "Purdue GenAI Studio API":
        if st.button("Extract terms with Purdue GenAI Studio"):
            st.session_state.pop("confirmed_amendment", None)
            st.session_state.pop("amendment_api_result", None)
            try:
                with st.spinner("Extracting amendment terms"):
                    st.session_state.amendment_api_result = request_extraction()
            except ReviewError as error:
                st.warning(str(error))
        result = st.session_state.get("amendment_api_result")
        if result is None:
            st.caption("Candidate sizing awaits a verified extraction. Manual fallback is available if the API fails.")
            return None
        raw, model, received = result
        st.caption(f"Purdue GenAI Studio · Model {model} · Received {received}")
        with st.expander("Actual API response"):
            st.code(raw, language="json")
    else:
        st.caption("Run the exact prompt in your AI tool, record its model and date, and paste the actual response.")
        raw = st.text_area("Paste the actual AI response", key="amendment_manual_response",
                           on_change=st.session_state.pop, args=("confirmed_amendment", None))

    if not raw.strip():
        return None
    try:
        record = validate_extraction(raw)
    except ReviewError as error:
        st.warning(f"DUOL candidate blocked. {error}")
        return None

    rows = [
        {"Term": "Paper-review authority", "Extracted": "Yes",
         "Verbatim quote": record["authority"]["quote"]},
        {"Term": "Direct-position cap", "Extracted": f"{record['position_cap']['value']}% of NAV",
         "Verbatim quote": record["position_cap"]["quote"]},
        {"Term": "NAV-loss budget", "Extracted": f"{record['loss_budget']['value']} bp of NAV",
         "Verbatim quote": record["loss_budget"]["quote"]},
        *({"Term": "Condition", "Extracted": "Required", "Verbatim quote": condition["quote"]}
          for condition in record["conditions"]),
    ]
    st.table(rows)
    if st.button("I verified all terms and conditions against the source. Size for paper review."):
        st.session_state.confirmed_amendment = (route, raw)
    if st.session_state.get("confirmed_amendment") != (route, raw):
        st.info("DUOL sizing is blocked pending your source confirmation.")
        return None
    return dict(authority=True, position_cap=float(record["position_cap"]["value"]) / 100,
                loss_budget=float(record["loss_budget"]["value"]) / 10_000)
