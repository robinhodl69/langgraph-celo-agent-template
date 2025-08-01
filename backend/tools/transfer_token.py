
"""
Professional tool for sending ERC-20 tokens (cUSD) to a specified address.
Designed for extensibility and integration with agent nodes.
"""

from utils.celo import send_erc20


def transfer_token_tool(state: dict) -> str:
    """
    Send ERC-20 tokens to a recipient using agent state and return a formatted message.
    Args:
        state: Dictionary containing at least 'recipient' and 'amount' keys
    Returns:
        str: Confirmation message
    """
    from utils.celo import send_celo
    recipient = state.get("recipient")
    amount = state.get("amount")
    if not recipient or amount is None:
        raise ValueError("State must contain 'recipient' and 'amount' keys.")
    tx = send_celo(recipient, amount)
    return (
        f"Transfer sent to {tx['to_address']}: {tx['amount']} CELO. "
        f"Transaction hash: {tx['transaction_hash']}"
    )
