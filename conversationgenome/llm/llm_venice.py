from typing import List

from openai import OpenAI

from conversationgenome.ConfigLib import c
from conversationgenome.llm.LlmLib import LlmLib, model_override


class LlmVenice(LlmLib):
    """
    Venice AI LLM backend using OpenAI-compatible API.

    Venice API is OpenAI-compatible, so we use the OpenAI SDK with a custom base_url.
    This allows using Venice's models (including GPT-5.2, Claude, Qwen, etc.)
    while leveraging DIEM token credits.

    Note on Embeddings:
    - Venice provides embeddings via text-embedding-bge-m3 (1024 dimensions)
    - ReadyAI validators use OpenAI text-embedding-3-large (1536 dimensions)
    - MINERS don't need embeddings (generateEmbeddings=False in miner code)
    - If you're running a VALIDATOR, you need OPENAI_API_KEY for compatible embeddings
    """

    def __init__(self):
        api_key = c.get('env', "VENICE_API_KEY")
        if not api_key:
            raise ValueError("VENICE_API_KEY environment variable not set. Please set it in the .env file or as an environment variable.")

        # Venice API is OpenAI-compatible at this endpoint
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.venice.ai/api/v1"
        )

        # Default to GLM 4.7 - marked as "default" and "most_intelligent" by Venice
        # Good balance of capability and cost ($0.55/M input, $2.65/M output)
        self.model = c.get('env', "VENICE_MODEL") or "zai-org-glm-4.7"

        # Venice's embedding model (1024 dimensions)
        # Note: Not compatible with validator's OpenAI embeddings (1536 dimensions)
        # but miners don't need embeddings anyway
        self.embedding_model = "text-embedding-bge-m3"


    ###############################################################################################
    ################################## Abstract methods override ##################################
    ###############################################################################################
    def basic_prompt(self, prompt: str, response_format: str = "text") -> str|None:
        try:
            # Build request kwargs - Venice doesn't accept null response_format
            kwargs = {
                "model": self.model,
                "messages": [{"role": "user", "content": prompt}],
            }
            if response_format == "json":
                kwargs["response_format"] = {"type": "json_object"}

            response = self.client.chat.completions.create(**kwargs)
            return response.choices[0].message.content or ""
        except Exception as e:
            print(f"Venice Completion Error: {e}")
            return None

    def get_vector_embeddings(self, tag: str, dimensions=1536) -> List[float]|None:
        """
        Get embeddings using Venice's text-embedding-bge-m3 model.

        NOTE: Venice embeddings are 1024 dimensions, not the 1536 that validators use.
        This is fine for MINERS (they don't generate embeddings).
        If you're running a VALIDATOR, you need OpenAI for compatible embeddings.
        """
        tag = tag.replace("\n", " ")
        try:
            response = self.client.embeddings.create(
                input=tag,
                model=self.embedding_model,
            )
            embedding = response.data[0].embedding

            # Warn if dimensions mismatch (validators need 1536)
            if dimensions != 1024:
                print(f"Warning: Venice embeddings are 1024 dimensions, requested {dimensions}. "
                      f"This is fine for miners but incompatible for validators.")

            return embedding
        except Exception as e:
            print(f"Venice Embedding Error: {e}")
            return None


    ###############################################################################################
    ################################## Concrete methods override ##################################
    ###############################################################################################
    @model_override('qwen3-4b')  # Use fast model for quality validation
    def validate_conversation_quality(self, conversation):
        return super().validate_conversation_quality(conversation)
