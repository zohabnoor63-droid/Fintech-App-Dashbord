
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="BlueFin Robo Advisor",page_icon="💠",layout="wide")

# Blue Background
st.markdown("""
<style>
.stApp{background:linear-gradient(135deg,#052B59,#075E9E,#087FBF);}
[data-testid="stSidebar"]{background-color:#06264B;}
h1,h2,h3,p,label{color:white !important;}
div[data-testid="stMetric"]{background:rgba(255,255,255,0.12);padding:12px;border-radius:10px;}
.stButton>button{background:white;color:#064477;border-radius:8px;font-weight:bold;}
</style>
""",unsafe_allow_html=True)

# Header
st.title("💠 BlueFin Robo Advisor")
st.subheader("Smart Investment Planning Dashboard")
st.write("Welcome to BlueFin Robo Advisor. Explore educational investment profiles and portfolio allocation.")
st.info("This is an educational demonstration, not personalized financial advice.")

# Sidebar
st.sidebar.title("Investor Information")
name=st.sidebar.text_input("Enter Your Name")
goal=st.sidebar.selectbox("Investment Goal",["General Savings","Education","Long-Term Growth","Understanding Risk"])
amount=st.sidebar.number_input("Example Investment Amount",min_value=0,value=10000,step=1000)
period=st.sidebar.selectbox("Investment Time Horizon",["Under 3 Years","3-5 Years","6-10 Years","More than 10 Years"])
risk=st.sidebar.selectbox("Risk Tolerance",["Low","Medium","High"])

# Portfolio Allocation
portfolios={
"Conservative":{"Cash / Savings":20,"Bonds":60,"Shares":20},
"Balanced":{"Cash / Savings":10,"Bonds":40,"Shares":50},
"Growth":{"Cash / Savings":5,"Bonds":25,"Shares":70}
}

# Risk Calculation
def calculate_profile(period,risk):
    period_score={"Under 3 Years":0,"3-5 Years":1,"6-10 Years":2,"More than 10 Years":3}
    risk_score={"Low":0,"Medium":1,"High":2}
    score=period_score[period]+risk_score[risk]
    if score<=1:
        return "Conservative"
    elif score<=3:
        return "Balanced"
    return "Growth"

# Generate Portfolio
if st.sidebar.button("Generate Portfolio"):
    if amount<=0:
        st.error("Please enter an amount greater than zero.")
    else:
        profile=calculate_profile(period,risk)
        allocation=portfolios[profile]
        st.success("Welcome "+(name if name else "Investor")+"!")
        st.header("Your Educational Investment Profile")
        col1,col2,col3=st.columns(3)
        col1.metric("Risk Profile",profile)
        col2.metric("Example Amount",f"{amount:,.0f}")
        col3.metric("Time Horizon",period)
        st.write("Investment Goal:",goal)

        # Portfolio Data
        df=pd.DataFrame({"Asset Class":list(allocation.keys()),"Allocation (%)":list(allocation.values())})
        df["Example Amount"]=df["Allocation (%)"]*amount/100

        # Pie Chart
        st.subheader("Portfolio Allocation")
        fig=px.pie(df,names="Asset Class",values="Allocation (%)",hole=0.4,title="Portfolio Distribution",color_discrete_sequence=["#8BE0FF","#2389DA","#FFD166"])
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="white")
        st.plotly_chart(fig,use_container_width=True)

        # Portfolio Table
        st.subheader("Investment Breakdown")
        display_df=df.copy()
        display_df["Allocation (%)"]=display_df["Allocation (%)"].astype(str)+"%"
        display_df["Example Amount"]=display_df["Example Amount"].map(lambda x:f"{x:,.2f}")
        st.dataframe(display_df,use_container_width=True,hide_index=True)

        # Explanation
        st.subheader("Profile Explanation")
        explanations={
        "Conservative":"This example has more cash and bonds. It demonstrates a lower-volatility approach, although risks remain.",
        "Balanced":"This example combines cash, bonds and shares to demonstrate a balanced portfolio.",
        "Growth":"This example has more shares and demonstrates a higher-volatility portfolio."
        }
        st.info(explanations[profile])
        st.warning("Investments can lose value. These percentages are educational examples, not personal investment recommendations.")

# Footer
st.markdown("---")
st.caption("BlueFin Robo Advisor | Educational Project | Built with Streamlit")
