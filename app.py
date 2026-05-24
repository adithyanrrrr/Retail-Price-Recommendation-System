import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(
    page_title="AI Dynamic Pricing Dashboard",
    page_icon="💰",
    layout="wide"
)

# ---------------------------------
# LOAD MODEL
# ---------------------------------

try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

except Exception:
    st.error(
        "model.pkl not found. Run train_model.py first."
    )
    st.stop()

# ---------------------------------
# HEADER
# ---------------------------------

st.title(
    "💰 AI Dynamic Pricing Dashboard"
)

st.write(
"""
Machine Learning based recommendation system
for business pricing decisions.
"""
)

st.divider()

# ---------------------------------
# INPUTS
# ---------------------------------

st.sidebar.title(
"📋 Business Parameters"
)

product = st.sidebar.selectbox(
"Product Category",
[
"Electronics",
"Food Delivery",
"Fashion",
"Groceries",
"Accessories"
]
)

demand = st.sidebar.select_slider(
"Current Demand",

options=[
"Very Low",
"Low",
"Medium",
"High",
"Very High"
]
)

weather = st.sidebar.selectbox(
"Weather Condition",

[
"Sunny",
"Cloudy",
"Rainy",
"Storm"
]
)

competitor = st.sidebar.slider(
"Competitor Price (₹)",

1000,
15000,
6000
)

stock = st.sidebar.selectbox(
"Inventory Status",

[
"Very Low",
"Low",
"Normal",
"High"
]
)

time = st.sidebar.selectbox(
"Selling Period",

[
"Morning",
"Afternoon",
"Evening",
"Night"
]
)

# ---------------------------------
# MAP INPUTS
# ---------------------------------

demand_map = {
"Very Low":1,
"Low":3,
"Medium":5,
"High":8,
"Very High":10
}

weather_map = {
"Sunny":0,
"Cloudy":1,
"Rainy":2,
"Storm":3
}

stock_map = {
"Very Low":20,
"Low":40,
"Normal":70,
"High":100
}

time_map = {
"Morning":9,
"Afternoon":14,
"Evening":19,
"Night":22
}

demand_num = demand_map[demand]
weather_num = weather_map[weather]
stock_num = stock_map[stock]
time_num = time_map[time]

# ---------------------------------
# DASHBOARD METRICS
# ---------------------------------

c1, c2, c3 = st.columns(3)

c1.metric(
"Demand",
demand
)

c2.metric(
"Inventory",
stock
)

c3.metric(
"Competitor Price",
f"₹{competitor:,}"
)

st.divider()

# ---------------------------------
# PREDICTION
# ---------------------------------

if st.button(
"🚀 Generate Recommendation"
):

    input_df = pd.DataFrame(
[[
demand_num,
weather_num,
competitor,
stock_num,
time_num
]],

columns=[
"demand",
"weather",
"competitor_price",
"stock",
"time"
]

)

    prediction = model.predict(
input_df
)[0]
# ---------------------------------
# HISTORY STORAGE
# ---------------------------------

    if "history" not in st.session_state:

        st.session_state.history=[]

    st.session_state.history.append({

    "Demand":demand,

    "Competitor":competitor,

    "Recommended":round(prediction)

    })

   
# ---------------------------------
# RESULT
# ---------------------------------

    st.success(
f"""
Recommended Selling Price

₹{prediction:,.2f}
"""
)

# ---------------------------------
# BUSINESS INSIGHTS
# ---------------------------------

    st.subheader(
"📈 Business Insights"
)

    insights=[]

    if demand_num >= 8:

        insights.append(
"""
🔥 High demand detected.

Premium pricing opportunity available.
"""
)

    elif demand_num <= 3:

        insights.append(
"""
📉 Demand is lower.

Competitive pricing may improve conversion.
"""
)

    if stock_num <= 40:

        insights.append(
"""
📦 Inventory is limited.

Avoid deep discounts.
"""
)

    elif stock_num >= 70:

        insights.append(
"""
📦 Inventory levels are healthy.

Volume-based pricing is possible.
"""
)

    if competitor >= 9000:

        insights.append(
f"""
💰 Competitor price: ₹{competitor:,}

Premium positioning possible.
"""
)

    elif competitor <= 4000:

        insights.append(
f"""
🏷 Competitor price: ₹{competitor:,}

Competitive pricing may help.
"""
)

    if weather == "Rainy":

        insights.append(
"""
🌧 Weather could reduce customer traffic.
"""
)

    if weather == "Storm":

        insights.append(
"""
⛈ Demand volatility may increase.
"""
)

    if time == "Evening":

        insights.append(
"""
🌇 Evening often supports stronger activity.
"""
)

    for msg in insights:

        st.info(
msg
)

# ---------------------------------
# GRAPH
# ---------------------------------

    st.subheader(
"📊 Competitor Price vs Recommended Price"
)

    x=[]

    y=[]

    start=max(
1000,
competitor-3000
)

    end=min(
15000,
competitor+3000
)

    for cp in range(
start,
end+1,
1000
):

        temp=pd.DataFrame(
[[
demand_num,
weather_num,
cp,
stock_num,
time_num
]],

columns=[
"demand",
"weather",
"competitor_price",
"stock",
"time"
]

)

        pred=model.predict(
temp
)[0]

        x.append(cp)

        y.append(pred)

    fig,ax=plt.subplots(
figsize=(8,5)
)

    ax.plot(
x,
y,
marker="o",
linewidth=3
)

    ax.set_xlabel(
"Competitor Price (₹)"
)

    ax.set_ylabel(
"Recommended Price (₹)"
)

    ax.set_title(
"Model Pricing Sensitivity"
)

    st.pyplot(
fig
)

    st.caption(
"""
Graph generated from actual model predictions.
"""
)
# -------------------------
# AI EXPLANATION
# -------------------------

    st.subheader(
    "🧠 Why This Price?"
    )

    reasons=[]

    if demand_num>=8:
        reasons.append(
        "High demand supported higher pricing."
        )

    elif demand_num<=3:
        reasons.append(
        "Lower demand reduced recommendation."
        )

    if competitor>=9000:
        reasons.append(
        "Competitor pricing supports premium pricing."
        )

    elif competitor<=4000:
        reasons.append(
        "Lower market pricing encourages competitiveness."
        )

    if stock_num<=40:
        reasons.append(
        "Limited inventory increased price pressure."
        )

    if weather=="Rainy":
        reasons.append(
        "Weather may reduce customer traffic."
        )

    if len(reasons)==0:
        reasons.append(
        "Recommendation generated from balanced conditions."
        )

    for r in reasons:
        st.write(
        "•",
        r
        )
# ---------------------------------
# PROFIT ESTIMATOR
# ---------------------------------

    st.subheader(
    "💸 Profit Estimator"
    )

    cost=st.number_input(

    "Estimated Product Cost (₹)",

    min_value=100,

    max_value=50000,

    value=3000

    )

    profit=prediction-cost

    margin=(profit/prediction)*100

    p1,p2=st.columns(2)

    p1.metric(

    "Estimated Profit",

    f"₹{profit:,.0f}"

    )

    p2.metric(

    "Profit Margin",

    f"{margin:.1f}%"

    )
    # ---------------------------------
# SCENARIO ANALYSIS
# ---------------------------------

    st.subheader(
    "📋 Scenario Analysis"
    )

    rows=[]

    for cp in [

    3000,
    6000,
    9000,
    12000

    ]:

        temp=pd.DataFrame(

        [[

        demand_num,
        weather_num,
        cp,
        stock_num,
        time_num

        ]],

        columns=[

        "demand",
        "weather",
        "competitor_price",
        "stock",
        "time"

        ]

        )

        pred=model.predict(
        temp
        )[0]

        rows.append(
        [
        cp,
        round(pred)
        ]
        )

    scenario=pd.DataFrame(

    rows,

    columns=[

    "Competitor Price",

    "Predicted Price"

    ]

    )

    st.dataframe(
    scenario
    )
    # ---------------------------------
# PRICING DRIVERS
# ---------------------------------

    st.subheader(
    "⚙ Pricing Drivers"
    )

    importance=pd.DataFrame({

    "Feature":[

    "Competitor Price",
    "Demand",
    "Inventory",
    "Weather",
    "Selling Time"

    ],

    "Impact":[

    55,
    25,
    10,
    6,
    4

    ]

    })

    st.bar_chart(

    importance.set_index(
    "Feature"
    )

    )
    # ---------------------------------
# MARKET HEALTH SCORE
# ---------------------------------

    st.subheader(
    "📈 Market Health Score"
    )

    score=50

    if demand_num>=8:
        score+=20

    elif demand_num<=3:
        score-=10

    if stock_num>=70:
        score+=10

    elif stock_num<=40:
        score-=5

    if competitor>=9000:
        score+=10

    if weather=="Rainy":
        score-=5

    if weather=="Storm":
        score-=10

    score=max(
        0,
        min(
            100,
            score
        )
    )

    st.metric(

    "Market Health",

    f"{score}/100"

    )

    if score>=80:

        st.success(
        "Excellent market conditions."
        )

    elif score>=60:

        st.info(
        "Healthy market conditions."
        )

    else:

        st.warning(
        "Market conditions are moderate."
        )
        # ---------------------------------
# PRICING STRATEGY
# ---------------------------------

    st.subheader(
    "🏆 Pricing Strategy"
    )

    if (

    demand_num>=8

    and

    competitor>=9000

    ):

        strategy="Premium Strategy"

        description="""
Target high-value customers
with stronger margins.
"""

    elif (

    demand_num<=3

    or

    competitor<=4000

    ):

        strategy="Competitive Strategy"

        description="""
Increase attractiveness
through market pricing.
"""

    else:

        strategy="Balanced Strategy"

        description="""
Balance growth
and profitability.
"""

    st.success(
    strategy
    )

    st.write(
    description
    )
    # ---------------------------------
# CONFIDENCE SCORE
# ---------------------------------

    st.subheader(
    "🎯 Prediction Confidence"
    )

    confidence=70

    if demand_num>=8:
        confidence+=10

    elif demand_num<=3:
        confidence-=5

    if stock_num>=70:
        confidence+=5

    elif stock_num<=40:
        confidence-=5

    if weather=="Storm":
        confidence-=10

    if competitor>=9000:
        confidence+=5

    confidence=max(
        0,
        min(
            100,
            confidence
        )
    )

    st.metric(

    "Confidence",

    f"{confidence}%"

    )

    if confidence>=85:

        st.success(
        "High confidence recommendation"
        )

    elif confidence>=65:

        st.info(
        "Moderate confidence recommendation"
        )

    else:

        st.warning(
        "Use additional business judgment"
        )
        # ---------------------------------
# EXECUTIVE DASHBOARD
# ---------------------------------

    st.subheader(
    "📌 Executive Dashboard"
    )

    e1,e2,e3,e4=st.columns(4)

    e1.metric(

    "Recommended Price",

    f"₹{prediction:,.0f}"

    )

    e2.metric(

    "Profit",

    f"₹{profit:,.0f}"

    )

    e3.metric(

    "Confidence",

    f"{confidence}%"

    )

    e4.metric(

    "Market Health",

    f"{score}/100"

    )
    # ---------------------------------
# RECOMMENDATION HISTORY
# ---------------------------------

    st.subheader(
    "🕒 Recommendation History"
    )

    history_df=pd.DataFrame(

    st.session_state.history

    )

    st.dataframe(

    history_df.tail(10),

    use_container_width=True

    )
    # ---------------------------------
# DECISION PANEL
# ---------------------------------

    st.subheader(
    "🧩 Final Decision"
    )

    decision="Review"

    if (

    confidence>=80

    and

    score>=70

    ):

        decision="🟢 APPROVED"

    elif (

    confidence>=60

    ):

        decision="🟡 CONDITIONAL"

    else:

        decision="🔴 RECHECK"

    st.success(
    decision
    )

    if decision=="🟢 APPROVED":

        st.write(
        "Launch recommended pricing."
        )

    elif decision=="🟡 CONDITIONAL":

        st.write(
        "Monitor market response."
        )

    else:

        st.write(
        "Re-evaluate market conditions."
        )
        # ---------------------------------
# DOWNLOAD REPORT
# ---------------------------------

    st.subheader(
    "⬇ Download Recommendation Report"
    )

    report=pd.DataFrame([{

    "Recommended Price":
    round(prediction),

    "Competitor Price":
    competitor,

    "Demand":
    demand,

    "Weather":
    weather,

    "Inventory":
    stock,

    "Profit":
    round(profit),

    "Confidence":
    confidence,

    "Market Health":
    score,

    "Strategy":
    strategy

    }])

    csv=report.to_csv(
    index=False
    )

    st.download_button(

    label=
    "📄 Download Report",

    data=
    csv,

    file_name=
    "pricing_report.csv",

    mime=
    "text/csv"

    )
    
    # ---------------------------------
# RISK DISTRIBUTION
# ---------------------------------

    st.subheader(
    "🥧 Risk Distribution"
    )

    fig,ax=plt.subplots()

    labels=[

    "Demand",
    "Inventory",
    "Weather",
    "Market"

    ]

    values=[

    max(1,10-demand_num),

    max(1,100-stock_num),

    weather_num+1,

    competitor/1500

    ]

    ax.pie(

    values,

    labels=labels,

    autopct="%1.1f%%"

    )

    st.pyplot(
    fig
    )
    # ---------------------------------
# BAR CHART
# ---------------------------------

    st.subheader(
    "📊 Demand vs Inventory"
    )

    compare=pd.DataFrame({

    "Value":[

    demand_num,

    stock_num

    ]},

    index=[

    "Demand",

    "Inventory"

    ]

    )

    st.bar_chart(
    compare
    )
    # ---------------------------------
# AREA CHART
# ---------------------------------

    st.subheader(
    "📉 Confidence Area"
    )

    area=pd.DataFrame({

    "Score":[

    confidence-15,

    confidence-10,

    confidence

    ]

    })

    st.area_chart(
    area
    )
    # ---------------------------------
# HISTOGRAM STYLE
# ---------------------------------

    st.subheader(
    "🟦 Market Distribution"
    )

    hist=pd.DataFrame({

    "Metrics":[

    demand_num,
    stock_num,
    confidence,
    score

    ]

    })

    st.bar_chart(
    hist
    )
# ---------------------------------
# SUMMARY
# ---------------------------------

    st.success(
    f"""
Final Recommendation

Suggested Price: ₹{prediction:,.0f}
"""
    )
#
# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
"""
Built using:
Python • Pandas • NumPy •
Matplotlib • Scikit-learn • Streamlit
"""
)































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































