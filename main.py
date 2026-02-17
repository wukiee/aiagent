import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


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

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate)

        if args.verbose:
            verbose({
                "user_prompt": args.user_prompt,
                "metadata": response.usage_metadata
            })
        if not response.function_calls:
            print(response.text)
            return

        functionResults = []
        for function_call in response.function_calls:
            functionCallResult = call_function(function_call, args.verbose)
            if functionCallResult.parts[0].function_response is None:
                raise Exception(f"No response on fucntion_response obj: {
                                function_call.name}")
            if functionCallResult.parts[0].function_response.response is None:
                raise Exception(f"No response from function: {
                                function_call.name}")
            functionResults.append(functionCallResult.parts[0])
            if args.verbose:
                print(
                    f"-> {functionCallResult.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=functionResults))
    print("Maximum iterations reached")
    exit(1)


if __name__ == "__main__":
    main()
