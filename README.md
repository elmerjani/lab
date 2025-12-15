# 🌍 Travel AI Agent with Ollama & MCP

A comprehensive AI-powered travel planning assistant that runs **completely locally** using Ollama for the LLM and MCP (Model Context Protocol) servers for tools.

## Features

- **🤖 Local AI**: Uses Ollama (e.g., Llama 3.2) running on your machine
- **🔧 MCP Tool Servers**: Six specialized MCP servers for travel planning:
  - **Destinations Server**: Search destinations, get info, recommendations, comparisons
  - **Weather Server**: Current weather, forecasts, best travel months, weather comparisons
  - **Activities Server**: Find activities, search attractions, create itineraries, estimate activity costs
  - **Budget Server**: Comprehensive budget estimation, budget comparisons, group travel budgets, long-term stay costs
  - **Currency Converter**: Convert between 30+ currencies, get exchange rates, destination currencies
  - **Calculator**: Mathematical operations, tip calculations, bill splitting, savings calculations
- **💬 Conversational Interface**: Natural chat interface for planning trips
- **🔒 Privacy-Focused**: Everything runs locally, no data sent to external APIs

## Prerequisites

1. **Python 3.8+**
2. **Ollama**: Install from [ollama.ai](https://ollama.ai)
   - Download and install Ollama
   - Pull a model: `ollama pull llama3.2` (or another model of your choice)
   - Start Ollama: `ollama serve`

## Installation

1. **Clone or navigate to this directory**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify Ollama is running:**
   ```bash
   ollama list
   ```
   You should see your installed models (e.g., llama3.2)

## Usage

### Start the Travel Agent

```bash
python app.py
```

The agent will:
1. Connect to all four MCP servers
2. Display available tools
3. Start an interactive chat session

### Example Conversations

**Planning a trip:**
```
You: I want to plan a 5-day trip to Paris for 2 people
Agent: I'd be happy to help you plan your Paris trip! Let me gather some information...
```

**Getting weather information:**
```
You: What's the weather like in Tokyo in April?
Agent: Let me check the weather forecast for Tokyo in April...
```

**Budget comparison:**
```
You: Compare the budget for 7 days in Bali vs Dubai for a mid-range traveler
Agent: I'll compare the costs for both destinations...
```

**Activity recommendations:**
```
You: What are the best cultural activities in Rome?
Agent: Let me search for cultural activities in Rome...
```

**Currency conversion:**
```
You: Convert 2000 USD to Japanese Yen
Agent: Let me convert that for you...
```

**Budget calculations:**
```
You: If I spend 500 EUR in Paris and 300 EUR on activities, what's the total in USD?
Agent: Let me calculate that...
```

## Available MCP Tools

### Destinations Server (destinations_mcp_server.py)
- `search_destinations` - Search for destinations by keywords
- `get_destination_info` - Get detailed info about a destination
- `recommend_destinations` - Get recommendations based on preferences
- `compare_destinations` - Compare two destinations side-by-side

### Weather Server (weather_mcp_server.py)
- `get_current_weather` - Get current weather for a destination
- `get_weather_forecast` - Get weather forecast (1-14 days)
- `get_best_travel_months` - Find best months to visit
- `compare_weather` - Compare weather between two destinations

### Activities Server (activities_mcp_server.py)
- `get_activities` - Get activities at a destination
- `search_activities` - Search activities by keywords
- `recommend_itinerary` - Generate day-by-day itinerary
- `get_activity_categories` - Get available activity categories
- `estimate_activity_cost` - Estimate total activity costs

### Budget Server (budget_mcp_server.py)
- `estimate_budget` - Comprehensive budget estimation
- `compare_budgets` - Compare budgets between destinations
- `calculate_group_budget` - Calculate budget for group travel
- `estimate_monthly_budget` - Long-term stay budget (1 month)

### Currency Converter (currency_mcp_server.py)
- `convert_currency` - Convert amounts between currencies
- `get_exchange_rate` - Get exchange rate between two currencies
- `list_supported_currencies` - List all supported currencies
- `convert_multiple_currencies` - Convert to multiple currencies at once
- `get_destination_currency` - Get local currency for a destination

### Calculator (calculator_mcp_server.py)
- `calculate` - Evaluate mathematical expressions
- `add`, `subtract`, `multiply`, `divide` - Basic arithmetic
- `percentage` - Calculate percentage of a value
- `calculate_tip` - Calculate tip and total bill
- `split_bill` - Split bill among multiple people
- `calculate_average` - Calculate average of numbers
- `compound_interest` - Calculate compound interest for savings
- `distance_to_time` - Calculate travel time from distance and speed

## Customization

### Change the Ollama Model

Edit [app.py](app.py#L252):
```python
agent = TravelAgent(model_name="llama3.2")  # Change to your model
```

Available models (after pulling):
- `llama3.2` - Good balance of speed and quality
- `llama3.1` - Larger, more capable
- `mistral` - Fast and efficient
- `mixtral` - Very capable for complex reasoning

### Add More Destinations

Edit the databases in each MCP server:
- [destinations_mcp_server.py](destinations_mcp_server.py) - `DESTINATIONS_DB`
- [weather_mcp_server.py](weather_mcp_server.py) - `WEATHER_PATTERNS`
- [activities_mcp_server.py](activities_mcp_server.py) - `ACTIVITIES_DB`
- [budget_mcp_server.py](budget_mcp_server.py) - `DESTINATION_COSTS`

### Test Individual MCP Servers

Run any server standalone:
```bash
python destinations_mcp_server.py
python weather_mcp_server.py
python activities_mcp_server.py
python budget_mcp_server.py
python currency_mcp_server.py
python calculator_mcp_server.py
```

## Troubleshooting

**"Ollama is not installed"**
- Install ollama package: `pip install ollama`

**"Error calling Ollama: connection refused"**
- Make sure Ollama is running: `ollama serve`
- Check if the model is pulled: `ollama list`
- Pull a model if needed: `ollama pull llama3.2`

**"Failed to connect to [server]"**
- Make sure all MCP server files are in the same directory
- Check that the mcp package is installed: `pip install mcp`

**Slow responses**
- Use a smaller/faster model like `llama3.2:1b`
- Upgrade your hardware or use quantized models

## Architecture

```
┌─────────────────┐
│   User Input    │
└────────┬────────┘
         │
         v
┌─────────────────┐
│  Travel Agent   │ ← Uses Ollama LLM
│    (app.py)     │
└────────┬────────┘
         │
         ├──────────────┬──────────────┐
         │              │              │
         v              v              v
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Destinations │  │   Weather    │  │  Activities  │
│ MCP Server   │  │  MCP Server  │  │  MCP Server  │
└──────────────┘  └──────────────┘  └──────────────┘
         │              │              │
         v              v              v
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│    Budget    │  │   Currency   │  │  Calculator  │
│ MCP Server   │  │  MCP Server  │  │  MCP Server  │
└──────────────┘  └──────────────┘  └──────────────┘
```

## License

MIT License - Feel free to modify and extend!

## Contributing

Contributions welcome! Areas for improvement:
- Add more destinations and activities
- Integrate real weather APIs (OpenWeatherMap, etc.)
- Integrate real currency API (ExchangeRate-API, etc.)
- Add hotel booking integration
- Create a web UI
- Add more MCP servers (flights, hotels, reviews, transportation, etc.)
- Add support for more languages

---

**Happy Travels! 🌍✈️**
