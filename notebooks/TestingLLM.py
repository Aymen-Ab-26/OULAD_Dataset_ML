import sys
import os
sys.path.append(os.path.abspath('../code'))


import pandas as pd
import numpy as np


import matplotlib.pyplot as plt
import seaborn as sns


from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer


from imblearn.over_sampling import SMOTE


print("Preprocessing stack loaded successfully!")


df = pd.read_csv('../data/LLMpreprocessed.csv')




target = 'final_result'

X = df.drop(columns=[target])
y = df[target]

print("Standardization complete.")
X.head()