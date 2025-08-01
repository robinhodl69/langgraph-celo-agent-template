"""
Node responsible for executing the transfer tool and updating the agent state.
Handles errors and appends results professionally.
"""
from typing import Dict, Any
from tools.transfer_token import transfer_token_tool

def transfer_token_node(state: Dict[str, Any]) -> Dict[str, Any]:
    try:
        result = transfer_token_tool(state)
    except Exception as e:
        result = f"Transfer error: {str(e)}"
    state["messages"].append({"role": "tool", "content": result})
    state["last_action"] = "token_transferred"
    return state
