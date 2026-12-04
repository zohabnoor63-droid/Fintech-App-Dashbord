
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="BlueFin Robo Advisor",
    page_icon="💠",
    layout="wide"
)

# --------------------------------
# BLUE BACKGROUND DESIGN
# --------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #052B59,
        #075E9E,
        #087FBF
    );
}

[data-testid="stSidebar"] {
    background-color: #06264B;
}

h1, h2, h3, p, label {
    color: white !important;
}

div[data-testid="stMetric"] {
    background-color: rgba(255,255,255,0.12);
    padding: 15px;
    border-radius: 12px;
}

.stButton > button {
    background-color: white;
    color: #064477;
    border-radius: 8px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------
# APPLICATION HEADER
# --------------------------------

st.title("💠 BlueFin Robo Advisor")

st.subheader("Smart Investment Planning Dashboard")

st.write(
    "Welcome to BlueFin Robo Advisor. "
    "Explore educational risk profiles and example portfolio allocations."
)

st.info(
    "This application is an educational project. "
    "It does not provide personalized financial advice."
)

# --------------------------------
# INVESTOR INFORMATION
# --------------------------------

st.sidebar.title("Investor Information")

name = st.sidebar.text_input(
    "Enter Your Name"
)

investment_goal = st.sidebar.selectbox(
    "Investment Goal",
    [
        "General Savings",
        "Education",
        "Long-Term Growth",
        "Understanding Risk"
    ]
)

investment_amount = st.sidebar.number_input(
    "Example Investment Amount",
    min_value=0,
    value=10000,
    step=1000
)

time_period = st.sidebar.selectbox(
    "Investment Time Horizon",
    [
        "Under 3 Years",
        "3-5 Years",
        "6-10 Years",
        "More than 10 Years"
    ]
)

risk_tolerance = st.sidebar.selectbox(
    "Risk Tolerance",
    [
        "Low",
        "Medium",
        "High"
    ]
)

# --------------------------------
# PORTFOLIO DATA
# --------------------------------

portfolios = {
    "Conservative": {
        "Cash / Savings": 20,
        "Bonds": 60,
        "Shares": 20
    },

    "Balanced": {
        "Cash / Savings": 10,
        "Bonds": 40,
        "Shares": 50
    },

    "Growth": {
        "Cash / Savings": 5,
        "Bonds": 25,
        "Shares": 70
    }
}

# --------------------------------
# RISK PROFILE FUNCTION
# --------------------------------

def calculate_profile(period, risk):

    period_score = {
        "Under 3 Years": 0,
        "3-5 Years": 1,
        "6-10 Years": 2,
        "More than 10 Years": 3
    }

    risk_score = {
        "Low": 0,
        "Medium": 1,
        "High": 2
    }

    score = period_score[period] + risk_score[risk]

    if score <= 1:
        return "Conservative"

    elif score <= 3:
        return "Balanced"

    else:
        return "Growth"


# --------------------------------
# GENERATE PORTFOLIO BUTTON
# --------------------------------

if st.sidebar.button("Generate Portfolio"):

    if investment_amount <= 0:

        st.error("Please enter an amount greater than zero.")

    else:

        profile = calculate_profile(
            time_period,
            risk_tolerance
        )

        allocation = portfolios[profile]

        # --------------------------------
        # INVESTMENT SUMMARY
        # --------------------------------

        st.success(
            "Welcome " + (name if name else "Investor") + "!"
        )

        st.header("Your Educational Investment Profile")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Risk Profile",
            profile
        )

        col2.metric(
            "Example Amount",
            "{:,.0f}".format(investment_amount)
        )

        col3.metric(
            "Time Horizon",
            time_period
        )

        st.write("Investment Goal:", investment_goal)

        # --------------------------------
        # PORTFOLIO DATAFRAME
        # --------------------------------

        df = pd.DataFrame({
            "Asset Class": list(allocation.keys()),
            "Allocation (%)": list(allocation.values())
        })

        df["Example Amount"] = (
            df["Allocation (%)"] / 100
        ) * investment_amount

        # --------------------------------
        # PORTFOLIO CHART
        # --------------------------------

        st.subheader("Portfolio Allocation")

        fig = px.pie(
            df,
            names="Asset Class",
            values="Allocation (%)",
            hole=0.4,
            title="Illustrative Portfolio Distribution",
            color_discrete_sequence=[
                "#8BE0FF",
                "#2389DA",
                "#FFD166"
            ]
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # --------------------------------
        # INVESTMENT BREAKDOWN
        # --------------------------------

        st.subheader("Investment Breakdown")

        display_df = df.copy()

        display_df["Allocation (%)"] = (
            display_df["Allocation (%)"].astype(str) + "%"
        )

        display_df["Example Amount"] = (
            display_df["Example Amount"].map(
                lambda x: "{:,.2f}".format(x)
            )
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        # --------------------------------
        # PROFILE EXPLANATION
        # --------------------------------

        st.subheader("Profile Explanation")

        explanations = {
            "Conservative":
                "This example gives more importance to bonds "
                "and cash. It demonstrates a lower-volatility "
                "approach, although risks still exist.",

            "Balanced":
                "This example combines cash, bonds and shares "
                "to demonstrate a balanced portfolio.",

            "Growth":
                "This example gives more importance to shares. "
                "It demonstrates a higher-volatility portfolio."
        }

        st.info(explanations[profile])

        # --------------------------------
        # DISCLAIMER
        # --------------------------------

        st.warning(
            "Investment values can increase or decrease. "
            "These allocations are educational examples, "
            "not personal investment recommendations. "
            "Consider your circumstances and seek qualified "
            "financial advice before making real decisions."
        )

# --------------------------------
# FOOTER
# --------------------------------

st.markdown("---")

st.markdown(
    "💠 BlueFin Robo Advisor | Educational Project | Streamlit"
)
