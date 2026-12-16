from datetime import datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

import torch
from copy import deepcopy as dc
from sklearn.preprocessing import MinMaxScaler

# Load data file, in my case we have csv file.

path = 'train.csv'

def load_data(path):
    df = pd.read_csv(path)
    return df


def clean_data(df):
    df = df[['date', 'sales']]
    df['date'] = pd.to_datetime(['date'])
    df = df.dropna()


    # generate some required feature for model.
    # we will use lag. With lag create columns.
    # we here we pass lookback means previous value or number of back steps.



    def prepare_dataframe_for_model(df, n_steps):
        df = dc(df)
        df.set_index('date', inplace=True)
        for i in range(1, n_steps):  # starting from 1 to number of step.
            df[f'sales(t-{i})'] = df['sales'].shift(i)  # lag
        df.dropna(inplace=True)  # droping Nan value
        return df  # returning df


    lookback = 7  # number of step 7.
    shifted_df = prepare_dataframe_for_model(df, lookback)  # passed our data frmae.
    shifted_df.head()
    return df


def df_to_numpy(df):
    df = df.to_numpy()

    return df, df.shape


scaler = MinMaxScaler()
def df_scalling(df):
    df = df_to_numpy(df)
    df = scaler.fit_transform(df)
    return df


def train_test_split(df):
    # Selecting target and training set
    # X is training and y for target.

    X = df_scalling(df)[:, 1:]
    y = df_scalling(df)[:, 0]

    X = dc(np.flip(X, axis=1))
    # 95% will use for training and remaining for testing.
    split_index = int(len(X) * 0.95)
    X_train = X[:split_index]
    X_test = X[split_index:]

    y_train = y[:split_index]
    y_test = y[split_index:]

    X_train = X_train.reshape((-1, 6, 1))
    X_test = X_test.reshape((-1, 6, 1))

    y_train = y_train.reshape((-1, 1))
    y_test = y_test.reshape((-1, 1))

    # put it on tensor
    X_train = torch.tensor(X_train).float()
    y_train = torch.tensor(y_train).float()
    X_test = torch.tensor(X_test).float()
    y_test = torch.tensor(y_test).float()


print(load_data(path))
# print(pd.read_csv('train.csv'))