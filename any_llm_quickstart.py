"""Run a catalog lookup and chat requests via any-llm."""

import os
import sys

from any_llm import AnyLLM


def main() -> None:
    api_key = os.getenv("THEROUTER_API_KEY")
    if not api_key:
        raise SystemExit("Set THEROUTER_API_KEY before running this example.")

    model = sys.argv[1] if len(sys.argv) > 1 else "openai/gpt-4o-mini"
    client = AnyLLM.create_openai_compatible(
        name="therouter",
        api_base="https://api.therouter.ai/v1",
        api_key=api_key,
    )

    models = client.list_models()
    if not any(entry.id == model for entry in models):
        raise SystemExit(f"Choose a model ID from the authenticated catalog: {model} is absent.")

    response = client.completion(
        model=model,
        messages=[{"role": "user", "content": "Reply with the word pong."}],
        max_tokens=16,
    )
    print(f"Completion: {response.choices[0].message.content}")

    print("Stream: ", end="", flush=True)
    for chunk in client.completion(
        model=model,
        messages=[{"role": "user", "content": "Reply with exactly three words: one two three."}],
        max_tokens=16,
        stream=True,
    ):
        if chunk.choices:
            print(chunk.choices[0].delta.content or "", end="", flush=True)
    print()


if __name__ == "__main__":
    main()
