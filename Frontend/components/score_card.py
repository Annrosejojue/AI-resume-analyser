import streamlit as st

def render_score_card(score: float):
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        if score >= 80:
            color = "🟢"
            message = "Excellent match"
        elif score >= 60:
            color = "🟡"
            message = "Good match"
        elif score >= 40:
            color = "🟠"
            message = "Moderate match"
        else:
            color = "🔴"
            message = "Low match"

        st.metric(
            label="Resume Match Score",
            value=f"{score:.2f} / 100",
            delta=None
        )
        st.write(f"{color} {message}")
