import os
from dotenv import load_dotenv
from google import genai

def token_usage_metadata(response_metadata):
    response_tokens = response_metadata.candidates_token_count
    prompt_tokens = response_metadata.prompt_token_count
    return f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}"

def main():
    print("Hello from aiagent!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key = api_key)

    if not api_key:
        raise RuntimeError('Invalid API Key')

    response = client.models.generate_content(
        model = "gemma-4-31b-it",
        contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    )

    response_metadata = response.usage_metadata
    print(token_usage_metadata(response_metadata))
    print(f"Response:\n{response.text}")


if __name__ == "__main__":
    main()
