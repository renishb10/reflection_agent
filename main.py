from typing import Dict
from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, StateGraph, MessagesState

from chains import generate_chain, reflect_chain

REFLECT = "reflect"
GENERATE = "generate"

# --- Nodes ---------------------------------------------------------------

def generation_node(state: Dict) -> Dict:
    """
    Take the running conversation in state["messages"],
    call your generate_chain, and append the AI's reply.
    """
    ai_msg: BaseMessage = generate_chain.invoke({"messages": state["messages"]})
    return {"messages": [ai_msg]}  # ✅ return a delta


def reflection_node(state: Dict) -> Dict:
    """
    Reflect on the current conversation, produce a HumanMessage (e.g., a revised prompt),
    and append it to the message list.
    """
    res: BaseMessage = reflect_chain.invoke({"messages": state["messages"]})
    # If your reflect_chain returns a string, wrap it in HumanMessage(content=res)
    return {"messages": [HumanMessage(content=res.content if hasattr(res, "content") else str(res))]}

# --- Graph ---------------------------------------------------------------

builder = StateGraph(MessagesState)  # ✅ provide state schema
builder.add_node(GENERATE, generation_node)
builder.add_node(REFLECT, reflection_node)
builder.set_entry_point(GENERATE)

def should_continue(state: Dict) -> str:
    """
    Decide whether to stop or reflect, based on conversation length.
    """
    num_msgs = len(state.get("messages", []))
    return END if num_msgs > 6 else REFLECT

builder.add_conditional_edges(
    GENERATE,
    should_continue,
    {END: END, REFLECT: REFLECT}
)
builder.add_edge(REFLECT, GENERATE)

graph = builder.compile()

# (Optional) visualize
try:
    print(graph.get_graph().draw_mermaid())
    graph.get_graph().print_ascii()
except Exception:
    pass

# --- Run -----------------------------------------------------------------

if __name__ == "__main__":
    print("Hello LangGraph")
    input_text = (
        'Make this tweet better: "@LangChainAI — the new Tool Calling feature is underrated. '
        "After a long wait, it's here—making agent implementation across models with function calling super easy. "
        'Made a video covering their latest blog post."'
    )
    response = graph.invoke({"messages": [HumanMessage(content=input_text)]})
    # response is the final state dict; latest message is at the end
    for m in response["messages"]:
        role = getattr(m, "type", getattr(m, "role", "msg"))
        print(f"[{role}] {getattr(m, 'content', m)}")
