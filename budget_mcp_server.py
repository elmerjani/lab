"""
MCP Server for Travel Budget Estimation
Provides comprehensive budget calculation tools for travel planning
"""
from mcp.server.fastmcp import FastMCP
import json

# Initialize MCP server
mcp = FastMCP("travel-budget")

# Cost data per destination (daily averages in USD)
DESTINATION_COSTS = {
    "paris": {
        "accommodation": {"budget": 50, "mid": 120, "luxury": 300},
        "food": {"budget": 30, "mid": 60, "luxury": 150},
        "transport": {"daily": 15},
        "multiplier": 1.0
    },
    "tokyo": {
        "accommodation": {"budget": 40, "mid": 100, "luxury": 280},
        "food": {"budget": 25, "mid": 50, "luxury": 120},
        "transport": {"daily": 20},
        "multiplier": 1.0
    },
    "bali": {
        "accommodation": {"budget": 20, "mid": 60, "luxury": 200},
        "food": {"budget": 15, "mid": 35, "luxury": 80},
        "transport": {"daily": 10},
        "multiplier": 0.7
    },
    "new york": {
        "accommodation": {"budget": 80, "mid": 180, "luxury": 400},
        "food": {"budget": 40, "mid": 80, "luxury": 180},
        "transport": {"daily": 35},
        "multiplier": 1.3
    },
    "dubai": {
        "accommodation": {"budget": 60, "mid": 150, "luxury": 450},
        "food": {"budget": 35, "mid": 70, "luxury": 160},
        "transport": {"daily": 25},
        "multiplier": 1.1
    },
    "rome": {
        "accommodation": {"budget": 45, "mid": 110, "luxury": 280},
        "food": {"budget": 30, "mid": 60, "luxury": 140},
        "transport": {"daily": 15},
        "multiplier": 0.95
    },
    "london": {
        "accommodation": {"budget": 70, "mid": 150, "luxury": 350},
        "food": {"budget": 35, "mid": 70, "luxury": 160},
        "transport": {"daily": 30},
        "multiplier": 1.2
    },
    "barcelona": {
        "accommodation": {"budget": 40, "mid": 100, "luxury": 250},
        "food": {"budget": 25, "mid": 55, "luxury": 130},
        "transport": {"daily": 15},
        "multiplier": 0.9
    }
}


@mcp.tool()
def estimate_budget(destination: str, days: int, travel_style: str = "mid", num_travelers: int = 1) -> str:
    """
    Estimate comprehensive travel budget for a destination.
    
    Args:
        destination: Name of the destination
        days: Number of days
        travel_style: Budget level - 'budget', 'mid', or 'luxury'
        num_travelers: Number of travelers
        
    Returns:
        JSON string with detailed budget breakdown
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    costs = None
    for key in DESTINATION_COSTS:
        if dest_key in key or key in dest_key:
            costs = DESTINATION_COSTS[key]
            dest_key = key
            break
    
    if not costs:
        # Use default costs
        costs = {
            "accommodation": {"budget": 50, "mid": 100, "luxury": 250},
            "food": {"budget": 30, "mid": 60, "luxury": 120},
            "transport": {"daily": 20},
            "multiplier": 1.0
        }
    
    style = travel_style.lower() if travel_style.lower() in ["budget", "mid", "luxury"] else "mid"
    
    # Calculate costs
    accommodation_per_night = costs["accommodation"][style]
    food_per_day = costs["food"][style]
    transport_per_day = costs["transport"]["daily"]
    
    # Total per person
    accommodation_total = accommodation_per_night * days
    food_total = food_per_day * days
    transport_total = transport_per_day * days
    activities_total = 50 * days if style == "budget" else 100 * days if style == "mid" else 200 * days
    
    subtotal = accommodation_total + food_total + transport_total + activities_total
    miscellaneous = subtotal * 0.1  # 10% buffer
    
    total_per_person = subtotal + miscellaneous
    grand_total = total_per_person * num_travelers
    
    # Flight estimate (rough estimate based on destination)
    flight_estimate = 500 * costs["multiplier"] * num_travelers
    
    return json.dumps({
        "destination": destination,
        "days": days,
        "travel_style": style,
        "num_travelers": num_travelers,
        "breakdown_per_person": {
            "accommodation": round(accommodation_total, 2),
            "food": round(food_total, 2),
            "local_transport": round(transport_total, 2),
            "activities": round(activities_total, 2),
            "miscellaneous": round(miscellaneous, 2),
            "subtotal": round(total_per_person, 2)
        },
        "estimated_flights": round(flight_estimate, 2),
        "total_trip_cost": round(grand_total + flight_estimate, 2),
        "daily_budget_per_person": round(total_per_person / days, 2)
    }, indent=2)


@mcp.tool()
def compare_budgets(destination1: str, destination2: str, days: int, travel_style: str = "mid") -> str:
    """
    Compare budget estimates between two destinations.
    
    Args:
        destination1: First destination name
        destination2: Second destination name
        days: Number of days
        travel_style: Budget level - 'budget', 'mid', or 'luxury'
        
    Returns:
        JSON string with budget comparison
    """
    # Get budgets for both destinations
    budget1_json = estimate_budget(destination1, days, travel_style, 1)
    budget2_json = estimate_budget(destination2, days, travel_style, 1)
    
    budget1 = json.loads(budget1_json)
    budget2 = json.loads(budget2_json)
    
    comparison = {
        "days": days,
        "travel_style": travel_style,
        "destination1": {
            "name": budget1["destination"],
            "total_cost": budget1["total_trip_cost"],
            "daily_budget": budget1["daily_budget_per_person"]
        },
        "destination2": {
            "name": budget2["destination"],
            "total_cost": budget2["total_trip_cost"],
            "daily_budget": budget2["daily_budget_per_person"]
        },
        "difference": {
            "total": round(abs(budget1["total_trip_cost"] - budget2["total_trip_cost"]), 2),
            "cheaper_destination": budget1["destination"] if budget1["total_trip_cost"] < budget2["total_trip_cost"] else budget2["destination"],
            "savings_percentage": round(abs(budget1["total_trip_cost"] - budget2["total_trip_cost"]) / max(budget1["total_trip_cost"], budget2["total_trip_cost"]) * 100, 1)
        }
    }
    
    return json.dumps(comparison, indent=2)


@mcp.tool()
def calculate_group_budget(destination: str, days: int, num_travelers: int, shared_rooms: bool = True) -> str:
    """
    Calculate budget for group travel with shared accommodation options.
    
    Args:
        destination: Name of the destination
        days: Number of days
        num_travelers: Number of people in the group
        shared_rooms: Whether accommodation is shared (affects cost)
        
    Returns:
        JSON string with group budget breakdown
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    costs = None
    for key in DESTINATION_COSTS:
        if dest_key in key or key in dest_key:
            costs = DESTINATION_COSTS[key]
            dest_key = key
            break
    
    if not costs:
        costs = {
            "accommodation": {"budget": 50, "mid": 100, "luxury": 250},
            "food": {"budget": 30, "mid": 60, "luxury": 120},
            "transport": {"daily": 20},
            "multiplier": 1.0
        }
    
    # Use mid-range pricing
    accommodation_per_night = costs["accommodation"]["mid"]
    
    # Shared accommodation discount
    if shared_rooms:
        # Assume 2 people per room
        num_rooms = (num_travelers + 1) // 2
        accommodation_total = accommodation_per_night * days * num_rooms
    else:
        accommodation_total = accommodation_per_night * days * num_travelers
    
    # Per person costs
    food_per_person = costs["food"]["mid"] * days
    transport_per_person = costs["transport"]["daily"] * days
    activities_per_person = 100 * days
    
    total_per_person_variable = food_per_person + transport_per_person + activities_per_person
    total_variable = total_per_person_variable * num_travelers
    
    grand_total = accommodation_total + total_variable
    per_person_share = grand_total / num_travelers
    
    return json.dumps({
        "destination": destination,
        "days": days,
        "num_travelers": num_travelers,
        "shared_accommodation": shared_rooms,
        "group_costs": {
            "total_accommodation": round(accommodation_total, 2),
            "total_food": round(food_per_person * num_travelers, 2),
            "total_transport": round(transport_per_person * num_travelers, 2),
            "total_activities": round(activities_per_person * num_travelers, 2),
            "grand_total": round(grand_total, 2)
        },
        "per_person": {
            "share": round(per_person_share, 2),
            "daily_budget": round(per_person_share / days, 2)
        },
        "savings_vs_individual": round((accommodation_per_night * days - (accommodation_total / num_travelers)) if shared_rooms else 0, 2)
    }, indent=2)


@mcp.tool()
def estimate_monthly_budget(destination: str, accommodation_type: str = "apartment") -> str:
    """
    Estimate budget for long-term stay (1 month).
    
    Args:
        destination: Name of the destination
        accommodation_type: Type of accommodation - 'apartment', 'hotel', 'hostel'
        
    Returns:
        JSON string with monthly budget estimate
    """
    dest_key = destination.lower().strip()
    
    # Find matching destination
    costs = None
    for key in DESTINATION_COSTS:
        if dest_key in key or key in dest_key:
            costs = DESTINATION_COSTS[key]
            dest_key = key
            break
    
    if not costs:
        costs = {
            "accommodation": {"budget": 50, "mid": 100, "luxury": 250},
            "food": {"budget": 30, "mid": 60, "luxury": 120},
            "transport": {"daily": 20},
            "multiplier": 1.0
        }
    
    # Monthly accommodation (discounted for long stay)
    monthly_rates = {
        "hostel": costs["accommodation"]["budget"] * 30 * 0.7,  # 30% discount
        "apartment": costs["accommodation"]["mid"] * 30 * 0.6,  # 40% discount
        "hotel": costs["accommodation"]["luxury"] * 30 * 0.8   # 20% discount
    }
    
    accommodation = monthly_rates.get(accommodation_type.lower(), monthly_rates["apartment"])
    
    # Monthly living costs
    food = costs["food"]["mid"] * 30
    transport = costs["transport"]["daily"] * 30 * 0.8  # Assume monthly pass
    utilities = 100 * costs["multiplier"]
    internet = 50 * costs["multiplier"]
    entertainment = 300
    miscellaneous = 200
    
    total = accommodation + food + transport + utilities + internet + entertainment + miscellaneous
    
    return json.dumps({
        "destination": destination,
        "duration": "1 month (30 days)",
        "accommodation_type": accommodation_type,
        "monthly_breakdown": {
            "accommodation": round(accommodation, 2),
            "food": round(food, 2),
            "transport": round(transport, 2),
            "utilities": round(utilities, 2),
            "internet": round(internet, 2),
            "entertainment": round(entertainment, 2),
            "miscellaneous": round(miscellaneous, 2),
            "total": round(total, 2)
        },
        "daily_average": round(total / 30, 2)
    }, indent=2)


if __name__ == "__main__":
    # Run the MCP server
    mcp.run(transport='stdio')