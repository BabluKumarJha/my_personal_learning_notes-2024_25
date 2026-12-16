import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from xgboost import XGBClassifier
from sklearn.ensemble import RandomForestClassifier
from imblearn.over_sampling import SMOTE
import pickle

df = pd.read_csv('telecom_churn_dataset.csv')
df

df = df.drop(['customerID'], axis = 1)
df

df.columns

df.describe()

df.info()

df.describe().info()

df['TotalCharges'] = df['TotalCharges'].replace({" ":"0"})

df['TotalCharges'] = df['TotalCharges'].astype(float)


df.describe().info()

df.describe().isnull().sum()

df.describe().sum()

df.describe().value_counts()

def plot_histogram(df, column_name):
    
    plt.figure(figsize = (13, 6))
    sns.histplot(df[column_name], kde = True)
    plt.title(f'Distribution of {column_name}')

    col_mean = df[column_name].mean()
    col_median = df[column_name].median()

    plt.axvline(col_mean, color = 'r', linestyle = "--", linewidth = 1, label = 'Col_mean')
    plt.axvline(col_median, color = 'b', linestyle = "--", linewidth = 1, label = 'Col_median')


    plt.legend()
    plt.show()

plot_histogram(df, 'TotalCharges')

plot_histogram(df, 'MonthlyCharges')

plot_histogram(df, 'tenure')

def box_plot(df, column_name):
    
    plt.figure(figsize = (10, 6))
    sns.boxplot(y = df[column_name])
    plt.title(f'Box plot of {column_name}')

    
    plt.show()

box_plot(df, 'tenure')

box_plot(df, 'MonthlyCharges')

box_plot(df, 'TotalCharges')

plt.figure(figsize = (12,6))
sns.heatmap(df[['tenure', 'MonthlyCharges', 'TotalCharges']].corr(), annot = True,
             cmap = 'coolwarm', fmt = ".2f")
plt.title('Correlation Heatmap')
plt.show()

object_cols = df.select_dtypes(include = 'object').columns.to_list()

object_cols = ['SeniorCitizen'] + object_cols

for col in object_cols:
    plt.figure(figsize = (8,6))
    sns.countplot(x = df[col])
    plt.title(f'Count plot of {col}')
    plt.show()

df['Churn'].unique()

unique_values_per_column = {col: df[col].unique() for col in df.columns}
unique_values_per_column

df.Churn = df.Churn.replace({'Yes':1, "No":0})
df.head(3)

df.Churn.value_counts()

object_columns = df.select_dtypes(include='object').columns
object_columns

import pickle
from sklearn.preprocessing import LabelEncoder

encoders = {}

for column in object_columns:
    label_encoder = LabelEncoder()
    df[column] = label_encoder.fit_transform(df[column])  # Transform feature
    encoders[column] = label_encoder  # Store encoder in dictionary

# Save the complete dictionary **after** processing all columns
with open('encoders.pkl', 'wb') as f:
    pickle.dump(encoders, f)

print(type(encoders))
print(encoders)

from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
numerical_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']
df[numerical_cols] = scaler.fit_transform(df[numerical_cols])
print(df['Churn'].value_counts())

df.head()

X = df.drop(columns = ['Churn'])
y = df.Churn

X_train, X_test, y_train, y_test = train_test_split(X,y,
                                                    test_size = 0.2,
                                                    random_state = 42)
len(X_train) , len(X_test), len(y_train), len(y_test)

print(y_train.value_counts())




# Over sampling or up-sampling

smote = SMOTE(random_state = 42)
smote

X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)
X_train_smote.shape, y_train_smote.shape

y_train_smote.value_counts()

# Model Training.

# dictionary of models
models = {
    'Decision Tree': DecisionTreeClassifier(random_state = 42),
    'Random Forest': RandomForestClassifier(random_state = 42),
    'XGBoost' : XGBClassifier(random_forest = 42)
}
models

cv_scores = {}

for model_name, model in models.items():
    print(model_name)
    print(model)
    print("_" *50)

for model_name, model in models.items():
    print(f'Training {model_name} with default parameters')
    scores = cross_val_score(model, X_train_smote, y_train_smote, 
                             cv = 5, scoring = 'accuracy')
    
    cv_scores[model_name] = scores
    print(f'{model_name} cross-validation accuracy: {np.mean(scores):.2f}')

cv_scores



rfc = RandomForestClassifier(random_state=42)
rfc

rfc.fit(X_train_smote, y_train_smote)

y_test.value_counts()

y_test_pred = rfc.predict(X_test)

print('Accuracy Score:\n', accuracy_score(y_test, y_test_pred))
print('confusion matrix:\n', confusion_matrix(y_test, y_test_pred))
print('Classification Report:\n',classification_report(y_test, y_test_pred))

# Save trained model and load model

X.columns.tolist()

# save the trained model as a pickle file
model_data = {"model": rfc, "features_names": X.columns.tolist()}


with open("customer_churn_model_1.pkl", "wb") as f:
  pickle.dump(model_data, f)

with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler,f)

with open('customer_churn_model_1.pkl', 'rb') as f:
    medel_data = pickle.load(f)

loaded_model = model_data['model']
features_names = model_data['features_names']


loaded_model

# Features name means columns name excluding target column.
# in current scenario churn is target columns.

features_names

keys = ["gender", "SeniorCitizen", "Partner", "Dependents", "tenure", "PhoneService",
        "MultipleLines", "InternetService", "OnlineSecurity", "OnlineBackup",
        "DeviceProtection", "TechSupport", "StreamingTV", "StreamingMovies", "Contract",
        "PaperlessBilling", "PaymentMethod", "MonthlyCharges", "TotalCharges"]

values = ["Female", 0, "Yes", "No", 1, "No", "No phone service", "DSL", "No", "Yes", "No",
          "No", "No", "No", "Month-to-month", "Yes", "Electronic check", 29.85, 29.85]

# Create dictionary
input_data = dict(zip(keys, values))

print(input_data)

input_data_df = pd.DataFrame([input_data])
print(input_data_df)

def prediction(prediction):
    if prediction == 0:
        print("This customer will not churn.")
    if prediction == 1:
        print('This customer highly chances to Churn.')
    else:
        print('Invalid input.')

input_data_df.head(3)

print(encoders)

print(df.Churn)

with open("customer_churn_model_1.pkl", "rb") as f:
    model_data = pickle.load(f)

loaded_model = model_data["model"]

for column, encoder in encoders.items():
    if column in input_data_df.columns:
        # Add new labels dynamically
        new_classes = set(input_data_df[column]) - set(encoder.classes_)
        if new_classes:
            encoder.classes_ = np.append(encoder.classes_, list(new_classes))
        input_data_df[column] = encoder.transform(input_data_df[column])
        

input_data_df = input_data_df[model_data["features_names"]]  # Align feature order

input_data_df = input_data_df.round(5)

print(input_data_df.head())

for column in object_columns:
    print(f"{column}: {input_data_df[column].unique()}")

with open('encoders.pkl', 'rb') as f:
    encoders = pickle.load(f)

print("Loaded Encoders:", encoders.keys())  # Verify if all encoders exist

# Prediction

prediction = loaded_model.predict(input_data_df)
pred_prob = loaded_model.predict_proba(input_data_df)

print(f"Prediction: {'Churn' if prediction[0] ==1 else 'No Churn.'}")
print(f"Prediction Probability: {pred_prob}") 
# it will return 2 value 1st chances of target. other predict other values.
# in my case churn 1, No curn 0. first value return chances of whatever prediction is.

loaded_model = model_data["model"]
# print("Model Parameters:", loaded_model.get_params())
print(loaded_model)



