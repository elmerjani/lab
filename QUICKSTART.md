# Quick Start Guide - Travel AI Agent

## Installation (3 Steps)

### 1. Install Ollama
- Download from [ollama.ai](https://ollama.ai)
- Install and start Ollama
- Pull a model: `ollama pull llama3.2`

### 2. Install Python Dependencies
```bash
# Windows
setup.bat

# Mac/Linux
chmod +x setup.sh
./setup.sh
```

Or manually:
```bash
pip install -r requirements.txt
```

### 3. Run the Agent
```bash
# Windows
start.bat

# Mac/Linux
chmod +x start.sh
./start.sh

# Or directly
python app.py
```

## Quick Test

Once running, try these prompts:

1. **"I want to visit Paris for 5 days. What should I budget?"**
2. **"What's the weather like in Tokyo in April?"**
3. **"Recommend beach destinations for a honeymoon"**
4. **"Create a 3-day itinerary for Rome focused on history"**
5. **"Compare the cost of traveling to Bali vs Dubai for a week"**
6. **"Convert 5000 USD to EUR and JPY"**
7. **"Calculate the total if I spend 500 EUR, 200 EUR, and 350 EUR"**
8. **"What currency does Thailand use and what's the exchange rate?"**

## Supported Destinations

- Paris, France
- Tokyo, Japan
- Bali, Indonesia
- New York City, USA
- Dubai, UAE
- Rome, Italy
- London, UK
- Barcelona, Spain

## Troubleshooting

**Problem**: "Ollama is not installed"
- **Solution**: Install from ollama.ai and run `ollama pull llama3.2`

**Problem**: Agent is slow
- **Solution**: Use a faster model like `llama3.2:1b` or upgrade hardware

**Problem**: Connection errors
- **Solution**: Make sure Ollama is running: `ollama serve`

## Tips

- Be specific in your requests
- You can ask follow-up questions
- The agent can compare destinations, estimate budgets, and plan itineraries
- Type 'quit' to exit

**Enjoy planning your trips! ✈️🌍**
