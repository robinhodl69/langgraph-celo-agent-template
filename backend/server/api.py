"""
FastAPI server for the Celo agent backend.
Defines the main API app for handling chat requests.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from graphs.celo_graph import input_node, llm_node
from graphs.router.intent_router import tool_router_node
from graphs.nodes.balance_node import get_balance_node
from graphs.nodes.transfer_node import transfer_token_node
from graphs.nodes.public_address_node import get_public_address_node
from graphs.nodes.response_node import response_node

app = FastAPI(title="LangGraph Celo Agent API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Puedes especificar ["http://localhost:5173"] para mayor seguridad
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    """
    Receives a user message, executes the agent graph, and returns the response.
    """
    # Initialize agent state
    state = {"messages": [], "last_action": None}
    # Input node
    state = input_node(request.message, state)
    # Tool router node: detect intent first
    state = tool_router_node(state)
    # Route to correct node based on detected action
    action = state.get("tool_action")
    if action == "balance":
        state = get_balance_node(state)
    elif action == "transfer":
        state = transfer_token_node(state)
    elif action == "get_public_address":
        state = get_public_address_node(state)
    else:
        # For general queries, call LLM node
        state = llm_node(state)
    # Response node
    response = response_node(state)
    return JSONResponse({"response": response})
