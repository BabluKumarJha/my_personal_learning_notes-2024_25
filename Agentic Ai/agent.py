# agent.py

from langgraph.graph import START, END, StateGraph
from typing import Annotated
from typing_extensions import TypedDict
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.types import interrupt, Command
from dotenv import load_dotenv
import os

load_dotenv()

# Define State
class State(TypedDict):
    messages: Annotated[list, add_messages]

# Tool: Get stock price
@tool
def get_stock_price(symbol: str) -> float:
    '''This function will return current stock price for given symbole'''
    symbol = symbol.upper()
    return {
        "AAPL": 100.4,
        "MSFT": 200.3,
        "AMZN": 150.0,
        "RIL": 87.6
    }.get(symbol, 0.0)

# Tool: Buy stocks
@tool
def buy_stocks(symbol: str, quantity: int, total_price: float) -> str:
    '''Buy stock according to user query.'''
    decision = interrupt(f"Approve buying {quantity} {symbol} stocks for ${total_price:.2f}?")
    if decision == 'yes':
        return f"You bought {quantity} share(s) of {symbol} for ${total_price:.2f}"
    else:
        return "Buying declined."

tools = [get_stock_price, buy_stocks]

# LLM
llm = init_chat_model("google_genai:gemini-2.0-flash")
llm_with_tools = llm.bind_tools(tools)

# Node
def chatbot_node(state: State) -> State:
    msg = llm_with_tools.invoke(state['messages'])
    return {'messages': [msg]}

# Build Graph
builder = StateGraph(State)
builder.add_node("chatbot", chatbot_node)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "chatbot")
builder.add_conditional_edges("chatbot", tools_condition)
builder.add_edge("tools", "chatbot")
builder.add_edge("chatbot", END)

memory = MemorySaver()
graph = builder.compile(checkpointer=memory)

# Global config
config = {
    "configurable": {
        "thread_id": "buy_thread"
    }
}

def run_conversation(user_input, decision=None):
    if decision == 'yes':
        return graph.invoke(Command(resume=decision), config=config)
    else:
        return graph.invoke({"messages": [{"role": "user", "content": user_input}]}, config=config)



