#!/bin/bash

echo "========================================"
echo "  Starting Travel AI Agent"
echo "========================================"
echo ""

# Check if Ollama is running
if ! pgrep -x "ollama" > /dev/null
then
    echo "Starting Ollama server..."
    ollama serve &
    sleep 3
fi

echo "Starting Travel AI Agent..."
echo ""
python app.py
