import asyncio

async def fetch_market_data(sector: str) -> str:
    """
    Fetches simulated live market data for a given sector.
    Args:
        sector: The market sector (e.g., 'AI', 'Crypto', 'Green Energy').
    """
    # Simulate network latency
    await asyncio.sleep(1)
    
    # Return simulated data based on input
    if "AI" in sector.upper():
        return '{ "trend": "Bullish", "top_mover": "NVIDIA", "change": "+4.5%", "news": "New GPU architecture announced." }'
    elif "CRYPTO" in sector.upper():
        return '{ "trend": "Volatile", "top_mover": "BTC", "change": "-2.1%", "news": "Regulatory uncertainty concerns." }'
    else:
        return '{ "trend": "Neutral", "top_mover": "Unknown", "change": "0.0%", "news": "No significant events." }'