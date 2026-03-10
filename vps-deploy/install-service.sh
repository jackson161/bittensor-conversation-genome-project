#!/bin/bash
# Install systemd service for ReadyAI miner

set -e

USERNAME=$(whoami)
VENICE_KEY="${1:-YOUR_KEY_HERE}"

echo "=== Installing ReadyAI Miner Service ==="
echo "Username: $USERNAME"
echo ""

# Create service file with correct paths
cat > /tmp/readyai-miner.service << EOF
[Unit]
Description=ReadyAI Miner (SN33)
After=network.target

[Service]
Type=simple
User=$USERNAME
WorkingDirectory=/home/$USERNAME/readyai-miner/bittensor-conversation-genome-project
Environment="PATH=/home/$USERNAME/readyai-miner/bittensor-conversation-genome-project/venv/bin"
Environment="VENICE_API_KEY=$VENICE_KEY"
Environment="LLM_TYPE_OVERRIDE=venice"
Environment="VENICE_MODEL=claude-opus-45"
Environment="CGP_API_READ_HOST=https://api.conversations.xyz"
Environment="CGP_API_READ_PORT=443"
Environment="CGP_API_WRITE_HOST=https://db.conversations.xyz"
Environment="CGP_API_WRITE_PORT=443"
ExecStart=/home/$USERNAME/readyai-miner/bittensor-conversation-genome-project/venv/bin/python neurons/miner.py --netuid 33 --wallet.name miner --wallet.hotkey default --wallet.path /home/$USERNAME/.bittensor/wallets --subtensor.network finney --axon.port 60000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Install service
sudo cp /tmp/readyai-miner.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable readyai-miner

echo ""
echo "Service installed! Commands:"
echo "  Start:   sudo systemctl start readyai-miner"
echo "  Stop:    sudo systemctl stop readyai-miner"
echo "  Status:  sudo systemctl status readyai-miner"
echo "  Logs:    sudo journalctl -u readyai-miner -f"
echo ""
