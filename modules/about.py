import streamlit as st


# =====================================
# ACTUCORE COLOUR PALETTE
# =====================================

NAVY = "#0A2239"
ACCENT_BLUE = "#2589E8"
SECONDARY_BLUE = "#1D4ED8"
COMPARISON_BLUE = "#3B82F6"
TEXT_PRIMARY = "#0F2742"
TEXT_MUTED = "#64748B"
SURFACE = "#F4F7FA"
WHITE = "#FFFFFF"
BORDER = "#DCE4EC"


def about_page():

    # =====================================
    # PAGE STYLING
    # =====================================

    st.markdown("""
    <style>

        .about-header {
            background: #0A2239;
            color: #FFFFFF;
            padding: 28px;
            border-radius: 12px;
            margin-bottom: 24px;
            border-left: 5px solid #2589E8;
        }

        .about-header h1 {
            color: #FFFFFF;
            font-size: 30px;
            margin-bottom: 5px;
        }

        .about-header p {
            color: #DCE4EC;
            font-size: 15px;
        }

        .about-card {
            background-color: #F4F7FA;
            border: 1px solid #DCE4EC;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 15px;
            color: #0F2742;
        }

        .about-card h3 {
            color: #0A2239;
            font-size: 19px;
            margin-top: 0;
        }

        .about-card p {
            color: #64748B;
            font-size: 14px;
        }

        .tech-badge {
            display: inline-block;
            background-color: #E8F2FD;
            color: #1D4ED8;
            padding: 8px 14px;
            margin: 5px;
            border-radius: 6px;
            font-size: 14px;
            font-weight: 600;
        }

        .developer-card {
            background-color: #F4F7FA;
            border: 1px solid #DCE4EC;
            border-left: 5px solid #2589E8;
            border-radius: 10px;
            padding: 24px;
            margin-bottom: 15px;
        }

        .developer-card h2 {
            color: #0A2239;
            margin-bottom: 8px;
            font-size: 24px;
        }

        .developer-card p {
            color: #64748B;
            margin-bottom: 5px;
            font-size: 15px;
        }

    </style>
    """, unsafe_allow_html=True)


    # =====================================
    # PAGE HEADER
    # =====================================

    st.markdown("""
        <div class="about-header">
            <h1>About ActuCore</h1>
            <p>Actuarial Insurance Management System</p>
            <p>Version 1.0 | Actuarial Portfolio Project</p>
        </div>
    """, unsafe_allow_html=True)

    st.write(
        "ActuCore is an educational actuarial analytics "
        "platform developed to demonstrate the practical "
        "application of financial mathematics, insurance "
        "principles and Python programming."
    )

    st.divider()


    # =====================================
    # PROJECT INFORMATION TABS
    # =====================================

    tab1, tab2, tab3 = st.tabs([
        "Project Overview",
        "Actuarial Methodology",
        "Technologies"
    ])


    # =====================================
    # TAB 1 - PROJECT OVERVIEW
    # =====================================

    with tab1:

        st.subheader("Project Objectives")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("""
                <div class="about-card">
                    <h3>Policy Management</h3>
                    <p>
                        Register, organise, search and manage
                        insurance policy records using SQLite.
                    </p>
                </div>
            """, unsafe_allow_html=True)

            st.markdown("""
                <div class="about-card">
                    <h3>Claims Analytics</h3>
                    <p>
                        Monitor reported claims, paid claims
                        and outstanding claim amounts.
                    </p>
                </div>
            """, unsafe_allow_html=True)

        with col2:

            st.markdown("""
                <div class="about-card">
                    <h3>Premium Calculator</h3>
                    <p>
                        Calculate illustrative insurance premiums
                        using actuarial pricing principles.
                    </p>
                </div>
            """, unsafe_allow_html=True)

            st.markdown("""
                <div class="about-card">
                    <h3>Portfolio Dashboard</h3>
                    <p>
                        Visualise insurance portfolio performance
                        through interactive analytical charts.
                    </p>
                </div>
            """, unsafe_allow_html=True)


    # =====================================
    # TAB 2 - ACTUARIAL METHODOLOGY
    # =====================================

    with tab2:

        st.subheader("Actuarial Concepts")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                '<div class="about-card">'
                '<h3>Insurance Pricing</h3>'
                '<ul>'
                '<li>Claim frequency</li>'
                '<li>Claim severity</li>'
                '<li>Pure premium</li>'
                '<li>Risk loading</li>'
                '</ul>'
                '</div>',
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                '<div class="about-card">'
                '<h3>Financial Analysis</h3>'
                '<ul>'
                '<li>Expense loading</li>'
                '<li>Target profit margin</li>'
                '<li>Gross premium</li>'
                '<li>Outstanding claims</li>'
                '<li>Loss ratio</li>'
                '</ul>'
                '</div>',
                unsafe_allow_html=True
            )

        st.subheader("Actuarial Formula Library")

        with st.container(border=True):

            st.markdown("#### 1. Claim Frequency")

            st.latex(
                r"\text{Frequency} = "
                r"\frac{\text{Number of Claims}}{\text{Exposure}}"
            )

        with st.container(border=True):

            st.markdown("#### 2. Claim Severity")

            st.latex(
                r"\text{Severity} = "
                r"\frac{\text{Total Claim Amount}}"
                r"{\text{Number of Claims}}"
            )

        with st.container(border=True):

            st.markdown("#### 3. Pure Premium")

            st.latex(
                r"PP = \text{Frequency} \times \text{Severity}"
            )

        with st.container(border=True):

            st.markdown("#### 4. Risk Loading")

            st.latex(
                r"RL = PP \times r"
            )

            st.caption("r = Risk loading rate")

        with st.container(border=True):

            st.markdown("#### 5. Gross Premium")

            st.latex(
                r"GP = \frac{PP + RL}{1-e-p}"
            )

            st.caption(
                "e = Expense rate | p = Target profit margin"
            )

        with st.container(border=True):

            st.markdown("#### 6. Expense Loading")

            st.latex(
                r"\text{Expense Loading} = GP \times e"
            )

        with st.container(border=True):

            st.markdown("#### 7. Profit Allowance")

            st.latex(
                r"\text{Profit Allowance} = GP \times p"
            )

        with st.container(border=True):

            st.markdown("#### 8. Outstanding Claims")

            st.latex(
                r"\text{Outstanding Claims} = "
                r"\text{Reported Claims} - \text{Paid Claims}"
            )

        with st.container(border=True):

            st.markdown("#### 9. Illustrative Loss Ratio")

            st.latex(
                r"LR = "
                r"\frac{\text{Reported Claim Amount}}"
                r"{\text{Earned Premium}} \times 100"
            )

            st.caption(
                "Educational approximation excluding "
                "IBNR and reserve adjustments."
            )

    # =====================================
    # TAB 3 - TECHNOLOGIES
    # =====================================

    with tab3:

        st.subheader("Technology Stack")

        st.markdown(
            '<div class="about-card">'
            '<span class="tech-badge">Python</span>'
            '<span class="tech-badge">Streamlit</span>'
            '<span class="tech-badge">SQLite</span>'
            '<span class="tech-badge">Pandas</span>'
            '<span class="tech-badge">Plotly</span>'
            '<span class="tech-badge">Visual Studio Code</span>'
            '</div>',
            unsafe_allow_html=True
        )

    st.divider()


    # =====================================
    # ABOUT THE DEVELOPER
    # =====================================

    st.subheader("About the Developer")

    st.markdown(
        '<div class="developer-card">'
        '<h2>Janudi Ethmini L.</h2>'
        '<p>Financial Mathematics and Applied Statistics Undergraduate</p>'
        '<p>Sri Lanka Institute of Information Technology (SLIIT)</p>'
        '<p style="color:#1D4ED8; font-weight:600;">Aspiring Actuary</p>'
        '</div>',
        unsafe_allow_html=True
    )


    # =====================================
    # EDUCATIONAL DISCLAIMER
    # =====================================

    st.warning(
        "This application uses simplified actuarial models "
        "and hypothetical data for educational purposes. "
        "It is not intended for commercial insurance pricing."
    )

    st.caption(
        "ActuCore | Version 1.0 | Actuarial Portfolio Project"
    )