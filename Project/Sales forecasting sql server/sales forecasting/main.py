
import pandas as pd
import numpy as np
import sklearn
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.preprocessing import MinMaxScaler
import pickle



scaler = MinMaxScaler()
#-----------------------
# 1. Load Model
#--------------
with open('lr_model.pickle', 'rb') as f:
    lr_model = pickle.load(f)

with open('prophet_model.pickle', 'rb') as f:
    prophet_model = pickle.load(f)

with open('current_input.pickle', 'rb') as f:
    current_input = pickle.load(f)

with open('last_date.pickle', 'rb') as f:
    last_date = pickle.load(f)

with open('last_sales.pickle', 'rb') as f:
    last_sales = pickle.load(f)

with open('feature_scaler.pickle', 'rb') as f:
    feature_scaler = pickle.load(f)

with open('target_scaler.pickle', 'rb') as f:
    target_scaler = pickle.load(f)

print(lr_model)
print(prophet_model)
print(current_input)
print(last_date, type(last_date))
print(last_sales)

##############################################
# For linear model
#---------------------#
# 2. Define features  #
#-------------------- #
st.title('Apna Super Market')
st.header('Sales Forecasting')


with st.form("user_input"):
    # take user input
    time = st.number_input("Enter number of time day, month year for forecast", min_value=1)
    frequency = st.radio('Select Frequency:',['Date', 'Month', 'Year'])


    if frequency == 'Date':
        freq = 'D'
    elif frequency == 'Month':
        freq = 'MS'
    elif frequency == 'Year':
        freq = 'YS'


    n_months = time
    future_sales = []
    future_dates = pd.date_range(start=last_date + pd.DateOffset(months=1), periods=n_months, freq=freq)
    submit = st.form_submit_button('submit')



    if submit:
        for i in range(n_months):
            # Scale input
            scaled_input = feature_scaler.transform(current_input.reshape(1, -1))

            # Predict scaled sales difference
            scaled_diff = lr_model.predict(scaled_input)

            # Inverse transform to get actual sales difference
            actual_diff = target_scaler.inverse_transform(scaled_diff.reshape(-1, 1))[0][0]

            # Calculate next sales
            next_sales = last_sales + actual_diff
            future_sales.append(next_sales)

            # Update lag features with scaled diff
            current_input = np.roll(current_input, 1)
            current_input[0] = scaled_diff[0]  # Keep scaled value for next input

            last_sales = next_sales

        forecast_df = pd.DataFrame({'date':future_dates,"Predicted Sales":future_sales})
        print(forecast_df)

        st.dataframe(forecast_df)
        st.subheader("Machine Learning Model (Linear Regression)")


        # Create the figure and axis
        fig, ax = plt.subplots()

        # Plot the data
        ax.plot(forecast_df['date'], forecast_df['Predicted Sales'], marker='o', color='teal')

        # Customize the plot
        ax.set_title('Forecasted Sales')
        ax.set_xlabel('Date')
        ax.set_ylabel('Sales')
        ax.grid(True)
        ax.tick_params(axis='x', rotation=45)

        # Adjust layout
        plt.tight_layout()

        # Show the plot
        st.pyplot(fig)

        # plt.plot(forecast_df['date'],forecast_df['Predicted Sales'])
        # plt.show()



        #########################################
        # Prophet model
        ######################################

        forecast = prophet_model.make_future_dataframe(periods=time, freq=freq)
        forecasting = prophet_model.predict(forecast)
        print(forecasting)

        st.title('Prediction by prophet model')
        pro_fig = prophet_model.plot(forecasting, xlabel = 'Time', ylabel = 'Sales')
        pro_fig.suptitle('Prophet Model', fontsize = 20)
        st.pyplot(pro_fig)
