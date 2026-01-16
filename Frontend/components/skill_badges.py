import streamlit as st

COLOR_MAP = {
    "green": "#16a34a",
    "red": "#dc2626",
    "blue": "#2563eb",
    "orange": "#ea580c",
    "gray": "#6b7280",
}

def render_skill_badges(skills, color="gray"):
    if not skills:
        st.write("_None_")
        return

    hex_color = COLOR_MAP.get(color, COLOR_MAP["gray"])

    badges_html = ""
    for skill in skills:
        badges_html += f"""
        <span style="
            display:inline-block;
            background-color:{hex_color}20;
            color:{hex_color};
            border-radius:999px;
            padding:4px 10px;
            margin:2px;
            font-size:12px;
            border:1px solid {hex_color}40;
        ">{skill}</span>
        """

    st.markdown(badges_html, unsafe_allow_html=True)
