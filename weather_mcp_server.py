"""
MCP Server for Weather Information
Provides weather data and forecasts for travel destinations
"""
from mcp.server.fastmcp import FastMCP
import json
from datetime import datetime, timedelta
import random

# Initialize MCP server
mcp = FastMCP("travel-weather")

# Simulated weather data (in production, use a real weather API)
WEATHER_PATTERNS = {
    "paris": {"temp_range": (5, 25), "rainfall_prob": 0.4, "climate": "temperate"},
    "tokyo": {"temp_range": (3, 30), "rainfall_prob": 0.35, "climate": "humid subtropical"},
    "bali": {"temp_range": (24, 32), "rainfall_prob": 0.5, "climate": "tropical"},
    "new york": {"temp_range": (-5, 30), "rainfall_prob": 0.4, "climate": "humid continental"},
    "dubai": {"temp_range": (15, 45), "rainfall_prob": 0.1, "climate": "desert"},
    "rome": {"temp_range": (5, 32), "rainfall_prob": 0.3, "climate": "mediterranean"},
    "london": {"temp_range": (2, 23), "rainfall_prob": 0.5, "climate": "temperate oceanic"},
    "barcelona": {"temp_range": (8, 30), "rainfall_prob": 0.25, "climate": "mediterranean"}
}

def get_season_adjustment(month: int, hemisphere: str = "north") -> float:
    """Get temperature adjustment based on season"""
    # Simplified seasonal adjustment
    if hemisphere == "north":
        if month in [12, 1, 2]:  # Winter
            return -0.3
        elif month in [3, 4, 5]:  # Spring
            return 0.0
        elif month in [6, 7, 8]:  # Summer
            return 0.3
        else:  # Fall
            return 0.0
    else:  # Southern hemisphere
        if month in [12, 1, 2]:  # Summer
            return 0.3
        elif month in [3, 4, 5]:  # Fall
            return 0.0
        elif month in [6, 7, 8]:  # Winter
            return -0.3
        else:  # Spring
            return 0.0


@mcp.tool()
def get_current_weather(destination: str) -> str:
    """
    Get current weather conditions for a destination.
    
    Args:
        destination: Name of the destination
        
    Returns:
        JSON string with current weather information
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    weather_data = None
    for key in WEATHER_PATTERNS:
        if dest_key in key or key in dest_key:
            weather_data = WEATHER_PATTERNS[key]
            dest_key = key
            break
    
    if not weather_data:
        return json.dumps({"error": f"Weather data not available for '{destination}'"})
    
    # Generate simulated current weather
    current_month = datetime.now().month
    season_adj = get_season_adjustment(current_month)
    
    temp_min, temp_max = weather_data["temp_range"]
    temp_range = temp_max - temp_min
    current_temp = temp_min + (temp_range * (0.4 + season_adj))
    current_temp += random.uniform(-3, 3)  # Add some randomness
    
    # Weather conditions
    is_rainy = random.random() < weather_data["rainfall_prob"]
    
    conditions = []
    if is_rainy:
        conditions = ["Rainy", "Cloudy", "Light Rain", "Showers"]
    else:
        if current_temp > 25:
            conditions = ["Sunny", "Clear", "Partly Cloudy"]
        elif current_temp > 15:
            conditions = ["Partly Cloudy", "Mostly Sunny", "Clear"]
        else:
            conditions = ["Cloudy", "Overcast", "Partly Cloudy"]
    
    condition = random.choice(conditions)
    
    weather = {
        "destination": destination,
        "timestamp": datetime.now().isoformat(),
        "temperature": {
            "celsius": round(current_temp, 1),
            "fahrenheit": round(current_temp * 9/5 + 32, 1)
        },
        "condition": condition,
        "humidity": random.randint(40, 85),
        "wind_speed_kmh": random.randint(5, 30),
        "rainfall_probability": int(weather_data["rainfall_prob"] * 100),
        "climate_type": weather_data["climate"]
    }
    
    return json.dumps(weather, indent=2)


@mcp.tool()
def get_weather_forecast(destination: str, days: int = 7) -> str:
    """
    Get weather forecast for upcoming days.
    
    Args:
        destination: Name of the destination
        days: Number of days to forecast (1-14)
        
    Returns:
        JSON string with weather forecast
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    weather_data = None
    for key in WEATHER_PATTERNS:
        if dest_key in key or key in dest_key:
            weather_data = WEATHER_PATTERNS[key]
            dest_key = key
            break
    
    if not weather_data:
        return json.dumps({"error": f"Weather data not available for '{destination}'"})
    
    days = min(max(days, 1), 14)  # Limit to 1-14 days
    
    forecast = []
    for i in range(days):
        date = datetime.now() + timedelta(days=i)
        season_adj = get_season_adjustment(date.month)
        
        temp_min, temp_max = weather_data["temp_range"]
        temp_range = temp_max - temp_min
        
        # Generate daily temperature variation
        high_temp = temp_min + (temp_range * (0.6 + season_adj)) + random.uniform(-2, 2)
        low_temp = temp_min + (temp_range * (0.3 + season_adj)) + random.uniform(-2, 2)
        
        is_rainy = random.random() < weather_data["rainfall_prob"]
        
        if is_rainy:
            condition = random.choice(["Rainy", "Showers", "Thunderstorms", "Light Rain"])
        else:
            condition = random.choice(["Sunny", "Partly Cloudy", "Clear", "Mostly Sunny"])
        
        forecast.append({
            "date": date.strftime("%Y-%m-%d"),
            "day_of_week": date.strftime("%A"),
            "temperature_high": {
                "celsius": round(high_temp, 1),
                "fahrenheit": round(high_temp * 9/5 + 32, 1)
            },
            "temperature_low": {
                "celsius": round(low_temp, 1),
                "fahrenheit": round(low_temp * 9/5 + 32, 1)
            },
            "condition": condition,
            "rainfall_chance": int(weather_data["rainfall_prob"] * 100)
        })
    
    return json.dumps({
        "destination": destination,
        "forecast": forecast
    }, indent=2)


@mcp.tool()
def get_best_travel_months(destination: str) -> str:
    """
    Get the best months to visit a destination based on weather.
    
    Args:
        destination: Name of the destination
        
    Returns:
        JSON string with best travel months and weather insights
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    weather_data = None
    for key in WEATHER_PATTERNS:
        if dest_key in key or key in dest_key:
            weather_data = WEATHER_PATTERNS[key]
            dest_key = key
            break
    
    if not weather_data:
        return json.dumps({"error": f"Weather data not available for '{destination}'"})
    
    # Predefined best months based on climate type and location
    best_months_map = {
        "paris": {
            "best": ["April", "May", "June", "September", "October"],
            "avoid": ["January", "February", "December"],
            "reason": "Spring and fall offer pleasant weather, fewer crowds. Summer is warm but busy. Winter is cold and rainy."
        },
        "tokyo": {
            "best": ["March", "April", "May", "October", "November"],
            "avoid": ["July", "August"],
            "reason": "Spring (cherry blossoms) and fall (autumn leaves) are ideal. Summer is hot and humid. Winter is cold but manageable."
        },
        "bali": {
            "best": ["April", "May", "June", "July", "August", "September"],
            "avoid": ["January", "February"],
            "reason": "Dry season (Apr-Oct) is best. Wet season (Nov-Mar) has more rain but is still pleasant."
        },
        "new york": {
            "best": ["April", "May", "June", "September", "October"],
            "avoid": ["January", "February"],
            "reason": "Spring and fall offer comfortable temperatures. Summer can be hot and humid. Winter is very cold."
        },
        "dubai": {
            "best": ["November", "December", "January", "February", "March"],
            "avoid": ["June", "July", "August"],
            "reason": "Winter months are pleasant and perfect for outdoor activities. Summer is extremely hot."
        },
        "rome": {
            "best": ["April", "May", "June", "September", "October"],
            "avoid": ["August"],
            "reason": "Spring and fall are ideal. Summer is hot and crowded. Winter is mild but some attractions may have reduced hours."
        },
        "london": {
            "best": ["May", "June", "July", "August", "September"],
            "avoid": ["December", "January"],
            "reason": "Late spring and summer offer the best weather and longest days. Winter is cold, dark, and rainy."
        },
        "barcelona": {
            "best": ["May", "June", "September", "October"],
            "avoid": ["August"],
            "reason": "Spring and early fall are perfect. Summer is hot and very crowded. Winter is mild but some beach activities limited."
        }
    }
    
    best_months_info = best_months_map.get(dest_key, {
        "best": ["April", "May", "September", "October"],
        "avoid": ["December", "January"],
        "reason": "Spring and fall typically offer good weather for travel."
    })
    
    return json.dumps({
        "destination": destination,
        "climate_type": weather_data["climate"],
        "best_months": best_months_info["best"],
        "months_to_avoid": best_months_info["avoid"],
        "recommendation": best_months_info["reason"]
    }, indent=2)


@mcp.tool()
def compare_weather(destination1: str, destination2: str, travel_month: str = None) -> str:
    """
    Compare weather conditions between two destinations.
    
    Args:
        destination1: First destination name
        destination2: Second destination name
        travel_month: Optional month name (e.g., 'June') to compare specific month
        
    Returns:
        JSON string with weather comparison
    """
    dest1_key = destination1.lower().strip()
    dest2_key = destination2.lower().strip()
    
    weather1 = None
    weather2 = None
    
    for key in WEATHER_PATTERNS:
        if dest1_key in key or key in dest1_key:
            weather1 = WEATHER_PATTERNS[key]
            dest1_key = key
        if dest2_key in key or key in dest2_key:
            weather2 = WEATHER_PATTERNS[key]
            dest2_key = key
    
    if not weather1 or not weather2:
        return json.dumps({"error": "Could not find weather data for one or both destinations"})
    
    # Get month number if provided
    month_num = datetime.now().month
    if travel_month:
        months = ["january", "february", "march", "april", "may", "june",
                 "july", "august", "september", "october", "november", "december"]
        travel_month_lower = travel_month.lower().strip()
        for i, month in enumerate(months, 1):
            if travel_month_lower in month:
                month_num = i
                break
    
    season_adj1 = get_season_adjustment(month_num)
    season_adj2 = get_season_adjustment(month_num, "south" if "bali" in dest2_key else "north")
    
    # Calculate expected temperatures
    temp_min1, temp_max1 = weather1["temp_range"]
    avg_temp1 = temp_min1 + ((temp_max1 - temp_min1) * (0.5 + season_adj1))
    
    temp_min2, temp_max2 = weather2["temp_range"]
    avg_temp2 = temp_min2 + ((temp_max2 - temp_min2) * (0.5 + season_adj2))
    
    comparison = {
        "month": travel_month or datetime.now().strftime("%B"),
        "destination1": {
            "name": destination1,
            "climate": weather1["climate"],
            "avg_temperature_c": round(avg_temp1, 1),
            "rainfall_probability": int(weather1["rainfall_prob"] * 100)
        },
        "destination2": {
            "name": destination2,
            "climate": weather2["climate"],
            "avg_temperature_c": round(avg_temp2, 1),
            "rainfall_probability": int(weather2["rainfall_prob"] * 100)
        }
    }
    
    return json.dumps(comparison, indent=2)


if __name__ == "__main__":
    # Run the MCP server
    mcp.run(transport='stdio')
