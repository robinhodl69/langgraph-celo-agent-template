"""
Centralized intent router for agent actions.
Detects user intent and sets routing info in state for downstream nodes.
"""
from typing import Dict, Any
import re

def tool_router_node(state: Dict[str, Any]) -> Dict[str, Any]:
    last_message = state["messages"][-1]["content"] if state["messages"] else ""
    action = None
    params = {}

    # Professional intent detection: balance, transfer, public address
    if re.search(r"balance|how much|cu[a|á]nto|saldo", last_message, re.IGNORECASE):
        action = "balance"
        match = re.search(r"0x[a-fA-F0-9]{40}", last_message)
        if match:
            params["address"] = match.group(0)
    elif re.search(r"transfer|send|manda|env[ií]a|pay", last_message, re.IGNORECASE):
        action = "transfer"
        address_match = re.search(r"0x[a-fA-F0-9]{40}", last_message)
        amount_match = re.search(r"(\d+(\.\d+)?)", last_message)
        if address_match:
            params["recipient"] = address_match.group(0)
        if amount_match:
            params["amount"] = float(amount_match.group(1))
    elif re.search(r"public address|evm address|wallet address|my address", last_message, re.IGNORECASE):
        action = "get_public_address"
    else:
        action = "none"

    state["tool_action"] = action
    state.update(params)
    state["last_action"] = "tool_routed"
    return state
