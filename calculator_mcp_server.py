"""
MCP Server for Calculator Operations
Provides mathematical calculations for travel planning
"""
from mcp.server.fastmcp import FastMCP
import json
import math

# Initialize MCP server
mcp = FastMCP("calculator")


@mcp.tool()
def calculate(expression: str) -> str:
    """
    Perform a mathematical calculation.
    
    Args:
        expression: Mathematical expression to evaluate (e.g., '100 + 50 * 2', '(500 + 300) / 2')
        
    Returns:
        JSON string with calculation result
    """
    try:
        # Safe evaluation - only allow math operations
        allowed_names = {
            'abs': abs, 'round': round, 'min': min, 'max': max,
            'sum': sum, 'pow': pow, 'sqrt': math.sqrt,
            'pi': math.pi, 'e': math.e
        }
        
        # Evaluate the expression
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        
        return json.dumps({
            "expression": expression,
            "result": result,
            "formatted": f"{result:,.2f}" if isinstance(result, (int, float)) else str(result)
        }, indent=2)
        
    except Exception as e:
        return json.dumps({
            "error": f"Calculation error: {str(e)}",
            "expression": expression
        })


@mcp.tool()
def add(a: float, b: float) -> str:
    """
    Add two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        JSON string with result
    """
    result = a + b
    return json.dumps({
        "operation": "addition",
        "a": a,
        "b": b,
        "result": result,
        "formatted": f"{a} + {b} = {result}"
    }, indent=2)


@mcp.tool()
def subtract(a: float, b: float) -> str:
    """
    Subtract two numbers.
    
    Args:
        a: First number
        b: Second number (subtracted from a)
        
    Returns:
        JSON string with result
    """
    result = a - b
    return json.dumps({
        "operation": "subtraction",
        "a": a,
        "b": b,
        "result": result,
        "formatted": f"{a} - {b} = {result}"
    }, indent=2)


@mcp.tool()
def multiply(a: float, b: float) -> str:
    """
    Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        JSON string with result
    """
    result = a * b
    return json.dumps({
        "operation": "multiplication",
        "a": a,
        "b": b,
        "result": result,
        "formatted": f"{a} × {b} = {result}"
    }, indent=2)


@mcp.tool()
def divide(a: float, b: float) -> str:
    """
    Divide two numbers.
    
    Args:
        a: Dividend
        b: Divisor
        
    Returns:
        JSON string with result
    """
    if b == 0:
        return json.dumps({
            "error": "Cannot divide by zero"
        })
    
    result = a / b
    return json.dumps({
        "operation": "division",
        "a": a,
        "b": b,
        "result": result,
        "formatted": f"{a} ÷ {b} = {result}"
    }, indent=2)


@mcp.tool()
def percentage(value: float, percentage: float) -> str:
    """
    Calculate percentage of a value.
    
    Args:
        value: The base value
        percentage: Percentage to calculate (e.g., 10 for 10%)
        
    Returns:
        JSON string with result
    """
    result = (value * percentage) / 100
    return json.dumps({
        "operation": "percentage",
        "value": value,
        "percentage": percentage,
        "result": result,
        "formatted": f"{percentage}% of {value} = {result}"
    }, indent=2)


@mcp.tool()
def calculate_tip(bill_amount: float, tip_percentage: float) -> str:
    """
    Calculate tip amount and total bill.
    
    Args:
        bill_amount: Original bill amount
        tip_percentage: Tip percentage (e.g., 15 for 15%)
        
    Returns:
        JSON string with tip calculation
    """
    tip_amount = (bill_amount * tip_percentage) / 100
    total = bill_amount + tip_amount
    
    return json.dumps({
        "bill_amount": round(bill_amount, 2),
        "tip_percentage": tip_percentage,
        "tip_amount": round(tip_amount, 2),
        "total": round(total, 2),
        "formatted": f"Bill: ${bill_amount:.2f} + Tip ({tip_percentage}%): ${tip_amount:.2f} = Total: ${total:.2f}"
    }, indent=2)


@mcp.tool()
def split_bill(total_amount: float, num_people: int, tip_percentage: float = 0) -> str:
    """
    Split a bill among multiple people.
    
    Args:
        total_amount: Total bill amount
        num_people: Number of people splitting the bill
        tip_percentage: Optional tip percentage to add before splitting
        
    Returns:
        JSON string with split calculation
    """
    if num_people <= 0:
        return json.dumps({"error": "Number of people must be greater than 0"})
    
    # Add tip if specified
    if tip_percentage > 0:
        tip_amount = (total_amount * tip_percentage) / 100
        total_with_tip = total_amount + tip_amount
    else:
        tip_amount = 0
        total_with_tip = total_amount
    
    per_person = total_with_tip / num_people
    
    return json.dumps({
        "original_amount": round(total_amount, 2),
        "tip_percentage": tip_percentage,
        "tip_amount": round(tip_amount, 2),
        "total_with_tip": round(total_with_tip, 2),
        "num_people": num_people,
        "per_person": round(per_person, 2),
        "formatted": f"${total_with_tip:.2f} ÷ {num_people} people = ${per_person:.2f} per person"
    }, indent=2)


@mcp.tool()
def calculate_average(numbers: str) -> str:
    """
    Calculate the average of a list of numbers.
    
    Args:
        numbers: Comma-separated list of numbers (e.g., '10,20,30,40')
        
    Returns:
        JSON string with average calculation
    """
    try:
        num_list = [float(n.strip()) for n in numbers.split(',')]
        
        if not num_list:
            return json.dumps({"error": "No numbers provided"})
        
        total = sum(num_list)
        average = total / len(num_list)
        
        return json.dumps({
            "numbers": num_list,
            "count": len(num_list),
            "sum": round(total, 2),
            "average": round(average, 2),
            "min": round(min(num_list), 2),
            "max": round(max(num_list), 2)
        }, indent=2)
        
    except Exception as e:
        return json.dumps({
            "error": f"Error parsing numbers: {str(e)}"
        })


@mcp.tool()
def compound_interest(principal: float, rate: float, time: float, compounds_per_year: int = 1) -> str:
    """
    Calculate compound interest (useful for travel savings).
    
    Args:
        principal: Initial amount
        rate: Annual interest rate (as percentage, e.g., 5 for 5%)
        time: Time period in years
        compounds_per_year: Number of times interest compounds per year (default: 1)
        
    Returns:
        JSON string with compound interest calculation
    """
    rate_decimal = rate / 100
    amount = principal * math.pow((1 + rate_decimal / compounds_per_year), compounds_per_year * time)
    interest_earned = amount - principal
    
    return json.dumps({
        "principal": round(principal, 2),
        "rate_percentage": rate,
        "time_years": time,
        "compounds_per_year": compounds_per_year,
        "final_amount": round(amount, 2),
        "interest_earned": round(interest_earned, 2),
        "formatted": f"${principal:.2f} at {rate}% for {time} years = ${amount:.2f} (interest: ${interest_earned:.2f})"
    }, indent=2)


@mcp.tool()
def distance_to_time(distance_km: float, speed_kmh: float) -> str:
    """
    Calculate travel time based on distance and speed.
    
    Args:
        distance_km: Distance in kilometers
        speed_kmh: Speed in kilometers per hour
        
    Returns:
        JSON string with time calculation
    """
    if speed_kmh <= 0:
        return json.dumps({"error": "Speed must be greater than 0"})
    
    time_hours = distance_km / speed_kmh
    hours = int(time_hours)
    minutes = int((time_hours - hours) * 60)
    
    return json.dumps({
        "distance_km": distance_km,
        "distance_miles": round(distance_km * 0.621371, 2),
        "speed_kmh": speed_kmh,
        "speed_mph": round(speed_kmh * 0.621371, 2),
        "time_hours": round(time_hours, 2),
        "time_formatted": f"{hours}h {minutes}m"
    }, indent=2)


if __name__ == "__main__":
    # Run the MCP server
    mcp.run(transport='stdio')
