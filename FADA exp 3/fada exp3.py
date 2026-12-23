import pandas as pd
 
df = pd.DataFrame({
    "Marks":[85,70,60,90,75],
    "Hours":[5,3,2,6,4]
})
 
print("Mean:",df["Marks"].mean())
print("Median:",df["Marks"].median())
print("Mode:",df["Marks"].mode()[0])
print("Variance:",df["Marks"].var())
print("Std:",df["Marks"].std())
 
print("Probability:",(df["Marks"]>=70).mean())
 
print("Conditional Probability:",
      (df[df["Hours"]>=4]["Marks"]>=70).mean())
 
print("Correlation:")
print(df.corr())
