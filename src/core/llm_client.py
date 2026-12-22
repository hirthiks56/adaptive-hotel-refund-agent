from openai import AsyncOpenAI,OpenAI, APIError
from time import perf_counter
from dataclasses import dataclass

from src.core.config import LLMConfig

@dataclass(frozen=True)
class LLMResponse:
    content:str
    requested_model: str
    response_model: str
    response_id: str
    input_tokens: int | None
    output_tokens: int | None
    total_tokens: int | None
    latency_ms: float

class LLMClient:
    def __init__(self,config:LLMConfig):
        self.config = config,
        self.client = OpenAI(
            api_key=config.api_key,
            base_url=config.base_url,
            max_retries=config.max_retries,
            timeout=config.timeout,
        )

    def generate(
            self,
            system_prompt : str,
            user_prompt :str
    ) -> LLMResponse :

        start_time = perf_counter()

        try:
            response = self.client.chat.completions.create(
                model = self.config.model,
                max_completion_tokens=self.config.max_tokens,
                messages=[
                    {
                        "role":"system",
                        "content":system_prompt
                    },
                    {
                        "role":"user",
                        "content":user_prompt
                    }
                ]

            )
        except APIError as error:
            raise RuntimeError(f"got an error {error.message}")

        if not response.choices:
            raise RuntimeError(f" ther is are no choices")

        choice = response.choices[0]
        content = choice.message.content

        if choice.finish_reason != "stop" or not content:
            raise RuntimeError(f" incomplete reponse")

        
        latency_ms = (perf_counter() - start_time )*1000

        usage = response.usage

        return LLMResponse(
            content=content,
            requested_model=self.config.model,
            response_model=response.model,
            response_id=response.id,
            input_tokens= (usage.prompt_tokens if usage else None),
            output_tokens= (usage.completion_tokens if usage else None),
            total_tokens=(usage.total_tokens if usage else None),
            latency_ms=latency_ms,
        )

    def close(self) ->None:
        self.client.close()