import pandas as pd
df = pd.DataFrame({
    'Yas': [2, 5, 10, 1, 8],
    'Kilometre': [20000, 75000, 150000, 12000, 110000],
})
print(df)

df_minmax = (df - df.min()) / (df.max() - df.min())
print("\nMin-Max:\n")
print(df_minmax)

df_zscore = (df - df.mean()) / df.std()
print("\nZ-Score:\n")
print(df_zscore)