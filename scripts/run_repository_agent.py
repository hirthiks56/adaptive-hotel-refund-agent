import os
import frontmatter
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# load_dotenv()
# os.environ["OPENROUTER_API_KEY"]
api_key = os.environ["OPENROUTER_API_KEY"]

ROOT = Path(__file__).resolve().parents[1]

AGENT_PATH = (
    ROOT
    / ".github"
    / "agents"
    / "repository-manager.agent.md"
)

def load_agent(path):
    if not path.is_file():
        raise FileNotFoundError(f"There is no file at the path")

    agent = frontmatter.load(str(path))

    # return metadata, content
    for field in ["name","description"]:
        if not agent.metadata.get(field):
            raise ValueError(f"{field} does not exist, please check")
        
        if not agent.content.strip():
            raise ValueError("Content/instructions does not exist")

    return agent

def main():
    agent = load_agent(AGENT_PATH)
    print(f"Agent name: {agent['name']}")
    print(f"Description: {agent['description']}")
    print(f"Declared tools: {agent.metadata.get('tools', [])}")

    client = OpenAI(
        api_key=api_key,
        base_url= "https://openrouter.ai/api/v1",
        timeout=60.0,
        max_retries=1
    )
    task = os.environ.get(
            "AGENT_TASK",
            "Explain your responsibities"
            )
    response = client.chat.completions.create(
        model="openai/gpt-5.4-mini",
        max_completion_tokens=250,
        messages=[
            {
                "role":"system",
                "content" : agent.content + "\n\nNo repository tools are connected yet. "
                    "Do not claim to have inspected or modified files."
            },
            {
                "role": "user",
                "content" : task
            }
        ],
        max_tokens=500
    )

    result = response.choices[0].message.content

    if not result or not result.strip():
        raise RuntimeError("No response from the LLM ")
    
    print(f"\nModel: {response.model}")
    print(f"\nAgent response:\n{result}")


if __name__ == "__main__":
    main()