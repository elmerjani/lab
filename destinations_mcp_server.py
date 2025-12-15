"""
MCP Server for Travel Destinations
Provides tools for searching destinations, getting info, and recommendations
"""
from mcp.server.fastmcp import FastMCP
import json

# Initialize MCP server
mcp = FastMCP("travel-destinations")

# Sample destinations database (in production, this would be a real database or API)
DESTINATIONS_DB = {
    "paris": {
        "name": "Paris",
        "country": "France",
        "description": "The City of Light, famous for the Eiffel Tower, Louvre Museum, and romantic atmosphere",
        "best_time": "April-June, September-October",
        "average_temp": "15°C (59°F)",
        "currency": "EUR",
        "language": "French",
        "highlights": ["Eiffel Tower", "Louvre Museum", "Notre-Dame", "Champs-Élysées", "Versailles"]
    },
    "tokyo": {
        "name": "Tokyo",
        "country": "Japan",
        "description": "Modern metropolis blending ancient temples with cutting-edge technology",
        "best_time": "March-May, September-November",
        "average_temp": "16°C (61°F)",
        "currency": "JPY",
        "language": "Japanese",
        "highlights": ["Senso-ji Temple", "Shibuya Crossing", "Mount Fuji", "Tokyo Skytree", "Imperial Palace"]
    },
    "bali": {
        "name": "Bali",
        "country": "Indonesia",
        "description": "Tropical paradise known for beaches, temples, and lush landscapes",
        "best_time": "April-October",
        "average_temp": "27°C (81°F)",
        "currency": "IDR",
        "language": "Indonesian",
        "highlights": ["Uluwatu Temple", "Rice Terraces", "Ubud Monkey Forest", "Beaches", "Mount Batur"]
    },
    "new york": {
        "name": "New York City",
        "country": "USA",
        "description": "The city that never sleeps, iconic for its skyline, culture, and diversity",
        "best_time": "April-June, September-November",
        "average_temp": "13°C (55°F)",
        "currency": "USD",
        "language": "English",
        "highlights": ["Statue of Liberty", "Central Park", "Times Square", "Empire State Building", "Brooklyn Bridge"]
    },
    "dubai": {
        "name": "Dubai",
        "country": "UAE",
        "description": "Ultra-modern city with luxury shopping, stunning architecture, and desert adventures",
        "best_time": "November-March",
        "average_temp": "27°C (81°F)",
        "currency": "AED",
        "language": "Arabic",
        "highlights": ["Burj Khalifa", "Dubai Mall", "Palm Jumeirah", "Desert Safari", "Gold Souk"]
    },
    "rome": {
        "name": "Rome",
        "country": "Italy",
        "description": "Ancient city with 3,000 years of history, art, and architecture",
        "best_time": "April-June, September-October",
        "average_temp": "16°C (61°F)",
        "currency": "EUR",
        "language": "Italian",
        "highlights": ["Colosseum", "Vatican City", "Trevi Fountain", "Roman Forum", "Pantheon"]
    },
    "london": {
        "name": "London",
        "country": "UK",
        "description": "Historic capital with royal palaces, museums, and vibrant culture",
        "best_time": "May-September",
        "average_temp": "11°C (52°F)",
        "currency": "GBP",
        "language": "English",
        "highlights": ["Big Ben", "Buckingham Palace", "British Museum", "Tower of London", "London Eye"]
    },
    "barcelona": {
        "name": "Barcelona",
        "country": "Spain",
        "description": "Mediterranean city famous for Gaudí architecture and vibrant culture",
        "best_time": "May-June, September-October",
        "average_temp": "16°C (61°F)",
        "currency": "EUR",
        "language": "Spanish/Catalan",
        "highlights": ["Sagrada Familia", "Park Güell", "La Rambla", "Gothic Quarter", "Casa Batlló"]
    }
}

@mcp.tool()
def search_destinations(query: str, max_results: int = 5) -> str:
    """
    Search for travel destinations based on a query.
    
    Args:
        query: Search term (e.g., 'beach', 'europe', 'temple')
        max_results: Maximum number of results to return
        
    Returns:
        JSON string with matching destinations
    """
    query = query.lower()
    results = []
    
    for key, dest in DESTINATIONS_DB.items():
        # Search in name, country, description, and highlights
        search_text = f"{dest['name']} {dest['country']} {dest['description']} {' '.join(dest['highlights'])}".lower()
        
        if query in search_text or query in key:
            results.append({
                "name": dest["name"],
                "country": dest["country"],
                "description": dest["description"][:150] + "...",
                "best_time": dest["best_time"]
            })
        
        if len(results) >= max_results:
            break
    
    if not results:
        return json.dumps({"message": "No destinations found", "results": []})
    
    return json.dumps({"results": results}, indent=2)


@mcp.tool()
def get_destination_info(destination: str) -> str:
    """
    Get detailed information about a specific destination.
    
    Args:
        destination: Name of the destination (e.g., 'Paris', 'Tokyo')
        
    Returns:
        JSON string with detailed destination information
    """
    dest_key = destination.lower().strip()
    
    if dest_key in DESTINATIONS_DB:
        return json.dumps(DESTINATIONS_DB[dest_key], indent=2)
    
    # Try partial match
    for key, dest in DESTINATIONS_DB.items():
        if dest_key in key or dest_key in dest["name"].lower():
            return json.dumps(dest, indent=2)
    
    return json.dumps({"error": f"Destination '{destination}' not found"})


@mcp.tool()
def recommend_destinations(preferences: str, num_recommendations: int = 3) -> str:
    """
    Recommend destinations based on traveler preferences.
    
    Args:
        preferences: User preferences (e.g., 'beach and relaxation', 'history and culture', 'modern cities')
        num_recommendations: Number of recommendations to return
        
    Returns:
        JSON string with recommended destinations
    """
    prefs = preferences.lower()
    recommendations = []
    
    # Simple keyword-based recommendation system
    for key, dest in DESTINATIONS_DB.items():
        score = 0
        search_text = f"{dest['description']} {' '.join(dest['highlights'])}".lower()
        
        # Beach destinations
        if any(word in prefs for word in ['beach', 'tropical', 'island', 'ocean']):
            if any(word in search_text for word in ['beach', 'tropical', 'island']):
                score += 3
        
        # Historical/Cultural
        if any(word in prefs for word in ['history', 'culture', 'ancient', 'temple', 'museum']):
            if any(word in search_text for word in ['temple', 'museum', 'ancient', 'historic']):
                score += 3
        
        # Modern/City
        if any(word in prefs for word in ['modern', 'city', 'urban', 'shopping', 'technology']):
            if any(word in search_text for word in ['modern', 'city', 'shopping', 'skytree', 'skyline']):
                score += 3
        
        # Romantic
        if any(word in prefs for word in ['romantic', 'honeymoon', 'couple']):
            if 'paris' in key or 'romantic' in search_text:
                score += 3
        
        if score > 0:
            recommendations.append({
                "name": dest["name"],
                "country": dest["country"],
                "description": dest["description"],
                "best_time": dest["best_time"],
                "highlights": dest["highlights"][:3],
                "match_score": score
            })
    
    # Sort by score and limit results
    recommendations.sort(key=lambda x: x["match_score"], reverse=True)
    recommendations = recommendations[:num_recommendations]
    
    if not recommendations:
        # Return random destinations if no match
        import random
        random_keys = random.sample(list(DESTINATIONS_DB.keys()), min(num_recommendations, len(DESTINATIONS_DB)))
        recommendations = [
            {
                "name": DESTINATIONS_DB[k]["name"],
                "country": DESTINATIONS_DB[k]["country"],
                "description": DESTINATIONS_DB[k]["description"],
                "best_time": DESTINATIONS_DB[k]["best_time"],
                "highlights": DESTINATIONS_DB[k]["highlights"][:3]
            }
            for k in random_keys
        ]
    
    return json.dumps({"recommendations": recommendations}, indent=2)


@mcp.tool()
def compare_destinations(destination1: str, destination2: str) -> str:
    """
    Compare two destinations side by side.
    
    Args:
        destination1: First destination name
        destination2: Second destination name
        
    Returns:
        JSON string with comparison data
    """
    dest1_key = destination1.lower().strip()
    dest2_key = destination2.lower().strip()
    
    dest1_data = None
    dest2_data = None
    
    # Find destinations
    for key, dest in DESTINATIONS_DB.items():
        if dest1_key in key or dest1_key in dest["name"].lower():
            dest1_data = dest
        if dest2_key in key or dest2_key in dest["name"].lower():
            dest2_data = dest
    
    if not dest1_data or not dest2_data:
        return json.dumps({
            "error": f"Could not find one or both destinations: '{destination1}', '{destination2}'"
        })
    
    comparison = {
        "destination1": {
            "name": dest1_data["name"],
            "country": dest1_data["country"],
            "best_time": dest1_data["best_time"],
            "currency": dest1_data["currency"],
            "average_temp": dest1_data["average_temp"]
        },
        "destination2": {
            "name": dest2_data["name"],
            "country": dest2_data["country"],
            "best_time": dest2_data["best_time"],
            "currency": dest2_data["currency"],
            "average_temp": dest2_data["average_temp"]
        }
    }
    
    return json.dumps(comparison, indent=2)


if __name__ == "__main__":
    # Run the MCP server
    mcp.run(transport='stdio')
