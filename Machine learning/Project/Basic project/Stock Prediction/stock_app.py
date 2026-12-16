import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler
from tensorflow import keras

# model = load_model("C:\\Users\\BKJST\\Desktop\\python\\Machine learning\\Project\\Basic project\\Stock Prediction\stock prediction model.keras")

model = keras.models.load_model("C:\\Users\\BKJST\\Desktop\\python\\Machine learning\\Project\\Basic project\\Stock Prediction\stock prediction model.keras")
model.summary()


st.header('Stock Market Predictor')
stock = st.text_input('Enter Stock Symbol', 'GOOG')

start = '2015-01-01'
end = '2025-06-17'

df = yf.download(stock, start, end)

st.subheader('Stock Data')
st.write(df)


train_df = pd.DataFrame(df.Close[0:int(len(df)*0.80)])
test_df = pd.DataFrame(df.Close[int(len(df)*0.80):len(df)])

scaler = MinMaxScaler()

past_100_days = train_df.tail(100)

test_df = pd.concat([past_100_days, test_df], ignore_index = True)
test_scale_df = scaler.fit_transform(test_df)

st.subheader("Price vs Moving Average 50")
mov_avg_50_days = df.Close.rolling(50).mean()
fig1 = plt.figure(figsize = (10,8))
plt.plot(mov_avg_50_days,'r')
plt.plot(df.Close,'g')
plt.show()
st.pyplot(fig1)


st.subheader("Price vs Moving Average 100 ")
mov_avg_100_days = df.Close.rolling(100).mean()
fig2 = plt.figure(figsize = (10,8))
plt.plot(mov_avg_50_days,'r')
plt.plot(df.Close,'g')
plt.title('Price vs Moving Average 100')
plt.show()
st.pyplot(fig2)


st.subheader("Price vs Mov Avg. 50 vs Mov  Avg 100")
mov_avg_100_days = df.Close.rolling(100).mean()
fig3 = plt.figure(figsize=(8,6))
plt.plot(mov_avg_50_days,'r')
plt.plot(mov_avg_100_days,'b')
plt.plot(df.Close,'g')
plt.show()
st.pyplot(fig3)

st.subheader("Price vs Mov Avg. 100 vs Mov  Avg 200")
mov_avg_200_days = df.Close.rolling(200).mean()
fig4 = plt.figure(figsize=(8,6))
plt.plot(mov_avg_100_days,'r')
plt.plot(mov_avg_200_days,'b')
plt.plot(df.Close,'g')
plt.show()
st.pyplot(fig4)

x = []
y = []

for i in range(100, test_scale_df.shape[0]):
    x.append(test_scale_df[i-100:i])
    y.append(test_scale_df[i,0])

x, y = np.array(x), np.array(y)

y_predict = model(x)

scale = 1/scaler.scale_
y_predict = y_predict * scale
y = y*scale

st.subheader('Original Price VS Predicted Price')
fig5 = plt.figure(figsize = (12,7))
plt.plot(y, 'g', label = 'Original Price')
plt.plot(y_predict,'r', label = 'Predicted Price')

plt.xlabel('Date')
plt.ylabel('Price')

plt.legend()
plt.show()
st.pyplot(fig5)