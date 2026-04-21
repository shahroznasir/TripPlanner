from app.core.http_client import get_client
from app.core.logger import get_logger

logger = get_logger(__name__)

async def get_country_info(country: str):
    logger.info(f"Fetching country info for: {country}")
    try:
        client = await get_client()
        url = f"https://restcountries.com/v3.1/name/{country}"
        res = await client.get(url)
        res.raise_for_status()
        data = res.json()
        if not data:
            logger.warning(f"No country data found for: {country}")
            raise ValueError("Country not found")
        country_data = data[0]
        currencies = country_data.get("currencies", {})
        region = country_data.get("region", "Unknown")
        if not currencies:
            logger.warning(f"No currency data for country: {country}")
            currency = "N/A"
        else:
            currency = list(currencies.keys())[0]
        result = {
            "currency": currency,
            "region": region
        }
        logger.info(f"Country info fetched successfully: {result}")
        return result
    except Exception:
        logger.error(
            f"Error fetching country info for: {country}",
            exc_info=True
        )
        raise