"""
Centralized intent router for agent actions.
Detects user intent and sets routing info in state for downstream nodes.
"""
from typing import Dict, Any
import re

def tool_router_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Analyzes user message and determines the appropriate action.
    Sets tool_action in state for routing in the main API flow.
    """
    last_message = state["messages"][-1]["content"] if state["messages"] else ""
    action = "none"
    params = {}

    # Professional intent detection: balance, transfer, public address
    if re.search(r"balance|how much|cu[a|á]nto|saldo|cuanto tengo", last_message, re.IGNORECASE):
        action = "balance"
        # Extract address if provided
        match = re.search(r"0x[a-fA-F0-9]{40}", last_message)
        if match:
            params["address"] = match.group(0)
    elif re.search(r"transfer|send|manda|env[ií]a|pay|pagar", last_message, re.IGNORECASE):
        action = "transfer"
        # Extract recipient address
        address_match = re.search(r"0x[a-fA-F0-9]{40}", last_message)
        # Extract amount
        amount_match = re.search(r"(\d+(\.\d+)?)", last_message)
        if address_match:
            params["recipient"] = address_match.group(0)
        if amount_match:
            params["amount"] = float(amount_match.group(1))
    elif re.search(r"public address|evm address|wallet address|my address|mi direcci[oó]n|direcci[oó]n p[uú]blica", last_message, re.IGNORECASE):
        action = "get_public_address"

    # Set the detected action and parameters in state
    state["tool_action"] = action
    state.update(params)
    state["last_action"] = "intent_detected"
    return state
