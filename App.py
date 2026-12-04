
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="BlueFin Robo Advisor",
    page_icon="💠",
    layout="wide"
)

# Custom blue background and styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #052b59, #0878bd, #12a5df);
    color: white;
}
[data-testid="stSidebar"] {
    background-color: #06264b;
}
h1, h2, h3, p, label {
    color: white !important;
}
div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.12);
    padding: 15px;
    border-radius: 12px;
}
.stButton>button {
    background-color: white;
    color: #064477;
    border-radius: 8px;
    font-weight: bold;
}
.stButton>button:hover {
    background-color: #d7efff;
    color: #063b70;
}
</style>
""", unsafe_allow_html=True)

# Application title
st.title("💠 BlueFin Robo Advisor")
st.subheader("Smart Investment Planning Dashboard")

st.write(
    "Welcome to BlueFin! Explore investment risk profiles "
    "and illustrative portfolio allocations."
)

st.info(
    "This application is an educational demonstration. "
    "It does not provide personalized financial advice."
)

# Sidebar inputs
st.sidebar.header("Investor Information")

name = st.sidebar.text_input("Enter your name")

investment_goal = st.sidebar.selectbox(
    "Investment Goal",
    ["General Savings", "Education", "Long-Term Growth", "Understanding Risk"]
)

investment_amount = st.sidebar.number_input(
    "Example Investment Amount",
    min_value=0,
    value=10000,
    step=1000
)

time_period = st.sidebar.selectbox(
    "Investment Time Horizon",
    ["Under 3 Years", "3-5 Years", "6-10 Years", "More than 10 Years"]
)

risk_tolerance = st.sidebar.selectbox(
    "Risk Tolerance",
    ["Low", "Medium", "High"]
)

# Portfolio examples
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

# Determine educational risk profile
def calculate_profile(time_period, risk_tolerance):

    score = {
        "Under 3 Years": 0,
        "3-5 Years": 1,
        "6-10 Years": 2,
        "More than 10 Years": 3
    }[time_period]

    score += {
        "Low": 0,
        "Medium": 1,
        "High": 2
    }[risk_tolerance]

    if score <= 1:
        return "Conservative"
    elif score <= 3:
        return "Balanced"
    else:
        return "Growth"


# Generate profile
if st.sidebar.button("Generate Portfolio"):

    if investment_amount <= 0:
        st.error("Please enter an amount greater than zero.")

    else:
        profile = calculate_profile(
            time_period,
            risk_tolerance
        )

        allocation = portfolios[profile]

        st.success(f"Welcome {name or 'Investor'}!")

        st.header("Your Educational Investment Profile")

        col1, col2, col3 = st.columns(3)

        col1.metric("Risk Profile", profile)
        col2.metric("Example Amount", f"{investment_amount:,.0f}")
        col3.metric("Time Horizon", time_period)

        st.subheader("Portfolio Allocation")

        df = pd.DataFrame({
            "Asset Class": list(allocation.keys()),
            "Allocation (%)": list(allocation.values())
        })

        # Calculate illustrative amounts
        df["Example Amount"] = (
            df["Allocation (%)"] / 100 * investment_amount
        )

        # Portfolio pie chart
        fig = px.pie(
            df,
            names="Asset Class",
            values="Allocation (%)",
            hole=0.45,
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
            font_color="white",
            title_font_color="white"
        )

        st.plotly_chart(fig, use_container_width=True)

        # Display portfolio details
        st.subheader("Investment Breakdown")

        st.dataframe(
            df.style.format({
                "Allocation (%)": "{:.1f}%",
                "Example Amount": "{:,.2f}"
            }),
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Profile Explanation")

        explanations = {
            "Conservative":
                "This example gives more weight to bonds and cash. "
                "It focuses on lower volatility, although risk remains.",

            "Balanced":
                "This example combines bonds, cash and shares "
                "to demonstrate a balanced approach.",

            "Growth":
                "This example gives more weight to shares. "
                "It has greater potential volatility and possible losses."
        }

        st.info(explanations[profile])

        st.warning(
            "Important: These percentages are educational examples, "
            "not recommendations. Investments can lose value. "
            "Actual financial decisions require consideration of "
            "individual circumstances and qualified advice."
        )

# Footer
st.markdown("---")
st.markdown(
    "💠 BlueFin Robo Advisor | Educational Project | Built with Streamlit"
)

