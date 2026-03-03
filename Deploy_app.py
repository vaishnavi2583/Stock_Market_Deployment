#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
import pickle
import pandas as pd


# In[ ]:


# Load model
with open("sarima_mod_dep.pkl", "rb") as f:
    model = pickle.load(f)


# In[ ]:


st.title("Reliance Stock Price Forecast (SARIMA)")


# In[ ]:


st.write("Enter number of future days to predict:")


# In[ ]:


steps = st.number_input("Days to Forecast", min_value=1, max_value=60, value=10)


# In[ ]:


if st.button("Predict"):
    forecast = model.forecast(steps=steps)

    forecast_df = pd.DataFrame({
        "Day": range(1, steps + 1),
        "Predicted Price": forecast
    })

    st.subheader("Forecast Results")
    st.dataframe(forecast_df)

    st.line_chart(forecast_df.set_index("Day"))


# In[ ]:




