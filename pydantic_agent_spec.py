from pathlib import Path

from pydantic_ai import Agent
from pydantic_ai.usage import UsageLimits


def main() -> None:
    spec = Path(__file__).with_name("pydantic_agent.yaml")
    agent = Agent.from_file(spec)
    result = agent.run_sync(
        "Reply with the two letters OK and no punctuation.",
        usage_limits=UsageLimits(request_limit=1),
    )
    print(result.output)


if __name__ == "__main__":
    main()
