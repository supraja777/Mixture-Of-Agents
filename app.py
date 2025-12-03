from langgraph.graph import START, END, StateGraph
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_groq import ChatGroq
from langgraph.graph import MessagesState
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model = "llama-3.3-70b-versatile")

router_system = SystemMessage(
    content = """
        You are a Router AI.
        Look at the last user message.
        Choose ONLY ONE expert:
        - math
        - coding
        - writing

        Respond with EXACTLY one word: math OR coding OR writing.
    """
)

def router_node(state: MessagesState):
    messages = [router_system] + state["messages"]
    result = llm.invoke(messages)
    choice = result.content.strip().lower()

    return {"route" : choice} # router decides

# -------------------------
# EXPERT NODES
# -------------------------

def math_node(state: MessagesState):
    question = state["messages"][-1].content
    ans = llm.invoke([SystemMessage(content="You are a math expert"), 
                      HumanMessage(content = question)])
    return {"messages": [ans]}

def writing_node(state: MessagesState):
    question = state["messages"][-1].content
    ans = llm.invoke([SystemMessage(content="You are a writing expert"), 
                      HumanMessage(content = question)])
    return {"messages": [ans]}

def coding_node(state: MessagesState):
    question = state["messages"][-1].content
    ans = llm.invoke([SystemMessage(content="You are a coding expert"), 
                      HumanMessage(content = question)])
    return {"messages": [ans]}


# -------------------------
# BUILD GRAPH
# -------------------------

builder = StateGraph(MessagesState)

builder.add_node("router", router_node)
builder.add_node("math", math_node)
builder.add_node("coding", coding_node)
builder.add_node("writing", writing_node)

builder.add_edge(START, "router")
builder.add_conditional_edges(
    "router",
    lambda x : x["route"], {
        "math": "math",
        "coding": "coding",
        "writing": "writing"
    }
)
builder.add_edge("math", END)
builder.add_edge("coding", END)
builder.add_edge("writing", END)

graph = builder.compile()

# -------------------------
# RUN
# -------------------------
messages = [HumanMessage(content = "Write a python function to reverse a list")]
result = graph.invoke({"messages": messages})

for m in result["messages"]:
    m.pretty_print()