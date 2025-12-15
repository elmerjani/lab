"""
Travel AI Agent with Ollama and MCP Servers
This agent helps users plan trips using local LLM (Ollama) and MCP tool servers
"""
import asyncio
import json
from typing import List, Dict, Any
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from contextlib import AsyncExitStack

# Try importing ollama
try:
    import ollama
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False
    print("⚠️  Ollama package not installed. Install with: pip install ollama")


class TravelAgent:
    """AI Travel Agent using Ollama and MCP servers"""
    
    def __init__(self, model_name: str = "llama3.2", budget_limit: float = None):
        self.model_name = model_name
        self.tools = {}
        self.sessions = {}
        self.exit_stack = AsyncExitStack()
        self.conversation_history = []
        self.tool_call_history = []  # Track all tool calls for display
        self.budget_limit = budget_limit  # Budget constraint
        self.current_trip_budget = 0  # Track current trip cost
        
    async def connect_to_server(self, server_name: str, script_path: str):
        """Connect to an MCP server"""
        server_params = StdioServerParameters(
            command="python",
            args=[script_path],
            env=None
        )
        
        stdio_transport = await self.exit_stack.enter_async_context(
            stdio_client(server_params)
        )
        stdio, write = stdio_transport
        session = await self.exit_stack.enter_async_context(
            ClientSession(stdio, write)
        )
        
        await session.initialize()
        
        # Get available tools from this server
        response = await session.list_tools()
        self.sessions[server_name] = session
        
        for tool in response.tools:
            self.tools[tool.name] = {
                "session": session,
                "schema": tool
            }
        
        print(f"✅ Connected to {server_name} - {len(response.tools)} tools available")
        
    async def initialize(self):
        """Initialize connection to all MCP servers"""
        print("🚀 Initializing Travel AI Agent...")
        print(f"🤖 Using model: {self.model_name}")
        
        # Connect to all MCP servers
        servers = [
            ("destinations", "destinations_mcp_server.py"),
            ("weather", "weather_mcp_server.py"),
            ("activities", "activities_mcp_server.py"),
            ("budget", "budget_mcp_server.py"),
            ("currency", "currency_mcp_server.py"),
            ("calculator", "calculator_mcp_server.py")
        ]
        
        for server_name, script_path in servers:
            try:
                await self.connect_to_server(server_name, script_path)
            except Exception as e:
                print(f"⚠️  Failed to connect to {server_name}: {e}")
        
        print(f"\n📋 Total tools available: {len(self.tools)}")
        print("Available tools:", ", ".join(self.tools.keys()))
        print()
        
    async def call_tool(self, tool_name: str, arguments: dict, display: bool = True) -> Any:
        """Call an MCP tool and optionally display it"""
        if tool_name not in self.tools:
            return {"error": f"Tool '{tool_name}' not found"}
        
        tool_info = self.tools[tool_name]
        session = tool_info["session"]
        
        # Display tool call in GUI/console
        if display:
            self._display_tool_call(tool_name, arguments)
        
        try:
            result = await session.call_tool(tool_name, arguments)
            result_text = result.content[0].text if result.content else "No result"
            
            # Track tool call for history
            self.tool_call_history.append({
                "tool": tool_name,
                "arguments": arguments,
                "result": result_text,
                "timestamp": asyncio.get_event_loop().time()
            })
            
            # Track budget if this is a budget estimation tool
            if tool_name == "estimate_budget":
                try:
                    result_json = json.loads(result_text)
                    if "total_trip_cost" in result_json:
                        self.current_trip_budget = result_json["total_trip_cost"]
                except:
                    pass
            
            return result_text
        except Exception as e:
            return {"error": str(e)}
    
    def _display_tool_call(self, tool_name: str, arguments: dict):
        """Display a tool call in the GUI/console"""
        print("\n" + "─" * 60)
        print(f"🔧 TOOL CALL: {tool_name}")
        print("─" * 60)
        for key, value in arguments.items():
            print(f"   📌 {key}: {value}")
        print("─" * 60)
        print("⏳ Executing...\n")
    
    def parse_tool_calls(self, text: str) -> List[Dict[str, Any]]:
        """Parse tool calls from LLM response"""
        tool_calls = []
        
        # Look for tool call patterns like: TOOL: tool_name(arg1="value1", arg2="value2")
        import re
        pattern = r'TOOL:\s*(\w+)\((.*?)\)'
        matches = re.finditer(pattern, text, re.DOTALL)
        
        for match in matches:
            tool_name = match.group(1)
            args_str = match.group(2)
            
            # Parse arguments
            args = {}
            arg_pattern = r'(\w+)=["\'](.*?)["\']'
            for arg_match in re.finditer(arg_pattern, args_str):
                arg_name = arg_match.group(1)
                arg_value = arg_match.group(2)
                args[arg_name] = arg_value
            
            tool_calls.append({
                "tool": tool_name,
                "arguments": args
            })ritique_itinerary(self, itinerary_data: str) -> Dict[str, Any]:
        """Critic agent to validate itineraries"""
        if not OLLAMA_AVAILABLE:
            return {"valid": True, "issues": [], "suggestions": []}
        
        critic_prompt = f"""You are a travel itinerary critic. Analyze the following itinerary and identify any issues or improvements.

Itinerary Data:
{itinerary_data}

Check for:
1. Unrealistic time allocations (too many activities in one day)
2. Missing important information (transportation, meal breaks)
3. Activities that might be closed on certain days
4. Poor activity sequencing (too much travel between locations)
5. Budget concerns
6. Weather considerations

Respond ONLY in JSON format:
{{
    "valid": true/false,
    "overall_score": 1-10,
    "issues": ["list of issues found"],
    "suggestions": ["list of improvement suggestions"],
    "recommended_changes": ["specific changes to make"]
}}"""

        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[{"role": "user", "content": critic_prompt}]
            )
            
            critique_text = response['message']['content']
            
            # Try to extract JSON from response
            import re
            json_match = re.search(r'\{.*\}', critique_text, re.DOTALL)
            if json_match:
                critique = json.loads(json_match.group())
                return critique
            else:
                return {
                    "valid": True,
                    "overall_score": 7,
                    "issues": [],
                    "suggestions": [critique_text]
                }
        except Exception as e:
            prin# Call tool with display enabled
                result = await self.call_tool(tool_name, arguments, display=True)
                tool_results.append(f"Tool: {tool_name}\nResult: {result}")
                
                # If this was an itinerary recommendation, critique it
                if tool_name == "recommend_itinerary":
                    print("\n🔍 Running Critic Agent to validate itinerary...")
                    critique = await self.critique_itinerary(str(result))
                    
                    if not critique.get("valid", True) or critique.get("issues"):
                        print("\n⚠️  CRITIQUE RESULTS:")
                        print(f"   Score: {critique.get('overall_score', 'N/A')}/10")
                        if critique.get("issues"):
                            print("   Issues found:")
                            for issue in critique.get("issues", []):
                                print(f"      • {issue}")
                        if critique.get("suggestions"):
                            print("   Suggestions:")
                            for suggestion in critique.get("suggestions", []):
                                print(f"      • {suggestion}")
                        print()
                        
                        # Add critique to results
                        tool_results.append(f"Itinerary Critique:\n{json.dumps(critique, indent=2)}")
            
            # Check budget constraint after budget estimation
            if any(tc["tool"] == "estimate_budget" for tc in tool_calls):
                budget_check = await self.check_budget_constraint()
      Ask user if they want to set a budget constraint
    budget_limit = None
    try:
        budget_input = input("\n💰 Set a budget limit for your trip (USD)? (press Enter to skip): ").strip()
        if budget_input:
            budget_limit = float(budget_input)
            print(f"✅ Budget limit set to: ${budget_limit:,.2f}\n")
    except ValueError:
        print("⚠️  Invalid budget amount. Proceeding without budget constraint.\n")
    
    # Initialize agent
    agent = TravelAgent(model_name="llama3.2", budget_limit=budget_limit)  # Change model as needed
    await agent.initialize()
    
    print("\n💬 Chat with your Travel Agent! (type 'quit' to exit)")
    if budget_limit:
        print(f"💰 Active Budget Constraint: ${budget_limit:,.2f}")
    print(
                    print(f"   Budget Limit: ${budget_check['budget_limit']:,.2f}")
                    print(f"   Current Plan: ${budget_check['current_budget']:,.2f}")
                    print(f"   Overage: ${budget_check['overage']:,.2f}")
                    print(f"   Over by: {budget_check['percentage'] - 100:.1f}%")
                    print("=" * 60)
                    print("\n🔄 Automatically replanning to fit budget...\n")
                    
                    # Get the original plan from tool results
                    original_plan = "\n".join(tool_results)
                    replan_suggestions = await self.replan_with_budget(original_plan)
                    
                    tool_results.append(f"\n⚠️ BUDGET EXCEEDED - Replan Suggestions:\n{replan_suggestions
    async def check_budget_constraint(self) -> Dict[str, Any]:
        """Check if current trip budget exceeds the constraint"""
        if self.budget_limit is None:
            return {"within_budget": True, "message": "No budget constraint set"}
        
        if self.current_trip_budget == 0:
            return {"within_budget": True, "message": "No budget calculated yet"}
        
        within_budget = self.current_trip_budget <= self.budget_limit
        overage = self.current_trip_budget - self.budget_limit if not within_budget else 0
        
        return {
            "within_budget": within_budget,
            "budget_limit": self.budget_limit,
            "current_budget": self.current_trip_budget,
            "overage": overage,
            "percentage": (self.current_trip_budget / self.budget_limit * 100) if self.budget_limit > 0 else 0
        }
    
    async def replan_with_budget(self, original_plan: str) -> str:
        """Automatically replan trip to fit within budget"""
        if not OLLAMA_AVAILABLE:
            return "Cannot replan: Ollama not available"
        
        budget_status = await self.check_budget_constraint()
        
        replan_prompt = f"""The current travel plan exceeds the budget constraint.

Budget Limit: ${budget_status['budget_limit']}
Current Estimate: ${budget_status['current_budget']}
Overage: ${budget_status['overage']}

Original Plan:
{original_plan}

Please suggest specific modifications to reduce costs:
1. Downgrade accommodation (luxury -> mid -> budget)
2. Reduce number of days
3. Choose fewer expensive activities
4. Suggest alternative cheaper destinations

Provide concrete actionable changes to get within budget."""

        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[{"role": "user", "content": replan_prompt}]
            )
            return response['message']['content']
        except Exception as e:
            return f"Error replanning: {e}"

    async def c
        
        return tool_calls
    
    def create_system_prompt(self) -> str:
        """Create the system prompt with available tools"""
        tools_description = "\n".join([
            f"- {name}: {tool['schema'].description}"
            for name, tool in self.tools.items()
        ])
        
        return f"""You are a helpful and knowledgeable travel planning assistant. You help users plan amazing trips by providing information about destinations, weather, activities, and budgets.

You have access to these tools:
{tools_description}

When you need to use a tool, format it exactly like this:
TOOL: tool_name(param1="value1", param2="value2")

For example:
TOOL: search_destinations(query="beach", max_results="3")
TOOL: get_current_weather(destination="Paris")
TOOL: estimate_budget(destination="Tokyo", days="5", travel_style="mid", num_travelers="2")
TOOL: convert_currency(amount="1000", from_currency="USD", to_currency="EUR")
TOOL: calculate(expression="500 + 300 * 2")

After calling a tool, wait for the result before proceeding. Use the tool results to provide comprehensive and helpful answers.

Be conversational, friendly, and enthusiastic about travel. Provide practical advice and recommendations based on the tool results."""

    async def chat(self, user_message: str) -> str:
        """Process a user message and return response"""
        if not OLLAMA_AVAILABLE:
            return "❌ Ollama is not installed. Please install it with: pip install ollama"
        
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Create messages for Ollama
        messages = [
            {"role": "system", "content": self.create_system_prompt()}
        ] + self.conversation_history
        
        max_iterations = 5
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            
            # Call Ollama
            try:
                response = ollama.chat(
                    model=self.model_name,
                    messages=messages
                )
                assistant_message = response['message']['content']
            except Exception as e:
                return f"❌ Error calling Ollama: {e}\n\nMake sure Ollama is running with: ollama serve"
            
            # Check if LLM wants to use tools
            tool_calls = self.parse_tool_calls(assistant_message)
            
            if not tool_calls:
                # No tools needed, return response
                self.conversation_history.append({
                    "role": "assistant",
                    "content": assistant_message
                })
                return assistant_message
            
            # Execute tool calls
            tool_results = []
            for tool_call in tool_calls:
                tool_name = tool_call["tool"]
                arguments = tool_call["arguments"]
                
                print(f"🔧 Calling tool: {tool_name}({arguments})")
                result = await self.call_tool(tool_name, arguments)
                tool_results.append(f"Tool: {tool_name}\nResult: {result}")
            
            # Add tool results to conversation
            tool_response = "\n\n".join(tool_results)
            messages.append({
                "role": "assistant",
                "content": assistant_message
            })
            messages.append({
                "role": "user",
                "content": f"Tool results:\n{tool_response}\n\nPlease provide a final response to the user based on these results."
            })
        
        return "⚠️ Max iterations reached. Please try rephrasing your question."
    
    async def cleanup(self):
        """Cleanup resources"""
        await self.exit_stack.aclose()


async def main():
    """Main function to run the travel agent"""
    print("=" * 60)
    print("🌍  TRAVEL AI AGENT - Powered by Ollama & MCP")
    print("=" * 60)
    
    # Initialize agent
    agent = TravelAgent(model_name="gemma3:4b")  # Change model as needed
    await agent.initialize()
    
    print("\n💬 Chat with your Travel Agent! (type 'quit' to exit)\n")
    
    try:
        while True:
            # Get user input
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\n✈️  Safe travels! Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Get response
            print("\n🤖 Agent: ", end="", flush=True)
            response = await agent.chat(user_input)
            print(response)
            print()
            
    except KeyboardInterrupt:
        print("\n\n✈️  Safe travels! Goodbye!")
    finally:
        await agent.cleanup()


if __name__ == "__main__":
    asyncio.run(main())