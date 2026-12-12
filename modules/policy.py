import streamlit as st
import sqlite3
from pathlib import Path
import pandas as pd
import plotly.express as px


# =====================================
# ACTUCORE COLOUR PALETTE
# =====================================

NAVY = "#0A2239"
ACCENT_BLUE = "#2589E8"
SECONDARY_BLUE = "#1D4ED8"
TEXT_PRIMARY = "#0F2742"
TEXT_MUTED = "#64748B"
SURFACE = "#F4F7FA"
WHITE = "#FFFFFF"
BORDER = "#DCE4EC"


INSURANCE_COLORS = {
    "Life": "#0A2239",
    "Health": "#2589E8",
    "Motor": "#1D4ED8",
    "Property": "#93C5FD"
}


STATUS_COLORS = {
    "Active": "#0A2239",
    "Inactive": "#2589E8",
    "Expired": "#DCE4EC"
}


def policy_management():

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

        [data-testid="stMain"] button[kind="secondary"]:not(:disabled),
        [data-testid="stMain"] button[data-testid="stBaseButton-secondary"]:not(:disabled) {
            color: #1D4ED8;
            border-color: #DCE4EC;
            background-color: #FFFFFF;
        }

        [data-testid="stMain"] [data-testid="stCaptionContainer"] {
            color: #64748B;
        }

        [data-testid="stMain"] hr {
            border-color: #DCE4EC;
        }

    </style>
    """, unsafe_allow_html=True)

    st.title("Policy Management")

    db_path = (
        Path(__file__).resolve().parent.parent
        / "actucore.db"
    )

    # =====================================
    # 1. REGISTER NEW POLICY
    # =====================================

    st.subheader("Register New Policy")

    with st.form("policy_form"):

        st.markdown("#### Policyholder Information")

        col1, col2 = st.columns(2)

        policyholder = col1.text_input(
            "Policyholder Name"
        )

        insurance_type = col2.selectbox(
            "Insurance Type",
            ["Life", "Health", "Motor", "Property"]
        )

        st.markdown("#### Insurance Details")

        col3, col4 = st.columns(2)

        start_date = col3.date_input(
            "Policy Start Date"
        )

        status = col4.selectbox(
            "Policy Status",
            ["Active", "Inactive", "Expired"]
        )

        col5, col6 = st.columns(2)

        sum_insured = col5.number_input(
            "Sum Insured (LKR)",
            min_value=1.0
        )

        annual_premium = col6.number_input(
            "Annual Premium (LKR)",
            min_value=1.0
        )

        submitted = st.form_submit_button(
            "Register Policy",
            type="primary"
        )

    if submitted:

        if not policyholder.strip():

            st.error(
                "Please enter the policyholder name."
            )

        else:

            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO policies (
                    policyholder,
                    insurance_type,
                    start_date,
                    sum_insured,
                    annual_premium,
                    status
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                policyholder,
                insurance_type,
                str(start_date),
                sum_insured,
                annual_premium,
                status
            ))

            conn.commit()
            conn.close()

            st.success(
                "Policy registered successfully!"
            )

    st.divider()

    # =====================================
    # 2. REGISTERED INSURANCE POLICIES
    # =====================================

    st.subheader("Registered Insurance Policies")

    conn = sqlite3.connect(db_path)

    df = pd.read_sql_query(
        "SELECT * FROM policies",
        conn
    )

    conn.close()

    search = st.text_input(
        "Search Policyholder Name"
    )

    insurance_filter = st.selectbox(
        "Filter by Insurance Type",
        ["All", "Life", "Health", "Motor", "Property"]
    )

    status_filter = st.selectbox(
        "Filter by Status",
        ["All", "Active", "Inactive", "Expired"]
    )

    filtered_df = df.copy()

    if search:

        filtered_df = filtered_df[
            filtered_df["policyholder"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

    if insurance_filter != "All":

        filtered_df = filtered_df[
            filtered_df["insurance_type"]
            == insurance_filter
        ]

    if status_filter != "All":

        filtered_df = filtered_df[
            filtered_df["status"]
            == status_filter
        ]

    st.dataframe(filtered_df)

    st.write(
        "Total Policies Found:",
        len(filtered_df)
    )

    st.divider()

    # =====================================
    # 3. POLICY PORTFOLIO VISUALISATION
    # =====================================

    st.subheader("Policy Portfolio Analysis")

    if not filtered_df.empty:

        col1, col2 = st.columns(2)

        # Policies by insurance type
        with col1:

            st.markdown("#### Policies by Insurance Type")

            insurance_counts = (
                filtered_df["insurance_type"]
                .value_counts()
                .rename_axis("Insurance Type")
                .reset_index(name="Number of Policies")
            )

            fig_type = px.bar(
                insurance_counts,
                x="Insurance Type",
                y="Number of Policies",
                color="Insurance Type",
                color_discrete_map=INSURANCE_COLORS,
                text="Number of Policies"
            )

            fig_type.update_traces(
                textposition="outside",
                marker_line_width=0
            )

            fig_type.update_layout(
                height=320,
                showlegend=False,
                paper_bgcolor=WHITE,
                plot_bgcolor=WHITE,
                font=dict(color=TEXT_PRIMARY),
                margin=dict(
                    l=10,
                    r=10,
                    t=30,
                    b=10
                ),
                xaxis_title=None,
                yaxis_title="Number of Policies"
            )

            fig_type.update_yaxes(
                gridcolor=BORDER,
                rangemode="tozero",
                dtick=1
            )

            st.plotly_chart(
                fig_type,
                use_container_width=True
            )

        # Policy status distribution
        with col2:

            st.markdown("#### Policy Status Distribution")

            status_counts = (
                filtered_df["status"]
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Number of Policies")
            )

            fig_status = px.pie(
                status_counts,
                names="Status",
                values="Number of Policies",
                color="Status",
                color_discrete_map=STATUS_COLORS,
                hole=0.65
            )

            fig_status.update_traces(
                textinfo="percent",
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
                font=dict(color=TEXT_PRIMARY),
                legend_title_text="",
                margin=dict(
                    l=10,
                    r=10,
                    t=30,
                    b=10
                )
            )

            # Display total policies inside donut
            fig_status.add_annotation(
                text=(
                    f"<b>{len(filtered_df)}</b>"
                    "<br>Policies"
                ),
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(
                    size=18,
                    color=NAVY
                )
            )

            st.plotly_chart(
                fig_status,
                use_container_width=True
            )

    else:

        st.info(
            "No policies match the selected filters."
        )

    st.divider()

    # =====================================
    # 4. EDIT INSURANCE POLICY
    # =====================================

    st.subheader("Edit Insurance Policy")

    if not df.empty:

        selected_id = st.selectbox(
            "Select Policy ID",
            df["policy_id"].tolist()
        )

        selected_policy = df[
            df["policy_id"] == selected_id
        ].iloc[0]

        insurance_types = [
            "Life", "Health", "Motor", "Property"
        ]

        statuses = [
            "Active", "Inactive", "Expired"
        ]

        with st.form(f"edit_policy_{selected_id}"):

            new_name = st.text_input(
                "Policyholder Name",
                value=selected_policy["policyholder"]
            )

            new_type = st.selectbox(
                "Insurance Type",
                insurance_types,
                index=insurance_types.index(
                    selected_policy["insurance_type"]
                )
            )

            new_date = st.date_input(
                "Policy Start Date",
                value=pd.to_datetime(
                    selected_policy["start_date"]
                ).date()
            )

            new_sum = st.number_input(
                "Sum Insured (LKR)",
                min_value=1.0,
                value=float(
                    selected_policy["sum_insured"]
                )
            )

            new_premium = st.number_input(
                "Annual Premium (LKR)",
                min_value=1.0,
                value=float(
                    selected_policy["annual_premium"]
                )
            )

            new_status = st.selectbox(
                "Policy Status",
                statuses,
                index=statuses.index(
                    selected_policy["status"]
                )
            )

            update = st.form_submit_button(
                "Update Policy"
            )

        if update:

            if not new_name.strip():

                st.error(
                    "Please enter the policyholder name."
                )

            else:

                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()

                cursor.execute("""
                    UPDATE policies
                    SET policyholder = ?,
                        insurance_type = ?,
                        start_date = ?,
                        sum_insured = ?,
                        annual_premium = ?,
                        status = ?
                    WHERE policy_id = ?
                """, (
                    new_name.strip(),
                    new_type,
                    str(new_date),
                    new_sum,
                    new_premium,
                    new_status,
                    int(selected_id)
                ))

                conn.commit()
                conn.close()

                st.session_state[
                    "policy_updated"
                ] = True

                st.rerun()

    if st.session_state.pop(
        "policy_updated", False
    ):

        st.success(
            "Policy updated successfully!"
        )

    st.divider()

    # =====================================
    # 5. DELETE INSURANCE POLICY
    # =====================================

    st.subheader("Delete Insurance Policy")

    if not df.empty:

        delete_id = st.selectbox(
            "Select Policy ID to Delete",
            df["policy_id"].tolist(),
            key="delete_policy_id"
        )

        delete_policy = df[
            df["policy_id"] == delete_id
        ].iloc[0]

        st.write(
            "Policyholder:",
            delete_policy["policyholder"]
        )

        st.warning(
            "Deleting this policy cannot be undone."
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this policy.",
            key=f"confirm_delete_{delete_id}"
        )

        if st.button(
            "Delete Policy",
            disabled=not confirm
        ):

            conn = sqlite3.connect(db_path)

            conn.execute(
                "PRAGMA foreign_keys = ON"
            )

            cursor = conn.cursor()

            cursor.execute("""
                DELETE FROM policies
                WHERE policy_id = ?
                AND NOT EXISTS (
                    SELECT 1 FROM claims
                    WHERE claims.policy_id = policies.policy_id
                )
            """, (int(delete_id),))

            deleted = cursor.rowcount

            conn.commit()
            conn.close()

            if deleted == 1:

                st.session_state[
                    "policy_deleted"
                ] = True

                st.rerun()

            else:

                st.error(
                    "Cannot delete this policy because "
                    "it has linked claims or no longer exists."
                )

    else:

        st.info(
            "No policies available to delete."
        )

    if st.session_state.pop(
        "policy_deleted", False
    ):

        st.success(
            "Policy deleted successfully!"
        )