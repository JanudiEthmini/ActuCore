import streamlit as st

from modules.dashboard import main_dashboard
from modules.policy import policy_management
from modules.premium import premium_calculator
from modules.claims import claims_analytics
from modules.about import about_page


# Page configuration
st.set_page_config(
    page_title="ActuCore | Insurance Analytics",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# SIDEBAR DESIGN
# =====================================

st.markdown("""
<style>

    [data-testid="stSidebar"] {
        background-color: #F1F5F9;
        border-right: 1px solid #E2E8F0;
    }

    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
        gap: 0.3rem;
    }

    [data-testid="stSidebar"] [data-testid="stButton"] button {
        background-color: transparent;
        color: #0F2742;
        border: none;
        border-radius: 8px;
        justify-content: flex-start;
        padding: 8px 12px;
        box-shadow: none;
    }

    [data-testid="stSidebar"] button p {
        color: #0F2742;
        font-size: 14px;
    }

    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {
        background-color: #E2E8F0;
    }

    [data-testid="stSidebar"] button[kind="primary"],
    [data-testid="stSidebar"] button[data-testid="stBaseButton-primary"] {
        background-color: #0F2742 !important;
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] button[kind="primary"] p,
    [data-testid="stSidebar"] button[data-testid="stBaseButton-primary"] p {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] hr {
        border-color: #CBD5E1;
    }

</style>
""", unsafe_allow_html=True)


# =====================================
# NAVIGATION STATE
# =====================================

if "actucore_menu" not in st.session_state:
    st.session_state["actucore_menu"] = "Dashboard"


def select_page(page_name):
    st.session_state["actucore_menu"] = page_name


# =====================================
# SIDEBAR CONTENT
# =====================================

with st.sidebar:

    st.markdown("""
        <h2 style="color:#0F2742; font-size:24px;">
            🛡️ ActuCore
        </h2>

        <p style="color:#64748B; font-size:14px;">
            Insurance Intelligence
        </p>
    """, unsafe_allow_html=True)

    st.divider()

    pages = [
        "Dashboard",
        "Policy Management",
        "Premium Calculator",
        "Claims Analytics",
        "About"
    ]

    for page in pages:

        st.button(
            page,
            key=f"nav_{page}",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state["actucore_menu"] == page
                else "secondary"
            ),
            on_click=select_page,
            args=(page,)
        )

    st.divider()

    st.caption("Version 1.0")
    st.caption("Actuarial Portfolio Project")


# =====================================
# PAGE NAVIGATION
# =====================================

menu = st.session_state["actucore_menu"]

if menu == "Dashboard":
    main_dashboard()

elif menu == "Policy Management":
    policy_management()

elif menu == "Premium Calculator":
    premium_calculator()

elif menu == "Claims Analytics":
    claims_analytics()

elif menu == "About":
    about_page()