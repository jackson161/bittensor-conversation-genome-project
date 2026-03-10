# ReadyAI Miner VPS Deployment

## Quick Start

### 1. Get a VPS

Recommended providers (Ubuntu 22.04, 8GB RAM, 20GB disk):

| Provider | Price | Link |
|----------|-------|------|
| Hetzner | ~€4/mo | https://www.hetzner.com/cloud |
| Vultr | ~$6/mo | https://www.vultr.com |
| DigitalOcean | ~$6/mo | https://www.digitalocean.com |
| Linode | ~$5/mo | https://www.linode.com |

### 2. Upload Files to VPS

From your local machine:

```bash
# Upload deployment scripts
scp -r ~/Documents/readyai-test/vps-deploy/* user@YOUR_VPS_IP:~/

# Upload your wallet (IMPORTANT!)
scp -r ~/.bittensor/wallets/miner user@YOUR_VPS_IP:~/.bittensor/wallets/
```

### 3. SSH into VPS and Run Setup

```bash
ssh user@YOUR_VPS_IP

# Make scripts executable
chmod +x setup.sh start-miner.sh install-service.sh

# Run setup
./setup.sh
```

### 4. Configure Environment

```bash
cd ~/readyai-miner/bittensor-conversation-genome-project

# Edit .env with your Venice API key
nano .env
```

Set your Venice API key:
```
export VENICE_API_KEY=VENICE-INFERENCE-KEY-LMDw2kIXqw9tevyBcGpoSiAw9VWJVvhxT4DxH4tMpV
```

### 5. Test the Miner

```bash
./start-miner.sh
```

Watch for:
- "Serving axon on port 60000"
- No connection errors

Press Ctrl+C to stop after confirming it works.

### 6. Install as System Service (24/7 Running)

```bash
./install-service.sh "YOUR_VENICE_API_KEY"

# Start the service
sudo systemctl start readyai-miner

# Check status
sudo systemctl status readyai-miner

# View logs
sudo journalctl -u readyai-miner -f
```

## Wallet Info

Your wallet is already registered on SN33 mainnet:
- **UID**: 225
- **Coldkey**: `5DhBeaAXiYP3C98hm6eUrQEMzuAdoS8skBfR5HNpRqZU9bY5`
- **Balance**: ~0.0685 TAO

**BACKUP YOUR WALLET SEED PHRASES!**

## Monitoring Commands

```bash
# Check miner status
sudo systemctl status readyai-miner

# View live logs
sudo journalctl -u readyai-miner -f

# Check wallet/earnings (from venv)
cd ~/readyai-miner/bittensor-conversation-genome-project
source venv/bin/activate
btcli wallet overview --wallet-name miner --network finney

# Check if axon is reachable
curl -s ifconfig.me  # Get your VPS IP
# Then test: curl http://YOUR_VPS_IP:60000
```

## Firewall Setup

Make sure port 60000 is open:

```bash
sudo ufw allow 60000/tcp
sudo ufw allow 22/tcp
sudo ufw enable
```

## Troubleshooting

**Miner won't start:**
```bash
# Check logs for errors
sudo journalctl -u readyai-miner --no-pager | tail -50

# Try manual start
cd ~/readyai-miner/bittensor-conversation-genome-project
source .env && source venv/bin/activate
python neurons/miner.py --netuid 33 --wallet.name miner --wallet.hotkey default --subtensor.network finney --axon.port 60000
```

**Wallet not found:**
```bash
# Verify wallet exists
ls ~/.bittensor/wallets/miner/

# Should show: coldkey, coldkeypub.txt, hotkeys/
```

**Connection errors:**
```bash
# Test Bittensor connection
source venv/bin/activate
python -c "import bittensor as bt; s = bt.Subtensor(network='finney'); print(s.chain_endpoint)"
```

## Venice API

Your Venice API key provides $27/day in inference credits.
Model: `claude-opus-45` (Claude Opus 4.5)

To check Venice API status:
```bash
curl -H "Authorization: Bearer YOUR_VENICE_KEY" https://api.venice.ai/api/v1/models
```
