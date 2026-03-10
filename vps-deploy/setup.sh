#!/bin/bash
# ReadyAI Miner VPS Setup Script
# Run this on a fresh Ubuntu 22.04 VPS

set -e

echo "=== ReadyAI Miner VPS Setup ==="
echo ""

# Update system
echo "[1/7] Updating system..."
sudo apt update && sudo apt upgrade -y

# Install dependencies
echo "[2/7] Installing dependencies..."
sudo apt install -y python3.11 python3.11-venv python3.11-dev git curl build-essential

# Create miner directory
echo "[3/7] Creating miner directory..."
mkdir -p ~/readyai-miner
cd ~/readyai-miner

# Clone repository
echo "[4/7] Cloning ReadyAI repository..."
if [ -d "bittensor-conversation-genome-project" ]; then
    echo "Repository already exists, pulling latest..."
    cd bittensor-conversation-genome-project
    git pull
else
    git clone https://github.com/afterpartyai/bittensor-conversation-genome-project.git
    cd bittensor-conversation-genome-project
fi

# Create virtual environment
echo "[5/7] Setting up Python environment..."
python3.11 -m venv venv
source venv/bin/activate

# Install requirements
echo "[6/7] Installing Python packages..."
pip install --upgrade pip
pip install -e .
pip install bittensor-cli

# Create .env file template
echo "[7/7] Creating environment file..."
cat > .env << 'EOF'
export SYSTEM_MODE=production

# Venice API Configuration
export VENICE_API_KEY=YOUR_VENICE_API_KEY_HERE
export LLM_TYPE_OVERRIDE=venice
export VENICE_MODEL=claude-opus-45

# Wallet Configuration
export COLDKEY_NAME=miner
export HOTKEY_NAME=default

# Network Configuration
export NETWORK=finney
export PORT=60000
export IP=0.0.0.0

# Debug (set to false for production)
export DEBUG_MODE=false

# DB Configuration
export CGP_API_READ_HOST=https://api.conversations.xyz
export CGP_API_READ_PORT=443
export CGP_API_WRITE_HOST=https://db.conversations.xyz
export CGP_API_WRITE_PORT=443
export START_LOCAL_CGP_API=false
EOF

echo ""
echo "=== Setup Complete ==="
echo ""
echo "Next steps:"
echo "1. Edit .env and add your VENICE_API_KEY"
echo "2. Transfer your wallet (see transfer-wallet.sh)"
echo "3. Start the miner with: ./start-miner.sh"
echo ""
