import os

from openai import OpenAI


def main():

    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is missing")

    print("OpenRouter API key is configured.")

    client = OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
        timeout=60.0,
        max_retries=1
    )

    response = client.chat.completions.create(
        model="openai/gpt-5.4-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an AI repository management assistant. "
                    "Respond concisely."
                )
            },
            {
                "role": "user",
                "content": (
                    "Explain your purpose as an AI repository "
                    "management assistant in one sentence."
                )
            }
        ],
        max_tokens=200
    )

    result = response.choices[0].message.content

    if not result or not result.strip():
        raise RuntimeError("The model returned an empty response")

    print("LLM API call successful.")
    print(f"Model: {response.model}")
    print(f"Response: {result}")

    if response.usage:
        print(f"Token usage: {response.usage.total_tokens}")


if __name__ == "__main__":
    main()
