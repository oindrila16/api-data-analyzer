import requests

def get_crypto(coin_ids):
    if not coin_ids:
        return []

    url = "https://api.coingecko.com/api/v3/coins/markets"

    params = {
        "vs_currency": "usd",
        "ids": ",".join(coin_ids)
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 429:
            return {"error": "CoinGecko API rate limit reached. Please try again later."}
        elif response.status_code != 200:
            return {"error": f"CoinGecko API returned status code {response.status_code}."}

        data = response.json()
        if isinstance(data, dict) and "error" in data:
            return {"error": data["error"]}
        return data
    except Exception as e:
        return {"error": f"Failed to connect to CoinGecko service: {str(e)}"}