
import os
import pandas as pd
import streamlit as st

from lead_scoring import calculate_lead_score
from profitability_engine import calculate_profitability
from risk_engine import calculate_risk

from memory_engine import (
    initialise_database,
    retrieve_assessments
)

from memory_augmented_agent import run_memory_augmented_agent
from market_intelligence import discover_opportunities


st.set_page_config(
    page_title="APEX AI",
    page_icon="📊",
    layout="wide"
)

initialise_database()

st.sidebar.title("APEX AI")
st.sidebar.caption("Autonomous Commercial Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Executive Dashboard",
        "Opportunity Assessment",
        "Live Tender Intelligence",
        "Commercial Memory",
        "System Architecture"
    ]
)

st.sidebar.divider()
st.sidebar.caption("APEX AI | Version 1.0")

if "tenders" not in st.session_state:
    st.session_state.tenders = []


# EXECUTIVE DASHBOARD

if page == "Executive Dashboard":

    st.title("APEX AI")
    st.subheader("Autonomous Commercial Intelligence Platform")

    records = retrieve_assessments()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Stored Assessments", len(records))

    if records:

        latest = records[0]

        col2.metric(
            "Latest Contract Value",
            f"£{latest['contract_value']:,.0f}"
        )

        col3.metric(
            "Latest Estimated Profit",
            f"£{latest['estimated_profit']:,.0f}"
        )

        col4.metric(
            "Latest Risk Level",
            latest["risk_level"]
        )

        df = pd.DataFrame(records)

        st.subheader("Historical Commercial Assessments")

        chart = df.sort_values("id").set_index("id")

        st.line_chart(
            chart[
                ["contract_value", "estimated_profit"]
            ]
        )

        st.caption(
            "Historical scenario estimates, not realised revenue."
        )

        st.dataframe(
            df[
                [
                    "company_name",
                    "contract_value",
                    "estimated_profit",
                    "lead_score",
                    "risk_level"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No commercial assessments stored yet.")


# OPPORTUNITY ASSESSMENT

elif page == "Opportunity Assessment":

    st.title("Commercial Opportunity Assessment")

    with st.form("opportunity_form"):

        company_name = st.text_input(
            "Company Name",
            "London Commercial Properties Ltd"
        )

        col1, col2 = st.columns(2)

        contract_value = col1.number_input(
            "Total Contract Value (£)",
            min_value=1.0,
            value=150000.0
        )

        profit_margin = col2.number_input(
            "Estimated Profit Margin (%)",
            min_value=0.0,
            max_value=100.0,
            value=22.0
        )

        contract_months = col1.number_input(
            "Contract Duration (Months)",
            min_value=1,
            value=36,
            step=1
        )

        industry_match = col2.checkbox(
            "Industry Match",
            value=True
        )

        location_match = col2.checkbox(
            "Location Match",
            value=True
        )

        submitted = st.form_submit_button(
            "Calculate Commercial Intelligence"
        )

    if submitted:

        company = {
            "name": company_name.strip(),
            "contract_value": contract_value,
            "profit_margin": profit_margin,
            "contract_months": contract_months,
            "industry_match": industry_match,
            "location_match": location_match
        }

        if not company["name"]:
            st.error("Company name is required.")
            st.stop()

        score, priority = calculate_lead_score(
            contract_value,
            profit_margin,
            industry_match,
            location_match,
            contract_months
        )

        finance = calculate_profitability(
            contract_value,
            profit_margin,
            contract_months
        )

        risk = calculate_risk(
            contract_value,
            profit_margin,
            industry_match,
            location_match,
            contract_months
        )

        st.session_state.assessment = {
            "company": company,
            "score": score,
            "priority": priority,
            "finance": finance,
            "risk": risk
        }

        st.session_state.pop("strategic_report", None)

    if "assessment" in st.session_state:

        assessment = st.session_state.assessment

        finance = assessment["finance"]
        risk = assessment["risk"]

        st.subheader(assessment["company"]["name"])

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Lead Score",
            f"{assessment['score']}/100"
        )

        c2.metric(
            "Priority",
            assessment["priority"]
        )

        c3.metric(
            "Estimated Profit",
            f"£{finance['estimated_profit']:,.2f}"
        )

        c4.metric(
            "Risk Level",
            risk["risk_level"]
        )

        st.subheader("Financial Intelligence")

        st.json(finance)

        st.subheader("Commercial Risk")

        st.json(risk)

        st.caption(
            "Prototype commercial rules and user-supplied estimates."
        )

        if st.button("Generate Autonomous AI Strategy"):

            if not os.getenv("OPENAI_API_KEY"):

                st.error("OPENAI_API_KEY is missing.")

            else:

                try:

                    with st.spinner(
                        "APEX is analysing commercial intelligence..."
                    ):

                        result = run_memory_augmented_agent(
                            assessment["company"]
                        )

                    st.session_state.strategic_report = (
                        result["agent_result"]["strategic_report"]
                    )

                    st.success(
                        "Strategic assessment generated and saved."
                    )

                except Exception as error:

                    st.error(
                        f"Assessment failed: {type(error).__name__}"
                    )

        if "strategic_report" in st.session_state:

            report = st.session_state.strategic_report

            st.markdown(report)

            st.download_button(
                "Download Strategic Report",
                data=report,
                file_name="apex_strategic_report.md",
                mime="text/markdown"
            )


# LIVE TENDER INTELLIGENCE

elif page == "Live Tender Intelligence":

    st.title("Live UK Tender Intelligence")

    st.caption(
        "Public procurement data from Find a Tender"
    )

    col1, col2 = st.columns(2)

    days = col1.slider(
        "Search Period (Days)",
        1, 90, 30
    )

    pages = col2.slider(
        "Maximum API Pages",
        1, 30, 20
    )

    if st.button("Discover Live Opportunities"):

        try:

            with st.spinner(
                "Scanning UK procurement notices..."
            ):

                st.session_state.tenders = (
                    discover_opportunities(days, pages)
                )

        except Exception as error:

            st.error(
                f"Procurement request failed: {type(error).__name__}"
            )

    opportunities = st.session_state.tenders

    st.metric(
        "Relevant Opportunities",
        len(opportunities)
    )

    if opportunities:

        df = pd.DataFrame(opportunities)

        st.dataframe(
            df[
                [
                    "title",
                    "buyer",
                    "contract_value",
                    "currency",
                    "deadline",
                    "relevance_score",
                    "source_url"
                ]
            ],
            column_config={
                "source_url": st.column_config.LinkColumn(
                    "Official Notice"
                )
            },
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Export Opportunities CSV",
            data=df.to_csv(index=False),
            file_name="apex_live_tenders.csv",
            mime="text/csv"
        )

        for opportunity in opportunities:

            with st.expander(opportunity["title"]):

                st.write("Buyer:", opportunity["buyer"])

                st.write(
                    "Published Value:",
                    opportunity["contract_value"],
                    opportunity["currency"]
                )

                st.write(
                    "Deadline:",
                    opportunity["deadline"]
                )

                st.write(opportunity["description"])

                st.link_button(
                    "View Official Procurement Notice",
                    opportunity["source_url"]
                )

    st.caption(
        "Contains public sector information licensed "
        "under the Open Government Licence v3.0. "
        "Results are limited by search coverage and keyword matching."
    )


# COMMERCIAL MEMORY

elif page == "Commercial Memory":

    st.title("Persistent Commercial Memory")

    records = retrieve_assessments()

    st.metric("Stored Assessments", len(records))

    if records:

        df = pd.DataFrame(records)

        st.dataframe(
            df[
                [
                    "id",
                    "company_name",
                    "contract_value",
                    "profit_margin",
                    "estimated_profit",
                    "lead_score",
                    "risk_score",
                    "created_at"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        for record in records:

            with st.expander(
                f"Assessment {record['id']} - "
                f"{record['company_name']}"
            ):

                st.markdown(record["strategic_report"])

    else:

        st.info("No stored assessments.")


# SYSTEM ARCHITECTURE

elif page == "System Architecture":

    st.title("APEX AI - System Architecture")

    st.markdown("""
    ### Intelligence Modules

    - Commercial Lead Scoring Engine
    - Profitability Intelligence Engine
    - Commercial Risk Assessment Engine
    - Autonomous Tool-Calling Agent
    - Persistent SQLite Memory
    - Memory-Augmented Strategic Reasoning
    - Live UK Procurement Intelligence

    ### Technology Stack

    - Python
    - OpenAI Responses API
    - Streamlit
    - SQLite
    - Pandas
    - REST APIs
    - GitHub

    ### Responsible AI

    APEX provides commercial decision support.
    Financial estimates and prototype risk scores
    require independent verification before
    binding commercial decisions.
    """)
