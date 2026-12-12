import streamlit as st
import pandas as pd
import plotly.express as px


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


PREMIUM_COLORS = {
    "Pure Premium": NAVY,
    "Risk Loading": ACCENT_BLUE,
    "Expense Loading": SECONDARY_BLUE,
    "Profit Allowance": LIGHT_BLUE
}


# =====================================
# ACTUARIAL CALCULATION FUNCTIONS
# =====================================

def calculate_pure_premium(
    exposure, number_of_claims, total_claims
):

    frequency = number_of_claims / exposure

    if number_of_claims == 0:

        severity = 0

    else:

        severity = total_claims / number_of_claims

    pure_premium = frequency * severity

    return frequency, severity, pure_premium


def calculate_risk_loading(pure_premium, risk_rate):

    risk_loading = pure_premium * risk_rate

    risk_adjusted_premium = pure_premium + risk_loading

    return risk_loading, risk_adjusted_premium


def calculate_expense_and_profit(
    gross_premium, expense_rate, profit_rate
):

    expense_loading = gross_premium * expense_rate

    profit_allowance = gross_premium * profit_rate

    return expense_loading, profit_allowance


def calculate_gross_premium(
    risk_adjusted_premium, expense_rate, profit_rate
):

    if expense_rate + profit_rate >= 1:

        raise ValueError(
            "Combined expense and profit rates "
            "must be below 100%."
        )

    gross_premium = risk_adjusted_premium / (
        1 - expense_rate - profit_rate
    )

    return gross_premium


# =====================================
# MAIN PREMIUM CALCULATOR
# =====================================

def premium_calculator():

    # =====================================
    # PAGE STYLING
    # =====================================

    st.markdown("""
    <style>

        /* Page background */
        .stApp {
            background-color: #FFFFFF;
        }

        /* Page headings */
        [data-testid="stMain"] h1,
        [data-testid="stMain"] h2,
        [data-testid="stMain"] h3,
        [data-testid="stMain"] h4 {
            color: #0A2239;
        }

        /* Form background */
        [data-testid="stForm"] {
            background-color: #F4F7FA;
            border-color: #DCE4EC;
        }

        /* Metric cards */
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

        /* Input labels */
        [data-testid="stMain"] [data-testid="stWidgetLabel"] p {
            color: #0F2742;
        }

        /* Input borders */
        [data-testid="stMain"] [data-baseweb="input"] {
            border-color: #DCE4EC;
        }

        /* Input focus */
        [data-testid="stMain"] [data-baseweb="input"]:focus-within {
            border-color: #2589E8;
        }

        /* Primary buttons */
        [data-testid="stMain"] button[kind="primary"],
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"] {
            background-color: #0A2239;
            color: #FFFFFF;
            border-color: #0A2239;
        }

        /* Button hover */
        [data-testid="stMain"] button[kind="primary"]:hover,
        [data-testid="stMain"] button[data-testid="stBaseButton-primary"]:hover {
            background-color: #1D4ED8;
            border-color: #1D4ED8;
            color: #FFFFFF;
        }

        /* Captions */
        [data-testid="stMain"] [data-testid="stCaptionContainer"] {
            color: #64748B;
        }

        /* Dividers */
        [data-testid="stMain"] hr {
            border-color: #DCE4EC;
        }

    </style>
    """, unsafe_allow_html=True)


    st.title("Actuarial Premium Calculator")

    st.caption(
        "Insurance pricing and actuarial premium analysis"
    )


    # =====================================
    # 1. PREMIUM CALCULATOR FORM
    # =====================================

    with st.form("premium_form"):

        st.markdown("#### Insurance Portfolio Information")

        col1, col2 = st.columns(2)

        exposure = col1.number_input(
            "Exposure (Policy-Years)",
            min_value=1.0,
            value=1000.0
        )

        number_of_claims = col2.number_input(
            "Number of Claims",
            min_value=0,
            value=80
        )

        total_claims = st.number_input(
            "Total Claim Amount (LKR)",
            min_value=0.0,
            value=4000000.0
        )

        st.markdown("#### Premium Loading Assumptions")

        col3, col4, col5 = st.columns(3)

        risk_rate = col3.slider(
            "Risk Loading (%)",
            0, 50, 10
        ) / 100

        expense_rate = col4.slider(
            "Expense Loading (%)",
            0, 100, 15
        ) / 100

        profit_rate = col5.slider(
            "Profit Margin (%)",
            0, 100, 5
        ) / 100

        calculate = st.form_submit_button(
            "Calculate Premium",
            type="primary"
        )


    # =====================================
    # 2. VALIDATE INPUTS
    # =====================================

    if calculate:

        if expense_rate + profit_rate >= 1:

            st.error(
                "Expense and profit rates "
                "must total less than 100%."
            )

            return

        if number_of_claims == 0 and total_claims > 0:

            st.error(
                "Claim amount must be zero "
                "when there are no claims."
            )

            return


        # =====================================
        # 3. ACTUARIAL CALCULATIONS
        # =====================================

        frequency, severity, pure_premium = (
            calculate_pure_premium(
                exposure,
                number_of_claims,
                total_claims
            )
        )

        risk_loading, risk_adjusted_premium = (
            calculate_risk_loading(
                pure_premium,
                risk_rate
            )
        )

        gross_premium = calculate_gross_premium(
            risk_adjusted_premium,
            expense_rate,
            profit_rate
        )

        expense_loading, profit_allowance = (
            calculate_expense_and_profit(
                gross_premium,
                expense_rate,
                profit_rate
            )
        )

        st.divider()


        # =====================================
        # 4. CALCULATION RESULTS
        # =====================================

        st.subheader("Actuarial Calculation Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Claim Frequency",
            f"{frequency:.4f}",
            border=True
        )

        col2.metric(
            "Claim Severity",
            f"LKR {severity:,.2f}",
            border=True
        )

        col3.metric(
            "Pure Premium",
            f"LKR {pure_premium:,.2f}",
            border=True
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Risk Loading",
            f"LKR {risk_loading:,.2f}",
            border=True
        )

        col2.metric(
            "Expense Loading",
            f"LKR {expense_loading:,.2f}",
            border=True
        )

        col3.metric(
            "Profit Allowance",
            f"LKR {profit_allowance:,.2f}",
            border=True
        )

        st.metric(
            "Gross Annual Premium",
            f"LKR {gross_premium:,.2f}",
            border=True
        )

        st.success(
            "Premium calculated successfully!"
        )

        st.caption(
            "Educational model using hypothetical assumptions."
        )

        st.divider()


        # =====================================
        # 5. PREMIUM BREAKDOWN DATA
        # =====================================

        breakdown = pd.DataFrame({

            "Component": [
                "Pure Premium",
                "Risk Loading",
                "Expense Loading",
                "Profit Allowance"
            ],

            "Amount (LKR)": [
                pure_premium,
                risk_loading,
                expense_loading,
                profit_allowance
            ]
        })

        if gross_premium > 0:

            breakdown["Percentage (%)"] = (
                breakdown["Amount (LKR)"]
                / gross_premium
                * 100
            ).round(2)

        else:

            breakdown["Percentage (%)"] = 0.0


        # =====================================
        # 6. PREMIUM COMPONENT ANALYSIS
        # =====================================

        st.subheader("Premium Component Analysis")

        fig = px.bar(

            breakdown,

            x="Component",

            y="Amount (LKR)",

            color="Component",

            color_discrete_map=PREMIUM_COLORS,

            text_auto=",.2f"
        )

        fig.update_traces(
            textposition="outside",
            cliponaxis=False,
            marker_line_width=0
        )

        fig.update_layout(

            height=350,

            showlegend=False,

            plot_bgcolor=WHITE,

            paper_bgcolor=WHITE,

            font=dict(
                color=TEXT_PRIMARY,
                size=13
            ),

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            ),

            xaxis_title=None,

            yaxis_title="Amount (LKR)"
        )

        fig.update_yaxes(

            gridcolor=BORDER,

            zerolinecolor=BORDER,

            range=[
                0,
                max(
                    1,
                    breakdown["Amount (LKR)"].max() * 1.2
                )
            ]
        )

        fig.update_xaxes(
            tickfont=dict(
                color=TEXT_MUTED
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


        # =====================================
        # 7. PREMIUM ALLOCATION TABLE
        # =====================================

        st.subheader("Premium Allocation")

        st.dataframe(
            breakdown.round(2),
            hide_index=True,
            use_container_width=True
        )


# =====================================
# ACTUARIAL CALCULATION TEST
# =====================================

if __name__ == "__main__":

    frequency, severity, pure_premium = (
        calculate_pure_premium(
            1000, 80, 4000000
        )
    )

    risk_loading, risk_adjusted_premium = (
        calculate_risk_loading(
            pure_premium, 0.10
        )
    )

    gross_premium = calculate_gross_premium(
        risk_adjusted_premium, 0.15, 0.05
    )

    expense_loading, profit_allowance = (
        calculate_expense_and_profit(
            gross_premium, 0.15, 0.05
        )
    )

    print("Claim Frequency:", frequency)

    print("Claim Severity:", severity)

    print("Pure Premium:", pure_premium)

    print("Risk Loading:", risk_loading)

    print(
        "Risk Adjusted Premium:",
        risk_adjusted_premium
    )

    print(
        "Expense Loading:",
        round(expense_loading, 2)
    )

    print(
        "Profit Allowance:",
        round(profit_allowance, 2)
    )

    print(
        "Gross Premium:",
        round(gross_premium, 2)
    )