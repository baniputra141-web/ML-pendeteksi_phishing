import pandas as pd

# Muat dataset
df = pd.read_csv('./data/phishing_site_urls.csv')
print("Sebelum cleaning:", len(df))

# Bersihkan data
df_clean = df.dropna().drop_duplicates()
print("Setelah cleaning:", len(df_clean))