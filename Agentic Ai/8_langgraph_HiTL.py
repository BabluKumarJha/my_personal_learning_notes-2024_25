# HiTL-> Human in the loop
# purpose of creating this AI Agent-> Buy or check stock price after human apporval.


from langgraph.graph import START, END, StateGraph
from typing import Annotated
from typing_extensions import TypedDict
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.types import interrupt, Command
import langchain_google_genai

from dotenv import load_dotenv
load_dotenv()



class State(TypedDict):
    messages: Annotated[list, add_messages]

# define a fuction for stock prices
@tool # this is a tool
def get_stock_price(symbol: str) ->float:
    """"
    Return the current stock price of a give the stock symbol
    """
    symbol = symbol.upper() # convert lower case into upper case.
    return {
        "AAPL":100.4,
        "MSFT":200.3,
        "AMZN":150.0,
        "RIL":87.6
    }.get(symbol,0.0)


@tool
def buy_stocks(symbol:str, quantity: int, total_price:float)->str:
    '''Buy stock give the sotck symbol and quantity. '''
    decision = interrupt(f'Approve buying {quantity}{symbol} stocks for ${total_price:.2f}?')
    # interruption till user permission
    if decision == 'yes':
        return f"you bought {quantity} share of {symbol} for a total price of {total_price}"
    else:
        return 'Buying declined.'


tools = [get_stock_price, buy_stocks]

llm = init_chat_model("google_genai:gemini-2.0-flash")
llm_with_tools = llm.bind_tools(tools)

# make a chatbot function
def chatbot_node(state:State)->State:
    msg = llm_with_tools.invoke(state['messages'])
    return {'messages':[msg]}


builder = StateGraph(State)

# Node
builder.add_node('chatbot', chatbot_node)
builder.add_node('tools', ToolNode(tools))


# Edge
builder.add_edge(START,'chatbot')
builder.add_conditional_edges('chatbot', tools_condition)
builder.add_edge('tools','chatbot')
builder.add_edge('chatbot', END)

memory = MemorySaver()
graph = builder.compile(checkpointer=memory)
# print(graph)



# Configure memory
config = {
    'configurable':{
        'thread_id':'buy_thread'
    }
}

# Step 1: user asks price
state = graph.invoke(
    {'messages':[
        {"role":'user','content':'What is the current price of 10 MSFT stocks?'}
    ]},config=config
)
print('Bot:-', state['messages'][-1].content)



# Step 2: user asks for buy stock.
state = graph.invoke({'messages':[{'role':'user','content':'Buy 10 MSFT stocks at current price.'}]},config=config)
print(state.get("__interrupt__"))


# use input function for interruption. Because human should be some acess.
# required human approval for buy sell or anything else where risk or necessary.
decision = input('Approve (yes/no) :') # ask for human approval
decision = decision.lower()
state = graph.invoke(Command(resume = decision), config = config) # resuming task after using permission either do or not.
print('Bot:-', state['messages'][-1].content)
