import sys
import os


script_dir = os.path.dirname(os.path.abspath(__file__))

sys.path.append(os.path.join(script_dir, '../code'))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

from imblearn.over_sampling import SMOTE

print("Preprocessing stack loaded successfully!")

# Load dataset
df = pd.read_csv(
    os.path.join(script_dir, '../data/LLMprofilingPreprocessed.csv')
)

# Drop leakage feature
df = df.drop(columns=['is_at_risk'])

print("karmous")

target = 'final_result_encoded'

X = df.drop(columns=[target])

y = df[target]

from sklearn.linear_model import LogisticRegression

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Optional balancing
smote = SMOTE(random_state=42)

X_train, y_train = smote.fit_resample(X_train, y_train)

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Accuracy:", accuracy)

from sklearn.metrics import precision_score, f1_score

y_pred = model.predict(X_test)

precision = precision_score(
    y_test,
    y_pred,
    average='weighted'
)

f1 = f1_score(
    y_test,
    y_pred,
    average='weighted'
)

print("Precision:", precision)
print("F1 Score:", f1)