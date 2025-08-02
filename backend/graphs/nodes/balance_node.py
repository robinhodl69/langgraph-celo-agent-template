"""
Node responsible for executing the balance tool and updating the agent state.
Handles errors and appends results.
"""
from typing import Dict, Any
from tools.get_balance import get_balance_tool
from config import PUBLIC_ADDRESS

def get_balance_node(state: Dict[str, Any]) -> Dict[str, Any]:
    address = state.get("address") or state.get("recipient")
    if not address:
        # Fallback: use public address from config if available
        env_address = PUBLIC_ADDRESS
        if env_address:
            address = env_address
    if not address:
        result = "No address provided for balance query."
    else:
        balance = get_balance_tool(address)
        # Ensure the response is only in English and does not concatenate Spanish or duplicate info
        result = f"Balance of {address}: {balance} CELO (Alfajores testnet)"
    state["messages"].append({"role": "tool", "content": result})
    state["last_action"] = "balance_checked"
    state["response"] = result
    return state
