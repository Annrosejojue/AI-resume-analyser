import streamlit as st
import pandas as pd

def render_skill_chart(matched: int, missing: int):
    data = {
        "Category": ["Matched Skills", "Missing Skills"],
        "Count": [matched, missing],
    }
    df = pd.DataFrame(data)

    st.bar_chart(
        df.set_index("Category"),
        height=300
    )
