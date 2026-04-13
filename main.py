import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from parse_args import args
from call_functions import available_functions

def token_usage_metadata(response_metadata):
    response_tokens = response_metadata.candidates_token_count
    prompt_tokens = response_metadata.prompt_token_count
    return f"Prompt tokens: {prompt_tokens}\nResponse tokens: {response_tokens}"

def generate_content(client, messages):
    system_prompt = """You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Write or overwrite files
- Execute Python files with optional arguments

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons."""
    response = client.models.generate_content(
        model = args.model,
        contents = messages,
        config = types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])
    )
    return response

def main():
    print("Hello from aiagent!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key = api_key)

    if not api_key:
        raise RuntimeError('Invalid API Key')
    
    #Make the model remember the conversation
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = generate_content(client, messages)

    response_metadata = response.usage_metadata

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(token_usage_metadata(response_metadata))
    print(f"Response:\n{response.text}")
    
    if response.function_calls:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")


if __name__ == "__main__":
    main()
