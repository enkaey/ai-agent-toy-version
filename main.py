import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from parse_args import args
from call_functions import available_functions, call_function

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
        config = types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions], temperature=0.7)
    )
    return response

def handle_response(response, messages):
            response_metadata = response.usage_metadata

            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(token_usage_metadata(response_metadata))

            function_results = []
            
            if response.function_calls:
                for function_call in response.function_calls:
                    function_call_result = call_function(function_call, args.verbose)
                    
                    if (
                        not function_call_result.parts
                        or not function_call_result.parts[0].function_response
                        or not function_call_result.parts[0].function_response.response
                    ):
                        raise RuntimeError(f"Empty function response for {function_call.name}")
                    
                    function_results.append(function_call_result.parts[0])
                    if args.verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
            else:
                print(f"Response:\n{response.text}")
                #Agent is done
                return True
            messages.append(types.Content(role="user", parts=function_results))
    

def main():
    print("Hello from aiagent!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key = api_key)

    if not api_key:
        raise RuntimeError('Invalid API Key')
    
    #Make the model remember the conversation
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    #Set a limit on loop iterations for the model-calling logic: 20
    for _ in range(20):
        response = generate_content(client, messages)
        #.candidates checks for response variation by the model
        #Append the .candidates[i].content to messages,
        #so we're able to remember
        if response.candidates:
             for candidate in response.candidates:
                  messages.append(candidate.content)
        if handle_response(response, messages):
              return
        continue
    sys.exit("You've reached the limit on the model calling logic")
        
            
if __name__ == "__main__":
    main()
