import pandas as pd

def campeoes_brasileiros():
    df = pd.read_csv("campoes_brasileiro.csv")
    print(df.info)

