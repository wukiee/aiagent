import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions


def parseArguments():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true",
                        help="Enable verbose output")
    return parser.parse_args()


def setupClient():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Cant find GAPI key")

    return genai.Client(api_key=api_key)


def verbose(data):
    if data["metadata"] is None:
        raise RuntimeError("No usage metada found")
    print(f"User prompt: {data["user_prompt"]}")
    print(f"Prompt tokens: {data["metadata"].prompt_token_count}")
    print(f"Response tokens: {
          data["metadata"].thoughts_token_count}")


def main():
    args = parseArguments()
    client = setupClient()

    messages = [types.Content(
        role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
        ),
    )

    if args.verbose:
        verbose({
            "user_prompt": args.user_prompt,
            "metadata": response.usage_metadata
        })
    for function_call in response.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
    print(response.text)


if __name__ == "__main__":
    main()
