#!/bin/bash
# Start the ReadyAI miner

cd ~/readyai-miner/bittensor-conversation-genome-project

# Load environment
source .env
source venv/bin/activate

echo "Starting ReadyAI Miner on SN33..."
echo "Wallet: $COLDKEY_NAME / $HOTKEY_NAME"
echo "Network: finney (mainnet)"
echo ""

python neurons/miner.py \
  --netuid 33 \
  --wallet.name "$COLDKEY_NAME" \
  --wallet.hotkey "$HOTKEY_NAME" \
  --wallet.path ~/.bittensor/wallets \
  --subtensor.network finney \
  --axon.port 60000
