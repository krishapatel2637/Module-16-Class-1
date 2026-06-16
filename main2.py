import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt
result = pd.read_csv("vaccinations.csv")
print(result.head(10))
r = result.dropna(how = "all")
print(r)
#print(result.head(10))
#a = result.fillna(method = "bfill")
a = result.bfill()
print(a)
n = result.select_dtypes(include=["number"]).columns
result[n] = result[n].interpolate()
print(result[n])