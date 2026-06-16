import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt
result = pd.read_csv("vaccinations.csv")
plt.figure(figsize = (12,8))
plt.show()
subset = result.iloc[:5200,:]
#print(subset)
sb.heatmap(subset.isnull(), cbar = True, cmap = "viridis")
plt.show()