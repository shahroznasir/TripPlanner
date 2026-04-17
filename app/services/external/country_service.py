from app.core.http_client import get_client

async def get_country_info(country: str) -> dict:
    client = await get_client()

    url = f"https://restcountries.com/v3.1/name/{country}"
    res = await client.get(url)

    res.raise_for_status()
    data = res.json()[0]

    return {
        "currency": list(data["currencies"].keys())[0],
        "region": data["region"]
    }