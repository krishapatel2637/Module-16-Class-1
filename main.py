import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt
result = pd.read_csv("vaccinations.csv")
#print(result.info())
#print(result.columns)
print(result.isnull().any())
subset = result.iloc[:5200,:]
print(subset)
subset1 = result.iloc[:3,2:5]
print(subset1)