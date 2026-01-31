import pandas as pd



df = pd.read_json("C:\\Users\\HP\\Downloads\\demographics.json")

df.to_csv("words.csv", index=False)