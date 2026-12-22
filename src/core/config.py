import os
from dataclasses import dataclass, field

def get_required_env(name:str)->str:
    obj = os.getenv(name)
    if not obj or obj.strip():
        raise RuntimeError(f"Environment value not set : {name}")
    return obj.strip()

@dataclass
class LLMConfig:
    api_key : str =field(repr=False)
    model : str
    timeout : float = 45.0
    base_url : str = "https://openrouter.ai/api/v1"
    max_retries : int = 2
    max_tokens : int = 1000

    @classmethod
    def from_env(cls) -> "LLMConfig":

        return cls(
            api_key=get_required_env("OPENROUTER_API_KEY"),
            model=get_required_env("LLM_MODEL")
        )