import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

data = pd.read_csv('contas_enel.csv',sep=',')
df = pd.DataFrame(data)
print(df.head())