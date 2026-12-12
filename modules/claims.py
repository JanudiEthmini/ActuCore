import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path
from datetime import date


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

RED = "#DC2626"
LIGHT_RED = "#FECACA"


INSURANCE_COLORS = {
    "Life": NAVY,
    "Health": ACCENT_BLUE,
    "Motor": SECONDARY_BLUE,
    "Property": LIGHT_BLUE
}


CLAIM_COLORS = {
    "Reported Claims": NAVY,
    "Paid Claims": ACCENT_BLUE,
    "Outstanding Claims": LIGHT_BLUE
}


STATUS_COLORS = {
    "Settled": NAVY,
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
# MAIN CLAIMS ANALYTICS FUNCTION
# =====================================

def claims_analytics():

    # =====================================
    # PAGE STYLING
    # =====================================

    st.markdown("""
    <style>

        .stApp {
            background-color: #FFFFFF;
        }

        [data-testid="stMain"] h1,
        [data-testid="stMain"] h2,
        [data-testid="stMain"] h3,
        [data-testid="stMain"] h4 {
            color: #0A2239;
        }

        [data-testid="stForm"] {
            background-color: #F4F7FA;
            border-color: #DCE4EC;
        }

        [data-testid="stMetric"] {
            background-color: #F4F7FA;
            border-color: #DCE4EC;
        }

        [data-testid="stMetricValue"] {
            color: #0A2239;
        }

        [data-testid="stMain"] [data-testid="stWidgetLabel"] p {
            color: #0F2742;
        }

        [data-testid="stMain"] [data-baseweb="input"],
        [data-testid="stMain"] [data-baseweb="select"] > div {
            border-color: #DCE4EC;
        }

        [data-testid="stMain"] [data-baseweb="input"]:focus-within,
        [data-testid="stMain"] [data-baseweb="select"]:focus-within > div {
            border-color: #2589E8;
        }

        [data-testid="stMain"] button[kind="primary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"] {
            background-color: #0A2239;
            color: #FFFFFF;
            border-color: #0A2239;
        }

        [data-testid="stMain"] button[kind="primary"]:hover,
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"]:hover {
            background-color: #1D4ED8;
            border-color: #1D4ED8;
            color: #FFFFFF;
        }

        [data-testid="stMain"] [data-testid="stCaptionContainer"] {
            color: #64748B;
        }

        [data-testid="stMain"] hr {
            border-color: #DCE4EC;
        }

    </style>
    """, unsafe_allow_html=True)


    st.title("Claims Analytics")

    st.caption(
        "Insurance claims monitoring, financial analysis "
        "and actuarial performance evaluation."
    )

    # =====================================
    # 1. CLAIM REGISTRATION
    # =====================================

    st.subheader("Register New Claim")

    conn = sqlite3.connect(DB_PATH)

    policies = pd.read_sql_query(
        "SELECT * FROM policies ORDER BY policy_id",
        conn
    )

    conn.close()

    if policies.empty:

        st.warning(
            "Register an insurance policy first."
        )

    else:

        policy_names = dict(
            zip(
                policies["policy_id"],
                policies["policyholder"]
            )
        )

        with st.form("claim_form"):

            st.markdown("#### Claim Information")

            col1, col2 = st.columns(2)

            policy_id = col1.selectbox(
                "Select Insurance Policy",
                policies["policy_id"].tolist(),
                format_func=lambda x:
                    f"Policy {x} - {policy_names[x]}"
            )

            claim_date = col2.date_input(
                "Claim Date",
                max_value=date.today()
            )

            st.markdown("#### Financial Information")

            col3, col4 = st.columns(2)

            claim_amount = col3.number_input(
                "Claim Amount (LKR)",
                min_value=0.01,
                value=100000.0
            )

            paid_amount = col4.number_input(
                "Paid Amount (LKR)",
                min_value=0.0,
                value=0.0
            )

            submitted = st.form_submit_button(
                "Register Claim",
                type="primary"
            )

        if submitted:

            selected_policy = policies[
                policies["policy_id"] == policy_id
            ].iloc[0]

            policy_start = pd.to_datetime(
                selected_policy["start_date"]
            ).date()

            if paid_amount > claim_amount:

                st.error(
                    "Paid amount cannot exceed claim amount."
                )

            elif claim_date < policy_start:

                st.error(
                    "Claim date cannot be before "
                    "the policy start date."
                )

            else:

                conn = sqlite3.connect(DB_PATH)

                conn.execute(
                    "PRAGMA foreign_keys = ON"
                )

                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO claims (
                        policy_id,
                        insurance_type,
                        claim_date,
                        claim_amount,
                        paid_amount
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    int(policy_id),
                    selected_policy["insurance_type"],
                    str(claim_date),
                    claim_amount,
                    paid_amount
                ))

                conn.commit()
                conn.close()

                st.success(
                    "Claim registered successfully!"
                )

    st.divider()


    # =====================================
    # 2. VIEW REGISTERED CLAIMS
    # =====================================

    st.subheader("Registered Insurance Claims")

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query("""
        SELECT
            claims.claim_id,
            claims.policy_id,
            policies.policyholder,
            claims.insurance_type,
            claims.claim_date,
            claims.claim_amount,
            claims.paid_amount
        FROM claims
        LEFT JOIN policies
        ON claims.policy_id = policies.policy_id
        ORDER BY claims.claim_id
    """, conn)

    conn.close()

    if df.empty:

        st.info(
            "No insurance claims registered yet."
        )

        return

    # Calculate outstanding claim amounts
    df["outstanding_amount"] = (
        df["claim_amount"] - df["paid_amount"]
    )

    # Determine claim payment status
    df["status"] = df["outstanding_amount"].apply(
        lambda x: "Settled"
        if x == 0
        else "Outstanding"
    )

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )

    st.divider()


    # =====================================
    # 3. CLAIM FILTERING
    # =====================================

    st.subheader("Filter Claims")

    insurance_filter = st.selectbox(
        "Insurance Type",
        ["All", "Life", "Health", "Motor", "Property"],
        key="claim_insurance_filter"
    )

    col1, col2 = st.columns(2)

    start_date = col1.date_input(
        "From Date",
        value=date(date.today().year, 1, 1)
    )

    end_date = col2.date_input(
        "To Date",
        value=date.today()
    )

    if start_date > end_date:

        st.error("Invalid date range.")

        return

    filtered_df = df.copy()

    filtered_df["claim_date"] = pd.to_datetime(
        filtered_df["claim_date"]
    ).dt.date

    filtered_df = filtered_df[
        (filtered_df["claim_date"] >= start_date)
        & (filtered_df["claim_date"] <= end_date)
    ]

    if insurance_filter != "All":

        filtered_df = filtered_df[
            filtered_df["insurance_type"]
            == insurance_filter
        ]

    st.dataframe(
        filtered_df,
        hide_index=True,
        use_container_width=True
    )

    st.divider()


    # =====================================
    # 4. CLAIMS DASHBOARD
    # =====================================

    st.subheader("Claims Overview")

    total_claims = len(filtered_df)

    total_claim_amount = (
        filtered_df["claim_amount"].sum()
    )

    total_paid_amount = (
        filtered_df["paid_amount"].sum()
    )

    total_outstanding = (
        filtered_df["outstanding_amount"].sum()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Number of Claims",
        total_claims,
        border=True
    )

    col2.metric(
        "Total Claim Amount",
        f"LKR {total_claim_amount:,.2f}",
        border=True
    )

    col3.metric(
        "Paid Claims",
        f"LKR {total_paid_amount:,.2f}",
        border=True
    )

    col4.metric(
        "Outstanding Claims",
        f"LKR {total_outstanding:,.2f}",
        border=True
    )

    st.divider()


    # =====================================
    # 5. CLAIMS FINANCIAL ANALYSIS
    # =====================================

    st.subheader("Claims Financial Analysis")

    if not filtered_df.empty:

        summary = filtered_df.groupby(
            "insurance_type"
        )[
            [
                "claim_amount",
                "paid_amount",
                "outstanding_amount"
            ]
        ].sum().reset_index()

        summary = summary.rename(columns={
            "insurance_type": "Insurance Type",
            "claim_amount": "Reported Claims",
            "paid_amount": "Paid Claims",
            "outstanding_amount": "Outstanding Claims"
        })

        st.dataframe(
            summary,
            hide_index=True,
            use_container_width=True
        )

        # Convert data into chart format
        chart_data = summary.melt(
            id_vars="Insurance Type",
            var_name="Claim Component",
            value_name="Amount"
        )

        # Financial comparison chart
        fig = px.bar(
            chart_data,
            x="Insurance Type",
            y="Amount",
            color="Claim Component",
            barmode="group",
            color_discrete_map=CLAIM_COLORS,
            labels={
                "Amount": "Amount (LKR)"
            }
        )

        fig.update_traces(
            marker_line_width=0
        )

        fig.update_layout(
            height=350,
            paper_bgcolor=WHITE,
            plot_bgcolor=WHITE,
            margin=dict(
                l=10,
                r=10,
                t=20,
                b=10
            ),
            legend_title_text="",
            font=dict(color=TEXT_PRIMARY),
            xaxis_title=None,
            yaxis_tickformat=","
        )

        fig.update_yaxes(
            gridcolor=BORDER,
            rangemode="tozero"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        col1, col2 = st.columns(2)


        # =====================================
        # CLAIM COUNT BY INSURANCE TYPE
        # =====================================

        with col1:

            st.subheader(
                "Claim Count by Insurance Type"
            )

            claim_counts = (
                filtered_df.groupby("insurance_type")
                ["claim_id"]
                .count()
                .reset_index()
            )

            claim_counts.columns = [
                "Insurance Type",
                "Number of Claims"
            ]

            fig_count = px.bar(
                claim_counts,
                x="Insurance Type",
                y="Number of Claims",
                color="Insurance Type",
                color_discrete_map=INSURANCE_COLORS,
                text="Number of Claims"
            )

            fig_count.update_traces(
                textposition="outside",
                marker_line_width=0
            )

            fig_count.update_layout(
                height=320,
                showlegend=False,
                paper_bgcolor=WHITE,
                plot_bgcolor=WHITE,
                margin=dict(
                    l=10,
                    r=10,
                    t=30,
                    b=10
                ),
                font=dict(color=TEXT_PRIMARY),
                xaxis_title=None
            )

            fig_count.update_yaxes(
                gridcolor=BORDER,
                rangemode="tozero",
                dtick=1
            )

            st.plotly_chart(
                fig_count,
                use_container_width=True
            )


        # =====================================
        # CLAIM PAYMENT STATUS
        # =====================================

        with col2:

            st.subheader("Claim Payment Status")

            status_counts = (
                filtered_df["status"]
                .value_counts()
                .reset_index()
            )

            status_counts.columns = [
                "Status",
                "Number of Claims"
            ]

            fig_status = px.pie(
                status_counts,
                names="Status",
                values="Number of Claims",
                hole=0.65,
                color="Status",
                color_discrete_map=STATUS_COLORS
            )

            fig_status.update_traces(
                textposition="inside",
                textinfo="percent+label",
                marker=dict(
                    line=dict(
                        color=WHITE,
                        width=2
                    )
                )
            )

            fig_status.update_layout(
                height=320,
                paper_bgcolor=WHITE,
                plot_bgcolor=WHITE,
                margin=dict(
                    l=10,
                    r=10,
                    t=20,
                    b=10
                ),
                font=dict(color=TEXT_PRIMARY),
                legend_title_text=""
            )

            st.plotly_chart(
                fig_status,
                use_container_width=True
            )

    else:

        st.info(
            "No claims match the selected filters."
        )

    st.divider()


    # =====================================
    # 6. INTERACTIVE LOSS RATIO ANALYSIS
    # =====================================

    st.subheader("Loss Ratio Analysis")

    st.caption(
        "Adjust the hypothetical earned premium "
        "to analyse the loss ratio."
    )

    # Interactive earned premium slider
    earned_premium = st.slider(
        "Earned Premium (LKR)",
        min_value=100000,
        max_value=1500000,
        value=800000,
        step=10000
    )

    # Calculate loss ratio
    loss_ratio = float(
        total_claim_amount / earned_premium * 100
    )

    # Select gauge colour
    if loss_ratio > 100:

        gauge_color = RED

    else:

        gauge_color = NAVY

    # Dynamic gauge maximum
    gauge_max = max(
        150.0,
        loss_ratio * 1.1
    )

    # Create interactive gauge chart
    fig_loss = go.Figure(
        go.Indicator(
            mode="gauge+number",

            value=loss_ratio,

            number={
                "suffix": "%",
                "valueformat": ".2f",
                "font": {
                    "size": 52,
                    "color": TEXT_PRIMARY
                }
            },

            gauge={

                "shape": "angular",

                "axis": {
                    "range": [0, gauge_max],
                    "tickmode": "array",
                    "tickvals": [
                        0,
                        100,
                        gauge_max
                    ],
                    "ticksuffix": "%",
                    "tickfont": {
                        "size": 16,
                        "color": TEXT_MUTED
                    },
                    "ticks": ""
                },

                "bar": {
                    "color": gauge_color,
                    "thickness": 0.75
                },

                "bgcolor": WHITE,

                "borderwidth": 0,

                "steps": [
                    {
                        "range": [0, 100],
                        "color": BORDER
                    },
                    {
                        "range": [100, gauge_max],
                        "color": LIGHT_RED
                    }
                ]
            }
        )
    )

    fig_loss.update_layout(
        height=380,
        margin=dict(
            l=40,
            r=40,
            t=30,
            b=40
        ),
        paper_bgcolor=WHITE,
        font=dict(color=TEXT_PRIMARY)
    )

    st.plotly_chart(
        fig_loss,
        use_container_width=True
    )

    # Loss ratio interpretation
    if loss_ratio > 100:

        st.warning(
            "Reported claim costs exceed earned premium."
        )

    elif loss_ratio == 100:

        st.warning(
            "Reported claim costs equal earned premium."
        )

    else:

        st.success(
            "Reported claim costs are below earned premium."
        )

    st.caption(
        "Educational illustration using hypothetical "
        "earned premiums and reported claim amounts. "
        "Excludes IBNR and reserve adjustments."
    )