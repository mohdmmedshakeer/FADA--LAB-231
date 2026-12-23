import pandas as pd
import numpy as np
 
df = pd.DataFrame({
    "Name":["Shiva","Mani","Ravi","Shiva"],
    "Marks":[85,70,np.nan,85],
    "Age":[20,21,22,20]
})
 
print(df.head())
df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
 
print(df.sort_values("Marks"))
print(df.groupby("Age")["Marks"].mean())
 
a = np.array([10,20,30])
print(a*2)
 
for x in a:
    print(x*2)
