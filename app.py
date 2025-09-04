import streamlit as st
import pandas as pd
import requests
import plotly.graph_objects as go

st.set_page_config(page_title="Most Powerful Trading App", layout="wide")

st.title("🚀 Welcome to the Most Powerful Trading App")
st.markdown("### This is a **Premium Tool** for Smart Traders 🔥")

st.info("🔑 To access this app, you need a **Monthly Premium Subscription**")
st.write("💵 Subscription Fee: **2000 PKR / Month**")
st.write("📲 Send payment to EasyPaisa Account: **03198322695**")

payment_done = st.checkbox("✅ I have sent the payment (2000 PKR) to the above EasyPaisa number")

if not payment_done:
    st.warning("⚠️ Please complete payment to unlock the app features.")
    st.stop()

st.success("✅ Payment confirmed! You now have full access to the trading tool.")

st.subheader("📊 Live Market Heatmap (Top 20 Coins)")

url = "https://api.binance.com/api/v3/ticker/24hr"
response = requests.get(url).json()
df = pd.DataFrame(response)

df = df[["symbol", "lastPrice", "priceChangePercent", "volume"]]

df["lastPrice"] = pd.to_numeric(df["lastPrice"], errors="coerce")
df["priceChangePercent"] = pd.to_numeric(df["priceChangePercent"], errors="coerce")
df["volume"] = pd.to_numeric(df["volume"], errors="coerce")

st.dataframe(df.head(20))

st.subheader("🐋 Whale Activity Detector (Top 10 by Volume)")
top_volume = df.sort_values(by="volume", ascending=False).head(10)
st.table(top_volume)

st.subheader("📈 Top 5 Gainers")
gainers = df.sort_values(by="priceChangePercent", ascending=False).head(5)
st.table(gainers)

fig = go.Figure([go.Bar(x=gainers["symbol"], y=gainers["priceChangePercent"], marker_color="green")])
fig.update_layout(title="Top 5 Gainers (%)", yaxis_title="Price Change %")
st.plotly_chart(fig)

st.subheader("📉 Top 5 Losers")
losers = df.sort_values(by="priceChangePercent", ascending=True).head(5)
st.table(losers)

fig = go.Figure([go.Bar(x=losers["symbol"], y=losers["priceChangePercent"], marker_color="red")])
fig.update_layout(title="Top 5 Losers (%)", yaxis_title="Price Change %")
st.plotly_chart(fig)

st.subheader("🔍 Search Any Coin")
coin = st.text_input("Enter coin symbol (e.g. BTCUSDT):")

if coin:
    result = df[df["symbol"] == coin.upper()]
    if not result.empty:
        st.write(result)

        price = float(result["lastPrice"].values[0])
        change = float(result["priceChangePercent"].values[0])

        fig = go.Figure([go.Bar(x=[coin.upper()], y=[change], marker_color="blue")])
        fig.update_layout(title=f"{coin.upper()} Price Change %")
        st.plotly_chart(fig)

        if change > 0:
            st.success(f"📈 {coin.upper()} is going UP 🔼")
        elif change < 0:
            st.error(f"📉 {coin.upper()} is going DOWN 🔽")
        else:
            st.info(f"➖ {coin.upper()} is stable right now.")
    else:
        st.error("❌ Coin not found! Please check symbol again.")
