"""
MCP Server for Currency Conversion
Provides real-time currency conversion for travel budget planning
"""
from mcp.server.fastmcp import FastMCP
import json
from datetime import datetime

# Initialize MCP server
mcp = FastMCP("currency-converter")

# Exchange rates (relative to USD) - In production, use a real API
EXCHANGE_RATES = {
    "USD": 1.00,      # US Dollar
    "EUR": 0.92,      # Euro
    "GBP": 0.79,      # British Pound
    "JPY": 149.50,    # Japanese Yen
    "CNY": 7.24,      # Chinese Yuan
    "AUD": 1.52,      # Australian Dollar
    "CAD": 1.36,      # Canadian Dollar
    "CHF": 0.88,      # Swiss Franc
    "INR": 83.12,     # Indian Rupee
    "MXN": 17.08,     # Mexican Peso
    "BRL": 4.97,      # Brazilian Real
    "ZAR": 18.25,     # South African Rand
    "RUB": 92.50,     # Russian Ruble
    "KRW": 1305.00,   # South Korean Won
    "SGD": 1.34,      # Singapore Dollar
    "HKD": 7.82,      # Hong Kong Dollar
    "NOK": 10.72,     # Norwegian Krone
    "SEK": 10.36,     # Swedish Krona
    "DKK": 6.88,      # Danish Krone
    "PLN": 3.98,      # Polish Zloty
    "THB": 35.20,     # Thai Baht
    "IDR": 15678.00,  # Indonesian Rupiah
    "MYR": 4.48,      # Malaysian Ringgit
    "PHP": 56.50,     # Philippine Peso
    "TRY": 32.15,     # Turkish Lira
    "AED": 3.67,      # UAE Dirham
    "SAR": 3.75,      # Saudi Riyal
    "ILS": 3.65,      # Israeli Shekel
    "NZD": 1.63,      # New Zealand Dollar
}

# Currency symbols
CURRENCY_SYMBOLS = {
    "USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥", "CNY": "¥",
    "AUD": "A$", "CAD": "C$", "CHF": "CHF", "INR": "₹", "MXN": "$",
    "BRL": "R$", "ZAR": "R", "RUB": "₽", "KRW": "₩", "SGD": "S$",
    "HKD": "HK$", "NOK": "kr", "SEK": "kr", "DKK": "kr", "PLN": "zł",
    "THB": "฿", "IDR": "Rp", "MYR": "RM", "PHP": "₱", "TRY": "₺",
    "AED": "د.إ", "SAR": "﷼", "ILS": "₪", "NZD": "NZ$"
}


@mcp.tool()
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """
    Convert an amount from one currency to another.
    
    Args:
        amount: Amount to convert
        from_currency: Source currency code (e.g., 'USD', 'EUR')
        to_currency: Target currency code (e.g., 'JPY', 'GBP')
        
    Returns:
        JSON string with conversion result
    """
    from_curr = from_currency.upper().strip()
    to_curr = to_currency.upper().strip()
    
    if from_curr not in EXCHANGE_RATES:
        return json.dumps({"error": f"Currency '{from_currency}' not supported"})
    
    if to_curr not in EXCHANGE_RATES:
        return json.dumps({"error": f"Currency '{to_currency}' not supported"})
    
    # Convert to USD first, then to target currency
    amount_in_usd = amount / EXCHANGE_RATES[from_curr]
    converted_amount = amount_in_usd * EXCHANGE_RATES[to_curr]
    
    from_symbol = CURRENCY_SYMBOLS.get(from_curr, from_curr)
    to_symbol = CURRENCY_SYMBOLS.get(to_curr, to_curr)
    
    return json.dumps({
        "original": {
            "amount": round(amount, 2),
            "currency": from_curr,
            "formatted": f"{from_symbol}{amount:,.2f}"
        },
        "converted": {
            "amount": round(converted_amount, 2),
            "currency": to_curr,
            "formatted": f"{to_symbol}{converted_amount:,.2f}"
        },
        "exchange_rate": round(EXCHANGE_RATES[to_curr] / EXCHANGE_RATES[from_curr], 6),
        "timestamp": datetime.now().isoformat()
    }, indent=2)


@mcp.tool()
def get_exchange_rate(from_currency: str, to_currency: str) -> str:
    """
    Get the exchange rate between two currencies.
    
    Args:
        from_currency: Source currency code (e.g., 'USD', 'EUR')
        to_currency: Target currency code (e.g., 'JPY', 'GBP')
        
    Returns:
        JSON string with exchange rate information
    """
    from_curr = from_currency.upper().strip()
    to_curr = to_currency.upper().strip()
    
    if from_curr not in EXCHANGE_RATES:
        return json.dumps({"error": f"Currency '{from_currency}' not supported"})
    
    if to_curr not in EXCHANGE_RATES:
        return json.dumps({"error": f"Currency '{to_currency}' not supported"})
    
    rate = EXCHANGE_RATES[to_curr] / EXCHANGE_RATES[from_curr]
    
    return json.dumps({
        "from": from_curr,
        "to": to_curr,
        "rate": round(rate, 6),
        "description": f"1 {from_curr} = {rate:.4f} {to_curr}",
        "inverse_rate": round(1 / rate, 6),
        "inverse_description": f"1 {to_curr} = {1/rate:.4f} {from_curr}",
        "timestamp": datetime.now().isoformat()
    }, indent=2)


@mcp.tool()
def list_supported_currencies() -> str:
    """
    Get a list of all supported currencies.
    
    Returns:
        JSON string with list of supported currencies
    """
    currencies = [
        {"code": code, "symbol": CURRENCY_SYMBOLS.get(code, code)}
        for code in sorted(EXCHANGE_RATES.keys())
    ]
    
    return json.dumps({
        "total_currencies": len(currencies),
        "currencies": currencies
    }, indent=2)


@mcp.tool()
def convert_multiple_currencies(amount: float, from_currency: str, to_currencies: str) -> str:
    """
    Convert an amount to multiple currencies at once.
    
    Args:
        amount: Amount to convert
        from_currency: Source currency code (e.g., 'USD')
        to_currencies: Comma-separated list of target currencies (e.g., 'EUR,GBP,JPY')
        
    Returns:
        JSON string with multiple conversion results
    """
    from_curr = from_currency.upper().strip()
    
    if from_curr not in EXCHANGE_RATES:
        return json.dumps({"error": f"Currency '{from_currency}' not supported"})
    
    # Parse target currencies
    target_currencies = [c.strip().upper() for c in to_currencies.split(',')]
    
    amount_in_usd = amount / EXCHANGE_RATES[from_curr]
    
    conversions = []
    for to_curr in target_currencies:
        if to_curr in EXCHANGE_RATES:
            converted_amount = amount_in_usd * EXCHANGE_RATES[to_curr]
            symbol = CURRENCY_SYMBOLS.get(to_curr, to_curr)
            
            conversions.append({
                "currency": to_curr,
                "amount": round(converted_amount, 2),
                "formatted": f"{symbol}{converted_amount:,.2f}",
                "rate": round(EXCHANGE_RATES[to_curr] / EXCHANGE_RATES[from_curr], 6)
            })
    
    from_symbol = CURRENCY_SYMBOLS.get(from_curr, from_curr)
    
    return json.dumps({
        "original": {
            "amount": round(amount, 2),
            "currency": from_curr,
            "formatted": f"{from_symbol}{amount:,.2f}"
        },
        "conversions": conversions,
        "timestamp": datetime.now().isoformat()
    }, indent=2)


@mcp.tool()
def get_destination_currency(destination: str) -> str:
    """
    Get the local currency for a travel destination.
    
    Args:
        destination: Name of the destination (e.g., 'Paris', 'Tokyo')
        
    Returns:
        JSON string with currency information for the destination
    """
    # Destination to currency mapping
    destination_currencies = {
        "paris": {"currency": "EUR", "country": "France"},
        "france": {"currency": "EUR", "country": "France"},
        "tokyo": {"currency": "JPY", "country": "Japan"},
        "japan": {"currency": "JPY", "country": "Japan"},
        "bali": {"currency": "IDR", "country": "Indonesia"},
        "indonesia": {"currency": "IDR", "country": "Indonesia"},
        "new york": {"currency": "USD", "country": "USA"},
        "usa": {"currency": "USD", "country": "USA"},
        "dubai": {"currency": "AED", "country": "UAE"},
        "uae": {"currency": "AED", "country": "UAE"},
        "rome": {"currency": "EUR", "country": "Italy"},
        "italy": {"currency": "EUR", "country": "Italy"},
        "london": {"currency": "GBP", "country": "UK"},
        "uk": {"currency": "GBP", "country": "UK"},
        "barcelona": {"currency": "EUR", "country": "Spain"},
        "spain": {"currency": "EUR", "country": "Spain"},
        "thailand": {"currency": "THB", "country": "Thailand"},
        "bangkok": {"currency": "THB", "country": "Thailand"},
        "india": {"currency": "INR", "country": "India"},
        "delhi": {"currency": "INR", "country": "India"},
        "china": {"currency": "CNY", "country": "China"},
        "beijing": {"currency": "CNY", "country": "China"},
        "australia": {"currency": "AUD", "country": "Australia"},
        "sydney": {"currency": "AUD", "country": "Australia"},
        "canada": {"currency": "CAD", "country": "Canada"},
        "toronto": {"currency": "CAD", "country": "Canada"},
    }
    
    dest_key = destination.lower().strip()
    
    # Find matching destination
    for key, info in destination_currencies.items():
        if dest_key in key or key in dest_key:
            currency_code = info["currency"]
            symbol = CURRENCY_SYMBOLS.get(currency_code, currency_code)
            
            return json.dumps({
                "destination": destination,
                "country": info["country"],
                "currency": currency_code,
                "symbol": symbol,
                "rate_vs_usd": EXCHANGE_RATES[currency_code]
            }, indent=2)
    
    return json.dumps({
        "error": f"Currency information not available for '{destination}'"
    })


if __name__ == "__main__":
    # Run the MCP server
    mcp.run(transport='stdio')
