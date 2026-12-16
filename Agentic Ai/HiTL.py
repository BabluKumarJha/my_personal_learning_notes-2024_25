# Imports
from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool
from langgraph.types import interrupt, Command
from langchain.chat_models import init_chat_model
from typing import Annotated
from typing_extensions import TypedDict
from dotenv import load_dotenv
load_dotenv()

# Define conversation state
class State(TypedDict):
    messages: Annotated[list, add_messages]

# --- Tools ---

@tool
def get_stock_price(symbol: str) -> float:
    """Return the current price of a stock given the stock symbol."""
    symbol = symbol.upper()
    return {
        "AAPL": 100.4,
        "MSFT": 200.3,
        "AMZN": 150.0,
        "RIL": 87.6
    }.get(symbol, 0.0)

@tool
def buy_stocks(symbol: str, quantity: int, total_price: float) -> str:
    """Buy stock after approval from user."""
    decision = interrupt(f"Approve buying {quantity} {symbol} stocks for ${total_price:.2f}?")
    if decision.lower() == 'yes':
        return f"You bought {quantity} share(s) of {symbol} for a total of ${total_price:.2f}."
    else:
        return "Buying declined."

tools = [get_stock_price, buy_stocks]

# Bind the model with tools
llm = init_chat_model("google_genai:gemini-2.0-flash")
llm_with_tools = llm.bind_tools(tools)

# Define chatbot node
def chatbot_node(state: State) -> State:
    msg = llm_with_tools.invoke(state["messages"])
    return {"messages": [msg]}

# Build the graph
builder = StateGraph(State)
builder.add_node("chatbot", chatbot_node)
builder.add_node("tools", ToolNode(tools))

# Define the edges
builder.add_edge(START, "chatbot")
builder.add_conditional_edges("chatbot", tools_condition)
builder.add_edge("tools", "chatbot")
builder.add_edge("chatbot", END)

# Enable memory
memory = MemorySaver()
graph = builder.compile(checkpointer=memory)

# Set up user session
config = {
    "configurable": {
        "thread_id": "buy_thread"
    }
}

# --- Simulate a conversation ---

# Step 1: Ask for stock price
state = graph.invoke(
    {"messages": [{"role": "user", "content": "What is the current price of 10 MSFT stocks?"}]},
    config=config
)
print("Bot:", state["messages"][-1].content)

# Step 2: Ask to buy stocks
state = graph.invoke(
    {"messages": [{"role": "user", "content": "Buy 10 MSFT stocks at current price."}]},
    config=config
)

# Handle Human-in-the-Loop Interruption
if "__interrupt__" in state:
    print("Bot (HiTL):", state["__interrupt__"])
    decision = input("Approve (yes/no): ").strip().lower()

    # Resume after user approval
    state = graph.invoke(Command(resume=decision), config=config)
    print("Bot:", state["messages"][-1].content)
else:
    print("Bot:", state["messages"][-1].content)