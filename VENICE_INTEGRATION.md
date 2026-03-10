# Venice AI Integration for ReadyAI (SN33) Mining

This guide explains how to use Venice AI as the LLM backend for ReadyAI mining on Bittensor Subnet 33.

## Overview

Venice AI provides an OpenAI-compatible API that accepts DIEM tokens for billing. If you hold DIEM tokens with daily inference credits, you can use those credits to power your ReadyAI miner instead of paying for OpenAI directly.

### Why Use Venice?

| Factor | OpenAI | Venice |
|--------|--------|--------|
| Cost | Pay per token | Use DIEM credits ($27/day) |
| Models | GPT-4o | GPT-5.2, Claude, Qwen, etc. |
| Privacy | Standard | Zero data retention |

## Quick Start

### 1. Test Venice API Connection

```bash
# Set your API keys
export VENICE_API_KEY=your_venice_key_here
export OPENAI_API_KEY=your_openai_key_here  # Still needed for embeddings

# Run integration test
python test_venice_integration.py
```

### 2. Configure Environment

```bash
# Copy the Venice template
cp .env.venice.template .env

# Edit .env and fill in:
# - VENICE_API_KEY
# - OPENAI_API_KEY (for embeddings)
```

### 3. Run Miner (Testnet First!)

```bash
# Install dependencies
pip install -r requirements.txt

# Start testnet miner
./testnet_start_miner.sh
```

## Configuration Options

### LLM Override

In your `.env` file:

```bash
export LLM_TYPE_OVERRIDE=venice
```

### Model Selection

Venice offers multiple models with different cost/performance tradeoffs:

| Model | Cost (per 1M tokens) | Best For |
|-------|---------------------|----------|
| `zai-org-glm-4.7` | $0.55 in / $2.65 out | General intelligence (default) |
| `qwen3-235b-a22b-instruct-2507` | $0.15 in / $0.75 out | Fast, cost-effective |
| `deepseek-v3.2` | $0.40 in / $1.00 out | Reasoning tasks |
| `qwen3-4b` | $0.05 in / $0.15 out | Maximum throughput |

Set your model:
```bash
export VENICE_MODEL=zai-org-glm-4.7
```

### API Cost Estimation

With $27/day Venice credits and typical miner workload (~100 conversations/day):

- **GLM 4.7**: ~$0.02/day = ~1,350 days of coverage
- **Qwen 3 235B Instruct**: ~$0.008/day = ~3,375 days of coverage

Your credits are more than sufficient for mining operations.

## Important Notes

### Embeddings Requirement

Venice does not provide embedding models. You **must** set `OPENAI_API_KEY` for embeddings, which are critical for miner scoring.

```bash
export OPENAI_API_KEY=sk-your-openai-key
```

OpenAI embedding costs are minimal (~$0.13 per 1M tokens).

### Model Quality Consideration

Miner rewards depend on tagging quality. If Venice models produce lower-quality tags than GPT-4o, your earnings may be affected. The test script includes quality comparison tests to help evaluate this.

### Testnet First

Always test on testnet before mainnet deployment:

```bash
export NETWORK=test
./testnet_start_miner.sh
```

## Files Modified

The Venice integration adds/modifies these files:

- `conversationgenome/llm/llm_venice.py` - Venice LLM adapter
- `conversationgenome/llm/llm_factory.py` - Factory updated for Venice
- `env.example` - Added Venice configuration
- `.env.venice.template` - Pre-configured Venice template
- `test_venice_integration.py` - Integration test suite

## Troubleshooting

### "VENICE_API_KEY environment variable not set"

```bash
export VENICE_API_KEY=your_key_here
```

### "OPENAI_API_KEY required for embeddings"

Venice doesn't have embedding models. You need an OpenAI key:
```bash
export OPENAI_API_KEY=sk-your-openai-key
```

### "Unsupported LLM_PROVIDER: venice"

Make sure you're using the updated codebase with Venice support.

### Low Miner Scores

Try a higher-quality model:
```bash
export VENICE_MODEL=zai-org-glm-4.7  # Most intelligent
```

## Economic Analysis

### Your Position
- DIEM holdings: $27/day inference credits
- Baseline value: ~$810/month guaranteed inference

### Mining Potential (Rough Estimate)
- SN33 miners: ~$100-300/month (highly variable)
- Setup cost: ~$50-200 TAO registration
- Operating cost: ~$10-30/month VPS

### Key Insight
Your DIEM credits regenerate daily. Mining uses the credits without depleting your DIEM holdings. If mining is profitable, you earn TAO on top of your existing DIEM value.

## Next Steps

1. Run `python test_venice_integration.py` to verify setup
2. Deploy on testnet for 1 week to measure performance
3. Compare earnings vs costs before mainnet
4. Monitor weekly for optimal results

## Support

- ReadyAI Discord: [Join](https://discord.gg/readyai)
- Venice Docs: https://docs.venice.ai
- Bittensor Docs: https://docs.bittensor.com
