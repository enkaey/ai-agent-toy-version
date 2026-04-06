import argparse

def check_model(model):
    #Make it case-insensitive
    model = model.lower()
    acceptable_choices = ["gemma-4-31b-it", "gemma-4-26b-a4b-it", "gemma-4-e4b-it"]
    
    if model not in acceptable_choices:
        raise argparse.ArgumentTypeError(f"{model} is an invalid model. Use the following: {', '.join(acceptable_choices)}")
    return model

parser = argparse.ArgumentParser(description="Test Gemma 4 Agent")

#Toggle between different Gemma 4 sizes
parser.add_argument("--model", type=check_model, default="gemma-4-31b-it", help="Select the specific Gemma 4 version.")

parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

#User Prompt (Not optional)
parser.add_argument("user_prompt", type=str, help="User prompt")

args = parser.parse_args()