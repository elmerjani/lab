"""
MCP Server for Travel Activities and Attractions
Provides information about activities, attractions, and experiences at destinations
"""
from mcp.server.fastmcp import FastMCP
import json
import random

# Initialize MCP server
mcp = FastMCP("travel-activities")

# Sample activities database
ACTIVITIES_DB = {
    "paris": [
        {"name": "Eiffel Tower Visit", "category": "landmark", "duration": "2-3 hours", "price_range": "$$", "description": "Iconic iron tower with observation decks"},
        {"name": "Louvre Museum Tour", "category": "museum", "duration": "3-4 hours", "price_range": "$$$", "description": "World's largest art museum, home to Mona Lisa"},
        {"name": "Seine River Cruise", "category": "tour", "duration": "1-2 hours", "price_range": "$$", "description": "Romantic boat ride along the Seine"},
        {"name": "Versailles Palace", "category": "historical", "duration": "4-6 hours", "price_range": "$$$", "description": "Opulent royal palace with stunning gardens"},
        {"name": "Montmartre Walking Tour", "category": "culture", "duration": "2-3 hours", "price_range": "$", "description": "Bohemian neighborhood with artists and cafes"},
        {"name": "French Cooking Class", "category": "experience", "duration": "3-4 hours", "price_range": "$$$", "description": "Learn to cook authentic French cuisine"}
    ],
    "tokyo": [
        {"name": "Senso-ji Temple", "category": "religious", "duration": "1-2 hours", "price_range": "$", "description": "Ancient Buddhist temple in Asakusa"},
        {"name": "Shibuya Crossing Experience", "category": "landmark", "duration": "30 min", "price_range": "Free", "description": "World's busiest pedestrian crossing"},
        {"name": "Mount Fuji Day Trip", "category": "nature", "duration": "Full day", "price_range": "$$$", "description": "Visit Japan's iconic mountain"},
        {"name": "Tsukiji Fish Market", "category": "food", "duration": "2-3 hours", "price_range": "$$", "description": "Fresh seafood and sushi breakfast"},
        {"name": "Traditional Tea Ceremony", "category": "culture", "duration": "1-2 hours", "price_range": "$$", "description": "Experience authentic Japanese tea culture"},
        {"name": "Tokyo Skytree Observatory", "category": "landmark", "duration": "1-2 hours", "price_range": "$$", "description": "Tallest structure in Japan with panoramic views"}
    ],
    "bali": [
        {"name": "Uluwatu Temple Sunset", "category": "religious", "duration": "2-3 hours", "price_range": "$", "description": "Clifftop temple with Kecak dance performance"},
        {"name": "Rice Terrace Trek", "category": "nature", "duration": "3-4 hours", "price_range": "$$", "description": "Walk through stunning Tegallalang terraces"},
        {"name": "Surfing Lesson", "category": "adventure", "duration": "2-3 hours", "price_range": "$$", "description": "Learn to surf on Bali's famous beaches"},
        {"name": "Spa and Wellness Retreat", "category": "wellness", "duration": "2-4 hours", "price_range": "$$$", "description": "Traditional Balinese massage and treatments"},
        {"name": "Mount Batur Sunrise Trek", "category": "adventure", "duration": "6-8 hours", "price_range": "$$", "description": "Pre-dawn hike to watch sunrise from volcano"},
        {"name": "Balinese Cooking Class", "category": "experience", "duration": "3-4 hours", "price_range": "$$", "description": "Learn traditional Indonesian cuisine"}
    ],
    "new york": [
        {"name": "Statue of Liberty Tour", "category": "landmark", "duration": "3-4 hours", "price_range": "$$", "description": "Visit America's iconic symbol of freedom"},
        {"name": "Central Park Bike Tour", "category": "outdoors", "duration": "2-3 hours", "price_range": "$$", "description": "Explore the famous urban park"},
        {"name": "Broadway Show", "category": "entertainment", "duration": "2-3 hours", "price_range": "$$$", "description": "World-class theater performance"},
        {"name": "Metropolitan Museum Tour", "category": "museum", "duration": "3-4 hours", "price_range": "$$", "description": "One of world's greatest art collections"},
        {"name": "Brooklyn Bridge Walk", "category": "landmark", "duration": "1-2 hours", "price_range": "Free", "description": "Iconic bridge with Manhattan skyline views"},
        {"name": "9/11 Memorial", "category": "historical", "duration": "1-2 hours", "price_range": "$", "description": "Tribute to September 11 victims"}
    ],
    "dubai": [
        {"name": "Burj Khalifa Observatory", "category": "landmark", "duration": "1-2 hours", "price_range": "$$$", "description": "World's tallest building observation deck"},
        {"name": "Desert Safari", "category": "adventure", "duration": "6-7 hours", "price_range": "$$$", "description": "Dune bashing, camel riding, and BBQ dinner"},
        {"name": "Dubai Mall Shopping", "category": "shopping", "duration": "3-5 hours", "price_range": "$$$", "description": "Massive mall with aquarium and ice rink"},
        {"name": "Gold Souk Visit", "category": "shopping", "duration": "1-2 hours", "price_range": "$$", "description": "Traditional gold market"},
        {"name": "Palm Jumeirah Tour", "category": "tour", "duration": "2-3 hours", "price_range": "$$", "description": "Man-made island with luxury resorts"},
        {"name": "Dubai Fountain Show", "category": "entertainment", "duration": "30 min", "price_range": "Free", "description": "Spectacular water and light show"}
    ],
    "rome": [
        {"name": "Colosseum Tour", "category": "historical", "duration": "2-3 hours", "price_range": "$$", "description": "Ancient Roman amphitheater"},
        {"name": "Vatican Museums", "category": "museum", "duration": "3-4 hours", "price_range": "$$$", "description": "Sistine Chapel and Renaissance masterpieces"},
        {"name": "Trevi Fountain Visit", "category": "landmark", "duration": "30 min", "price_range": "Free", "description": "Baroque fountain, toss a coin for luck"},
        {"name": "Roman Forum Walk", "category": "historical", "duration": "2-3 hours", "price_range": "$", "description": "Ancient government center ruins"},
        {"name": "Pasta Making Class", "category": "experience", "duration": "3-4 hours", "price_range": "$$", "description": "Learn authentic Italian pasta"},
        {"name": "Vespa Tour", "category": "tour", "duration": "3-4 hours", "price_range": "$$$", "description": "Explore Rome on a classic Vespa"}
    ],
    "london": [
        {"name": "Tower of London", "category": "historical", "duration": "2-3 hours", "price_range": "$$", "description": "Historic castle and Crown Jewels"},
        {"name": "British Museum", "category": "museum", "duration": "3-4 hours", "price_range": "Free", "description": "World history and culture collection"},
        {"name": "Thames River Cruise", "category": "tour", "duration": "1-2 hours", "price_range": "$$", "description": "Sightseeing cruise past landmarks"},
        {"name": "Buckingham Palace Tour", "category": "landmark", "duration": "2-3 hours", "price_range": "$$$", "description": "Royal residence (summer only)"},
        {"name": "West End Theatre", "category": "entertainment", "duration": "2-3 hours", "price_range": "$$$", "description": "World-famous theater district"},
        {"name": "Harry Potter Studio Tour", "category": "tour", "duration": "4-5 hours", "price_range": "$$$", "description": "Behind-the-scenes movie sets"}
    ],
    "barcelona": [
        {"name": "Sagrada Familia", "category": "landmark", "duration": "2-3 hours", "price_range": "$$", "description": "Gaudí's unfinished basilica masterpiece"},
        {"name": "Park Güell", "category": "landmark", "duration": "2-3 hours", "price_range": "$$", "description": "Colorful park with mosaic art"},
        {"name": "Gothic Quarter Walk", "category": "culture", "duration": "2-3 hours", "price_range": "Free", "description": "Medieval streets and architecture"},
        {"name": "La Rambla Stroll", "category": "culture", "duration": "1-2 hours", "price_range": "Free", "description": "Famous pedestrian street"},
        {"name": "Beach Day", "category": "outdoors", "duration": "Half day", "price_range": "Free", "description": "Barceloneta beach relaxation"},
        {"name": "Tapas Food Tour", "category": "food", "duration": "3-4 hours", "price_range": "$$", "description": "Taste authentic Spanish tapas"}
    ]
}


@mcp.tool()
def get_activities(destination: str, category: str = None) -> str:
    """
    Get list of activities available at a destination.
    
    Args:
        destination: Name of the destination
        category: Optional filter by category (landmark, museum, adventure, food, etc.)
        
    Returns:
        JSON string with available activities
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    activities = None
    for key in ACTIVITIES_DB:
        if dest_key in key or key in dest_key:
            activities = ACTIVITIES_DB[key]
            dest_key = key
            break
    
    if not activities:
        return json.dumps({"error": f"No activities found for '{destination}'"})
    
    # Filter by category if provided
    if category:
        category = category.lower()
        activities = [a for a in activities if category in a["category"].lower()]
    
    return json.dumps({
        "destination": destination,
        "total_activities": len(activities),
        "activities": activities
    }, indent=2)


@mcp.tool()
def search_activities(destination: str, keywords: str) -> str:
    """
    Search for activities at a destination using keywords.
    
    Args:
        destination: Name of the destination
        keywords: Search keywords (e.g., 'museum', 'outdoor', 'food')
        
    Returns:
        JSON string with matching activities
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    activities = None
    for key in ACTIVITIES_DB:
        if dest_key in key or key in dest_key:
            activities = ACTIVITIES_DB[key]
            dest_key = key
            break
    
    if not activities:
        return json.dumps({"error": f"No activities found for '{destination}'"})
    
    # Search in name, description, and category
    keywords_lower = keywords.lower()
    matching = []
    
    for activity in activities:
        search_text = f"{activity['name']} {activity['description']} {activity['category']}".lower()
        if keywords_lower in search_text:
            matching.append(activity)
    
    return json.dumps({
        "destination": destination,
        "search_keywords": keywords,
        "matches_found": len(matching),
        "activities": matching
    }, indent=2)


@mcp.tool()
def recommend_itinerary(destination: str, days: int, interests: str) -> str:
    """
    Generate a recommended itinerary for a destination.
    
    Args:
        destination: Name of the destination
        days: Number of days (1-7)
        interests: Traveler interests (e.g., 'culture and history', 'adventure', 'relaxation')
        
    Returns:
        JSON string with day-by-day itinerary
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    activities = None
    for key in ACTIVITIES_DB:
        if dest_key in key or key in dest_key:
            activities = ACTIVITIES_DB[key]
            dest_key = key
            break
    
    if not activities:
        return json.dumps({"error": f"No activities found for '{destination}'"})
    
    days = min(max(days, 1), 7)  # Limit to 1-7 days
    interests_lower = interests.lower()
    
    # Score activities based on interests
    scored_activities = []
    for activity in activities:
        score = 0
        activity_text = f"{activity['name']} {activity['description']} {activity['category']}".lower()
        
        # Interest matching
        if any(word in interests_lower for word in ['culture', 'history', 'historical']):
            if any(word in activity_text for word in ['museum', 'historical', 'culture', 'temple']):
                score += 3
        
        if any(word in interests_lower for word in ['adventure', 'active', 'outdoor']):
            if any(word in activity_text for word in ['adventure', 'trek', 'bike', 'surf']):
                score += 3
        
        if any(word in interests_lower for word in ['food', 'culinary', 'dining']):
            if any(word in activity_text for word in ['food', 'cooking', 'cuisine', 'market']):
                score += 3
        
        if any(word in interests_lower for word in ['relax', 'leisure', 'wellness']):
            if any(word in activity_text for word in ['spa', 'beach', 'cruise', 'wellness']):
                score += 3
        
        if any(word in interests_lower for word in ['art', 'museum']):
            if any(word in activity_text for word in ['museum', 'art', 'gallery']):
                score += 3
        
        # Landmarks are generally popular
        if activity['category'] == 'landmark':
            score += 1
        
        scored_activities.append((activity, score))
    
    # Sort by score and create itinerary
    scored_activities.sort(key=lambda x: x[1], reverse=True)
    
    itinerary = []
    activities_per_day = max(2, min(4, len(activities) // days))
    
    used_activities = []
    for day in range(1, days + 1):
        day_activities = []
        
        for activity, score in scored_activities:
            if activity not in used_activities and len(day_activities) < activities_per_day:
                day_activities.append({
                    "name": activity["name"],
                    "category": activity["category"],
                    "duration": activity["duration"],
                    "description": activity["description"],
                    "price_range": activity["price_range"]
                })
                used_activities.append(activity)
        
        if day_activities:
            itinerary.append({
                "day": day,
                "activities": day_activities
            })
    
    return json.dumps({
        "destination": destination,
        "duration_days": days,
        "interests": interests,
        "itinerary": itinerary
    }, indent=2)


@mcp.tool()
def get_activity_categories(destination: str) -> str:
    """
    Get all available activity categories for a destination.
    
    Args:
        destination: Name of the destination
        
    Returns:
        JSON string with available categories
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    activities = None
    for key in ACTIVITIES_DB:
        if dest_key in key or key in dest_key:
            activities = ACTIVITIES_DB[key]
            dest_key = key
            break
    
    if not activities:
        return json.dumps({"error": f"No activities found for '{destination}'"})
    
    # Extract unique categories
    categories = {}
    for activity in activities:
        cat = activity["category"]
        if cat not in categories:
            categories[cat] = 0
        categories[cat] += 1
    
    return json.dumps({
        "destination": destination,
        "categories": [{"name": cat, "count": count} for cat, count in sorted(categories.items())]
    }, indent=2)


@mcp.tool()
def estimate_activity_cost(destination: str, days: int, activity_level: str = "moderate") -> str:
    """
    Estimate total cost for activities during a trip.
    
    Args:
        destination: Name of the destination
        days: Number of days
        activity_level: low, moderate, or high activity level
        
    Returns:
        JSON string with cost estimate
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    activities = None
    for key in ACTIVITIES_DB:
        if dest_key in key or key in dest_key:
            activities = ACTIVITIES_DB[key]
            dest_key = key
            break
    
    if not activities:
        return json.dumps({"error": f"No activities found for '{destination}'"})
    
    # Price range mapping
    price_map = {
        "Free": 0,
        "$": 20,
        "$$": 50,
        "$$$": 100,
        "$$$$": 200
    }
    
    # Activity level mapping (activities per day)
    level_map = {
        "low": 1,
        "moderate": 2,
        "high": 3
    }
    
    activities_per_day = level_map.get(activity_level.lower(), 2)
    total_activities = days * activities_per_day
    
    # Calculate average cost
    total_cost = 0
    for i in range(min(total_activities, len(activities))):
        activity = activities[i % len(activities)]
        cost = price_map.get(activity["price_range"], 50)
        total_cost += cost
    
    return json.dumps({
        "destination": destination,
        "days": days,
        "activity_level": activity_level,
        "activities_per_day": activities_per_day,
        "total_activities": min(total_activities, len(activities)),
        "estimated_cost_usd": total_cost,
        "cost_breakdown": {
            "per_day": round(total_cost / days, 2),
            "per_activity": round(total_cost / min(total_activities, len(activities)), 2)
        }
    }, indent=2)


if __name__ == "__main__":
    # Run the MCP server
    mcp.run(transport='stdio')
