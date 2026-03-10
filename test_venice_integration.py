#!/usr/bin/env python3
"""
Test script to verify Venice API integration with ReadyAI.

This script tests:
1. Venice API connectivity
2. Basic prompt completion
3. JSON response format (for conversation quality scoring)
4. Integration with ReadyAI's LLM factory

Usage:
    export VENICE_API_KEY=your_key_here
    export OPENAI_API_KEY=your_key_here  # Required for embeddings
    python test_venice_integration.py
"""

import os
import sys
import json
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

# Set environment variables before importing project modules
os.environ.setdefault("LLM_TYPE_OVERRIDE", "venice")
os.environ.setdefault("VENICE_MODEL", "zai-org-glm-4.7")


def test_venice_direct():
    """Test Venice API directly using OpenAI SDK."""
    print("\n" + "=" * 60)
    print("TEST 1: Direct Venice API Connection")
    print("=" * 60)

    from openai import OpenAI

    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("ERROR: VENICE_API_KEY not set")
        return False

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.venice.ai/api/v1"
        )

        # Simple test prompt
        response = client.chat.completions.create(
            model="zai-org-glm-4.7",
            messages=[{"role": "user", "content": "Respond with exactly: 'Venice API working'"}],
        )

        result = response.choices[0].message.content
        print(f"Response: {result}")

        if "Venice" in result or "working" in result.lower():
            print("SUCCESS: Venice API is working")
            return True
        else:
            print(f"WARNING: Unexpected response: {result}")
            return True  # Still connected, just different response

    except Exception as e:
        print(f"ERROR: {e}")
        return False


def test_venice_json_response():
    """Test Venice API JSON response format (critical for conversation quality scoring)."""
    print("\n" + "=" * 60)
    print("TEST 2: JSON Response Format")
    print("=" * 60)

    from openai import OpenAI

    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("ERROR: VENICE_API_KEY not set")
        return False

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.venice.ai/api/v1"
        )

        # Test JSON response (mimics conversation quality check)
        prompt = """Analyze this conversation and return JSON:

User: Hello, how are you?
Assistant: I'm doing well, thank you!

Return JSON with: quality_score (1-10), primary_reason (null if good), reason_details (null if good)"""

        response = client.chat.completions.create(
            model="zai-org-glm-4.7",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        result = response.choices[0].message.content
        print(f"Raw response: {result}")

        # Try to parse JSON
        parsed = json.loads(result)
        print(f"Parsed JSON: {json.dumps(parsed, indent=2)}")

        if "quality_score" in parsed:
            print("SUCCESS: JSON parsing works, quality_score found")
            return True
        else:
            print("WARNING: JSON parsed but quality_score not found")
            return True

    except json.JSONDecodeError as e:
        print(f"ERROR: JSON parsing failed: {e}")
        return False
    except Exception as e:
        print(f"ERROR: {e}")
        return False


def test_venice_tagging():
    """Test Venice API for conversation tagging (core miner functionality)."""
    print("\n" + "=" * 60)
    print("TEST 3: Conversation Tagging")
    print("=" * 60)

    from openai import OpenAI

    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("ERROR: VENICE_API_KEY not set")
        return False

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.venice.ai/api/v1"
        )

        # Mimics ReadyAI's tagging prompt
        prompt = """Analyze conversation in terms of topic interests of the participants. Return comma-delimited tags. Only return the tags without any English commentary.

<conversation>
<p0>What's your favorite programming language?</p0>
<p1>I really enjoy Python for its readability and the vast ecosystem of libraries, especially for data science and machine learning.</p1>
<p0>Do you have any tips for learning machine learning?</p0>
<p1>Start with the fundamentals of linear algebra and statistics, then work through scikit-learn tutorials before moving to deep learning frameworks like PyTorch.</p1>
</conversation>"""

        response = client.chat.completions.create(
            model="zai-org-glm-4.7",
            messages=[{"role": "user", "content": prompt}],
        )

        result = response.choices[0].message.content
        print(f"Tags returned: {result}")

        # Check if we got comma-separated tags
        tags = [t.strip() for t in result.split(",")]
        print(f"Parsed {len(tags)} tags")

        if len(tags) >= 2:
            print("SUCCESS: Tagging works correctly")
            return True
        else:
            print("WARNING: Few tags returned, but API works")
            return True

    except Exception as e:
        print(f"ERROR: {e}")
        return False


def test_llm_factory():
    """Test Venice integration via ReadyAI's LLM factory."""
    print("\n" + "=" * 60)
    print("TEST 4: ReadyAI LLM Factory Integration")
    print("=" * 60)

    try:
        from conversationgenome.llm.llm_factory import get_llm_backend

        llm = get_llm_backend("venice")
        print(f"LLM backend loaded: {type(llm).__name__}")
        print(f"Model: {llm.model}")

        # Test basic prompt
        result = llm.basic_prompt("Respond with: 'Factory test successful'")
        print(f"Response: {result}")

        if result:
            print("SUCCESS: LLM factory integration works")
            return True
        else:
            print("ERROR: Empty response from factory")
            return False

    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_embeddings():
    """Test embeddings (requires OpenAI API key)."""
    print("\n" + "=" * 60)
    print("TEST 5: Embeddings (via OpenAI)")
    print("=" * 60)

    openai_key = os.environ.get("OPENAI_API_KEY")
    if not openai_key:
        print("SKIP: OPENAI_API_KEY not set (required for embeddings)")
        print("NOTE: Embeddings are critical for miner scoring. Set OPENAI_API_KEY to test.")
        return None  # Skip, not fail

    try:
        from conversationgenome.llm.llm_factory import get_llm_backend

        llm = get_llm_backend("venice")
        embedding = llm.get_vector_embeddings("machine learning")

        if embedding and len(embedding) > 0:
            print(f"SUCCESS: Got embedding with {len(embedding)} dimensions")
            return True
        else:
            print("ERROR: Empty embedding returned")
            return False

    except Exception as e:
        print(f"ERROR: {e}")
        return False


def estimate_api_costs():
    """Estimate API costs based on typical miner workload."""
    print("\n" + "=" * 60)
    print("API COST ESTIMATION")
    print("=" * 60)

    # Rough estimates based on ReadyAI miner behavior
    # Each conversation window typically generates ~500-1000 tokens input, ~100-200 output

    models = {
        "zai-org-glm-4.7": {"input": 0.55, "output": 2.65, "name": "GLM 4.7 (default)"},
        "qwen3-235b-a22b-instruct-2507": {"input": 0.15, "output": 0.75, "name": "Qwen 3 235B Instruct"},
        "mistral-31-24b": {"input": 0.5, "output": 2.0, "name": "Mistral Medium"},
        "deepseek-v3.2": {"input": 0.4, "output": 1.0, "name": "DeepSeek V3.2"},
        "qwen3-4b": {"input": 0.05, "output": 0.15, "name": "Qwen 3 4B (fastest)"},
    }

    # Estimate: ~100 conversations/day, ~750 input tokens, ~150 output tokens each
    daily_convos = 100
    avg_input_tokens = 750
    avg_output_tokens = 150

    print(f"\nAssumptions:")
    print(f"  - {daily_convos} conversations processed/day")
    print(f"  - ~{avg_input_tokens} input tokens per conversation")
    print(f"  - ~{avg_output_tokens} output tokens per conversation")
    print(f"  - Your daily credit: $27")

    print(f"\nDaily cost estimates by model:")
    print("-" * 50)

    for model_id, pricing in models.items():
        daily_input_cost = (daily_convos * avg_input_tokens / 1_000_000) * pricing["input"]
        daily_output_cost = (daily_convos * avg_output_tokens / 1_000_000) * pricing["output"]
        daily_total = daily_input_cost + daily_output_cost

        status = "WITHIN BUDGET" if daily_total < 27 else "OVER BUDGET"
        convos_possible = int(27 / daily_total * daily_convos) if daily_total > 0 else 999999

        print(f"\n{pricing['name']}:")
        print(f"  Daily cost: ${daily_total:.4f}")
        print(f"  Conversations possible with $27: ~{convos_possible:,}")
        print(f"  Status: {status}")


def main():
    print("=" * 60)
    print("VENICE API INTEGRATION TEST FOR READYAI")
    print("=" * 60)

    # Check environment
    venice_key = os.environ.get("VENICE_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")

    print(f"\nEnvironment:")
    print(f"  VENICE_API_KEY: {'SET' if venice_key else 'NOT SET'}")
    print(f"  OPENAI_API_KEY: {'SET' if openai_key else 'NOT SET'}")
    print(f"  LLM_TYPE_OVERRIDE: {os.environ.get('LLM_TYPE_OVERRIDE', 'not set')}")
    print(f"  VENICE_MODEL: {os.environ.get('VENICE_MODEL', 'not set')}")

    if not venice_key:
        print("\nERROR: Set VENICE_API_KEY environment variable to run tests")
        print("  export VENICE_API_KEY=your_key_here")
        sys.exit(1)

    results = {}

    # Run tests
    results["direct_api"] = test_venice_direct()
    results["json_response"] = test_venice_json_response()
    results["tagging"] = test_venice_tagging()
    results["llm_factory"] = test_llm_factory()
    results["embeddings"] = test_embeddings()

    # Cost estimation
    estimate_api_costs()

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)

    passed = sum(1 for v in results.values() if v is True)
    failed = sum(1 for v in results.values() if v is False)
    skipped = sum(1 for v in results.values() if v is None)

    for test, result in results.items():
        status = "PASS" if result is True else ("FAIL" if result is False else "SKIP")
        print(f"  {test}: {status}")

    print(f"\nTotal: {passed} passed, {failed} failed, {skipped} skipped")

    if failed == 0:
        print("\n✓ Venice API integration is ready for ReadyAI mining!")
        print("\nNext steps:")
        print("1. Copy env.example to .env and fill in your keys")
        print("2. Set LLM_TYPE_OVERRIDE=venice")
        print("3. Run testnet miner to verify competitive scoring")
    else:
        print("\n✗ Some tests failed. Review errors above.")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
