# ReadyAI Miner - Mainnet Deployment

## Prerequisites

1. **Real TAO** - You need TAO tokens for registration
   - Registration cost: ~0.1-1 TAO (varies by demand)
   - Buy TAO on exchanges: MEXC, KuCoin, Gate.io, etc.

2. **Your wallet is ready** (same wallet works for mainnet)
   - Coldkey: `5DhBeaAXiYP3C98hm6eUrQEMzuAdoS8skBfR5HNpRqZU9bY5`

## Step 1: Transfer TAO to Your Wallet

Send TAO to your coldkey address:
```
5DhBeaAXiYP3C98hm6eUrQEMzuAdoS8skBfR5HNpRqZU9bY5
```

Check balance:
```bash
btcli wallet balance --wallet.name miner --network finney
```

## Step 2: Register on SN33 Mainnet

```bash
btcli subnet register --netuid 33 --wallet.name miner --wallet.hotkey default --wallet.path ~/.bittensor/wallets --network finney
```

## Step 3: Start the Miner

```bash
cd ~/Documents/readyai-test
source .env
source venv/bin/activate

python neurons/miner.py \
  --netuid 33 \
  --wallet.name miner \
  --wallet.hotkey default \
  --wallet.path ~/.bittensor/wallets \
  --subtensor.network finney \
  --axon.port 60000
```

## Step 4: Run as Background Service (Recommended)

### Option A: Using screen
```bash
screen -S readyai-miner
cd ~/Documents/readyai-test
source .env && source venv/bin/activate
python neurons/miner.py \
  --netuid 33 \
  --wallet.name miner \
  --wallet.hotkey default \
  --wallet.path ~/.bittensor/wallets \
  --subtensor.network finney \
  --axon.port 60000

# Detach: Ctrl+A, then D
# Reattach: screen -r readyai-miner
```

### Option B: Using systemd (Linux servers)
```bash
sudo tee /etc/systemd/system/readyai-miner.service << 'EOF'
[Unit]
Description=ReadyAI Miner
After=network.target

[Service]
Type=simple
User=jackson
WorkingDirectory=/Users/jackson/Documents/readyai-test
Environment="VENICE_API_KEY=VENICE-INFERENCE-KEY-LMDw2kIXqw9tevyBcGpoSiAw9VWJVvhxT4DxH4tMpV"
Environment="LLM_TYPE_OVERRIDE=venice"
Environment="VENICE_MODEL=zai-org-glm-4.7"
ExecStart=/Users/jackson/Documents/readyai-test/venv/bin/python neurons/miner.py --netuid 33 --wallet.name miner --wallet.hotkey default --wallet.path /Users/jackson/.bittensor/wallets --subtensor.network finney --axon.port 60000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl enable readyai-miner
sudo systemctl start readyai-miner
sudo systemctl status readyai-miner
```

## Monitoring Commands

```bash
# Check if miner is running
ps aux | grep miner.py

# Check wallet & earnings
btcli wallet overview --wallet.name miner --network finney

# Check SN33 status
btcli subnet show --netuid 33 --network finney

# View logs
tail -f ~/.bittensor/miners/miner/default/netuid33/miner/events.log
```

## Important Notes

1. **Keep your miner running 24/7** - Downtime = missed rewards
2. **Venice API** - Your $27/day credits cover ~1,350 days of mining
3. **Earnings** - Vary based on tag quality and competition
4. **Port 60000** - Must be open/forwarded on your router

## Wallet Backup (SAVE THESE!)

```
Coldkey: lab jacket caught mushroom sock elevator host apart tool enable whale lend
Hotkey: gaze depend square public melody lecture mystery soup pill genius ignore matter
```

## Stop Testnet Miner First

Before starting mainnet, stop the testnet miner:
```bash
pkill -f "miner.py"
```
