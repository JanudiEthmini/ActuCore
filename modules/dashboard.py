import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

from pathlib import Path


# =====================================
# ACTUCORE COLOUR PALETTE
# =====================================

NAVY = "#0A2239"
ACCENT_BLUE = "#2589E8"
SECONDARY_BLUE = "#1D4ED8"
COMPARISON_BLUE = "#3B82F6"
LIGHT_BLUE = "#93C5FD"

TEXT_PRIMARY = "#0F2742"
TEXT_MUTED = "#64748B"

SURFACE = "#F4F7FA"
WHITE = "#FFFFFF"
BORDER = "#DCE4EC"


INSURANCE_COLORS = {
    "Life": NAVY,
    "Health": ACCENT_BLUE,
    "Motor": SECONDARY_BLUE,
    "Property": LIGHT_BLUE
}


STATUS_COLORS = {
    "Active": NAVY,
    "Inactive": ACCENT_BLUE,
    "Expired": BORDER
}


CLAIM_COLORS = {
    "Paid": ACCENT_BLUE,
    "Outstanding": LIGHT_BLUE
}


# =====================================
# DATABASE LOCATION
# =====================================

DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "actucore.db"
)


# =====================================
# MAIN DASHBOARD FUNCTION
# =====================================

def main_dashboard():

    # =====================================
    # PAGE STYLING
    # =====================================

    st.markdown("""
    <style>

        /* Main background */
        .stApp {
            background-color: #FFFFFF;
        }

        /* Dashboard headings */
        [data-testid="stMain"] h1,
        [data-testid="stMain"] h2,
        [data-testid="stMain"] h3,
        [data-testid="stMain"] h4 {
            color: #0A2239;
        }

        /* KPI metric cards */
        [data-testid="stMetric"] {
            background-color: #F4F7FA;
            border-color: #DCE4EC;
        }

        /* Metric values */
        [data-testid="stMetricValue"] {
            color: #0A2239;
        }

        /* Metric labels */
        [data-testid="stMetricLabel"] p {
            color: #64748B;
        }

        /* Captions */
        [data-testid="stMain"] [data-testid="stCaptionContainer"] {
            color: #64748B;
        }

        /* Dividers */
        [data-testid="stMain"] hr {
            border-color: #DCE4EC;
        }

        /* Chart container borders */
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #DCE4EC;
        }

    </style>
    """, unsafe_allow_html=True)


    st.title("Portfolio Overview")

    st.caption(
        "Insurance performance and actuarial analytics"
    )


    # =====================================
    # 1. LOAD DATABASE INFORMATION
    # =====================================

    conn = sqlite3.connect(DB_PATH)

    policies = pd.read_sql_query(
        "SELECT * FROM policies",
        conn
    )

    claims = pd.read_sql_query(
        "SELECT * FROM claims",
        conn
    )

    conn.close()


    # =====================================
    # 2. CALCULATE POLICY STATISTICS
    # =====================================

    active_policies = policies[
        policies["status"] == "Active"
    ]

    total_policies = len(policies)

    active_count = len(active_policies)

    total_premium = active_policies[
        "annual_premium"
    ].sum()

    total_sum_insured = active_policies[
        "sum_insured"
    ].sum()


    # =====================================
    # 3. CALCULATE CLAIMS STATISTICS
    # =====================================

    total_claims = len(claims)

    total_claim_amount = claims[
        "claim_amount"
    ].sum()

    total_paid = claims[
        "paid_amount"
    ].sum()

    total_outstanding = (
        total_claim_amount - total_paid
    )


    # =====================================
    # 4. POLICY KPI CARDS
    # =====================================

    st.subheader("Insurance Portfolio")

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Policies",
        total_policies,
        border=True
    )

    b.metric(
        "Active Policies",
        active_count,
        border=True
    )

    c.metric(
        "Annual Premium (LKR)",
        f"{total_premium:,.0f}",
        border=True
    )

    d.metric(
        "Sum Insured (LKR)",
        f"{total_sum_insured:,.0f}",
        border=True
    )


    # =====================================
    # 5. CLAIMS KPI CARDS
    # =====================================

    st.subheader("Claims Performance")

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Claims",
        total_claims,
        border=True
    )

    b.metric(
        "Claim Amount (LKR)",
        f"{total_claim_amount:,.0f}",
        border=True
    )

    c.metric(
        "Paid Claims (LKR)",
        f"{total_paid:,.0f}",
        border=True
    )

    d.metric(
        "Outstanding (LKR)",
        f"{total_outstanding:,.0f}",
        border=True
    )

    st.divider()


    # =====================================
    # 6. PORTFOLIO ANALYSIS
    # =====================================

    st.subheader("Portfolio Analysis")

    left, right = st.columns(2)

    if not policies.empty:

        # =====================================
        # POLICIES BY INSURANCE TYPE
        # =====================================

        distribution = policies.groupby(
            "insurance_type"
        ).size().reset_index(
            name="Policies"
        )

        fig1 = px.pie(
            distribution,
            names="insurance_type",
            values="Policies",
            hole=0.6,
            color="insurance_type",
            color_discrete_map=INSURANCE_COLORS
        )

        fig1.update_traces(
            textinfo="percent",
            marker=dict(
                line=dict(
                    color=WHITE,
                    width=2
                )
            )
        )

        fig1.update_layout(
            height=300,

            paper_bgcolor=WHITE,

            plot_bgcolor=WHITE,

            font=dict(
                color=TEXT_PRIMARY
            ),

            margin=dict(
                l=10,
                r=10,
                t=15,
                b=10
            ),

            legend=dict(
                orientation="h",
                font=dict(
                    color=TEXT_MUTED
                )
            ),

            legend_title_text=""
        )

        with left:

            with st.container(border=True):

                st.markdown(
                    "**Policies by Insurance Type**"
                )

                st.plotly_chart(
                    fig1,
                    use_container_width=True
                )


        # =====================================
        # POLICY STATUS DISTRIBUTION
        # =====================================

        status_data = policies.groupby(
            "status"
        ).size().reset_index(
            name="Policies"
        )

        fig2 = px.pie(
            status_data,
            names="status",
            values="Policies",
            hole=0.6,
            color="status",
            color_discrete_map=STATUS_COLORS
        )

        fig2.update_traces(
            textinfo="percent",
            marker=dict(
                line=dict(
                    color=WHITE,
                    width=2
                )
            )
        )

        fig2.update_layout(
            height=300,

            paper_bgcolor=WHITE,

            plot_bgcolor=WHITE,

            font=dict(
                color=TEXT_PRIMARY
            ),

            margin=dict(
                l=10,
                r=10,
                t=15,
                b=10
            ),

            legend=dict(
                orientation="h",
                font=dict(
                    color=TEXT_MUTED
                )
            ),

            legend_title_text=""
        )

        with right:

            with st.container(border=True):

                st.markdown(
                    "**Policy Status Distribution**"
                )

                st.plotly_chart(
                    fig2,
                    use_container_width=True
                )

    else:

        st.info(
            "No policies registered yet."
        )


    # =====================================
    # 7. FINANCIAL PERFORMANCE
    # =====================================

    st.subheader("Financial Performance")

    left, right = st.columns(2)


    # =====================================
    # ACTIVE ANNUAL PREMIUM
    # =====================================

    with left:

        with st.container(border=True):

            st.markdown(
                "**Active Annual Premium by Insurance Type**"
            )

            if not active_policies.empty:

                premium_data = active_policies.groupby(
                    "insurance_type"
                )["annual_premium"].sum().reset_index()

                fig3 = px.bar(
                    premium_data,
                    x="insurance_type",
                    y="annual_premium",
                    color="insurance_type",
                    color_discrete_map=INSURANCE_COLORS,

                    labels={
                        "insurance_type": "Insurance Type",
                        "annual_premium": "LKR"
                    }
                )

                fig3.update_traces(
                    marker_line_width=0
                )

                fig3.update_layout(
                    height=300,

                    showlegend=False,

                    paper_bgcolor=WHITE,

                    plot_bgcolor=WHITE,

                    font=dict(
                        color=TEXT_PRIMARY
                    ),

                    margin=dict(
                        l=10,
                        r=10,
                        t=15,
                        b=10
                    )
                )

                fig3.update_yaxes(
                    gridcolor=BORDER,
                    zerolinecolor=BORDER,
                    tickformat=",",
                    rangemode="tozero"
                )

                fig3.update_xaxes(
                    tickfont=dict(
                        color=TEXT_MUTED
                    )
                )

                st.plotly_chart(
                    fig3,
                    use_container_width=True
                )

            else:

                st.info(
                    "No active policies."
                )


    # =====================================
    # PAID VS OUTSTANDING CLAIMS
    # =====================================

    with right:

        with st.container(border=True):

            st.markdown(
                "**Paid vs Outstanding Claims**"
            )

            if not claims.empty:

                claims["Outstanding"] = (
                    claims["claim_amount"]
                    - claims["paid_amount"]
                )

                claim_data = claims.groupby(
                    "insurance_type"
                )[
                    [
                        "paid_amount",
                        "Outstanding"
                    ]
                ].sum().reset_index()

                claim_data = claim_data.rename(
                    columns={
                        "paid_amount": "Paid"
                    }
                )

                fig4 = px.bar(
                    claim_data,

                    x="insurance_type",

                    y=[
                        "Paid",
                        "Outstanding"
                    ],

                    barmode="group",

                    color_discrete_map=CLAIM_COLORS,

                    labels={
                        "insurance_type": "Insurance Type",
                        "value": "LKR",
                        "variable": "Claim Component"
                    }
                )

                fig4.update_traces(
                    marker_line_width=0
                )

                fig4.update_layout(
                    height=300,

                    paper_bgcolor=WHITE,

                    plot_bgcolor=WHITE,

                    font=dict(
                        color=TEXT_PRIMARY
                    ),

                    margin=dict(
                        l=10,
                        r=10,
                        t=15,
                        b=10
                    ),

                    legend=dict(
                        orientation="h",
                        font=dict(
                            color=TEXT_MUTED
                        )
                    ),

                    legend_title_text=""
                )

                fig4.update_yaxes(
                    gridcolor=BORDER,
                    zerolinecolor=BORDER,
                    tickformat=",",
                    rangemode="tozero"
                )

                fig4.update_xaxes(
                    tickfont=dict(
                        color=TEXT_MUTED
                    )
                )

                st.plotly_chart(
                    fig4,
                    use_container_width=True
                )

            else:

                st.info(
                    "No registered claims."
                )


    # =====================================
    # 8. DASHBOARD FOOTER
    # =====================================

    st.divider()

    st.caption(
        "ActuCore Version 1.0 | "
        "Educational Actuarial Analytics Platform"
    )