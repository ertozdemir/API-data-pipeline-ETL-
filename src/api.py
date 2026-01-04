import requests

def time_series_daily():
    api_key = "Z37THG7TLCLSM0YA"
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=IBM&apikey={api_key}"
    param = {
        "outputsize": "compact",
    }
    response = requests.get(url, params=param)
    data = response.json()
    data = data["Time Series (Daily)"]
    return data