"""
Node responsible for returning the configured public address from environment variables.
Appends the result to the agent state.
"""
from typing import Dict, Any
from config import PUBLIC_ADDRESS

def get_public_address_node(state: Dict[str, Any]) -> Dict[str, Any]:
    public_address = PUBLIC_ADDRESS or "Not configured"
    response = f"Your configured public address is: {public_address}"
    state["messages"].append({"role": "tool", "content": response})
    state["last_action"] = "public_address_returned"
    return state
