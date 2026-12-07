import streamlit as st
st.title("dread")
st.markdown("welcome to your crypto dashboard")
import pandas as pd
df = pd.DataFrame([10,20,15])
st.line_chart(df)
st.header("market over-dread coin")
st.markdown("dreadcoin/<span style='color:red;dreadcoin/span>")
st.metric("coin price",100)
st.slider("select range",0,100)
