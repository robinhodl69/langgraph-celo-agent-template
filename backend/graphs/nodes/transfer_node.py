"""
Node responsible for executing the transfer tool and updating the agent state.
Handles errors and appends results professionally with Celoscan hyperlinks.
"""
from typing import Dict, Any
from tools.transfer_token import transfer_token_tool

def transfer_token_node(state: Dict[str, Any]) -> Dict[str, Any]:
    try:
        result = transfer_token_tool(state)
        
        # Check if result contains a transaction hash
        if isinstance(result, str) and "Transaction hash:" in result:
            # Extract transaction hash from result
            lines = result.split('.')
            tx_hash = None
            to_address = None
            amount = None
            
            for line in lines:
                if 'Transaction hash:' in line:
                    tx_hash = line.split('Transaction hash: ')[1].strip()
                elif 'Transfer sent to' in line:
                    # Parse "Transfer sent to ADDRESS: AMOUNT CELO"
                    parts = line.replace('Transfer sent to ', '').split(': ')
                    if len(parts) >= 2:
                        to_address = parts[0].strip()
                        amount_part = parts[1].strip().split(' ')[0]  # Get just the number
                        amount = amount_part
            
            if tx_hash:
                # Get transfer details from state if not parsed from result
                if not to_address:
                    to_address = state.get("recipient", "Unknown")
                if not amount:
                    amount = state.get("amount", "Unknown")
                
                # Create hyperlink to Celo Alfajores scan
                celoscan_url = f"https://alfajores.celoscan.io/tx/{tx_hash}"
                
                enhanced_result = (
                    f"✅ Transfer successful!\n\n"
                    f"**Amount**: {amount} CELO\n"
                    f"**To**: {to_address}\n"
                    f"**Transaction Hash**: [{tx_hash}]({celoscan_url})\n\n"
                    f"🔗 [View on Celoscan]({celoscan_url})"
                )
                
                state["messages"].append({"role": "tool", "content": enhanced_result})
                state["last_action"] = "token_transferred"
                return state
        
        # If no transaction hash found, use original result
        state["messages"].append({"role": "tool", "content": result})
        
    except Exception as e:
        result = f"❌ Transfer error: {str(e)}"
        state["messages"].append({"role": "tool", "content": result})
    
    state["last_action"] = "token_transferred"
    return state
