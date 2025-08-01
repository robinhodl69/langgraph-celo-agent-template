# LangGraph Celo Agent Template

A minimal template for building AI agents with LangGraph that interact with the Celo blockchain on Alfajores testnet.

## 📝 Description

This template provides a clean foundation for creating Web3 AI agents that can:
- Query token balances on Celo Alfajores
- Transfer ERC-20 tokens
- Interact with users through a simple chat interface

Built with simplicity in mind - no complex configurations, just the essentials to get started with AI-powered Web3 interactions.

## 🏗️ Architecture

- **Backend**: FastAPI + LangGraph for agent orchestration
- **Frontend**: React + Vite for user interface
- **Blockchain**: Celo Alfajores testnet integration

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- Celo Alfajores testnet account

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Configure your .env file
python main.py
```

### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env
# Configure your .env file
npm run dev
```

## 🔧 Configuration

Copy the `.env.example` files and configure with your credentials:
- Anthropic API key for AI responses
- Celo testnet RPC URL
- Private key and contract addresses

## 🎯 Use Cases

Perfect for:
- Learning Web3 + AI integration
- Building blockchain-aware chatbots
- Prototyping DeFi automation tools
- Educational Web3 development

## 📄 License

MIT License - feel free to extend and adapt for your projects.