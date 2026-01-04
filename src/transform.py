import pandas as pd

def transform_data(data):
    df = pd.DataFrame(data)
    df = df.transpose() #Veride satır ve sütunları değiştiriyor.
    df.reset_index(inplace=True)
    df["date"] = df["index"]
    df.drop(columns=["index"],axis=1,inplace=True)
    df.rename(columns={"1. open": "open", "2. high" : "high", "3. low" : "low", "4. close" : "close",
                   "5. volume" : "volume"}, inplace=True)
    df["date"] = pd.to_datetime(df["date"])
    df[["open","high","low","close","volume"]] = df[["open","high","low","close","volume"]].astype(float)
    df = df.sort_values(by="date", ascending=True)
    df.reset_index(drop=True, inplace=True)
    return df