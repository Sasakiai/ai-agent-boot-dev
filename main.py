import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from config import AI_MODEL, AI_SYSTEM_PROMPT


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    verbose = "--verbose" in sys.argv
    args = []

    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        sys.exit(1)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}")

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    generate_content(client, messages, available_functions, verbose)


def generate_content(client, messages, available_functions, verbose):
    r = client.models.generate_content(
        model=AI_MODEL,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=AI_SYSTEM_PROMPT
        ),
    )

    if verbose:
        print(f"Prompt tokens: {r.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {r.usage_metadata.candidates_token_count}")

    if not r.function_calls:
        print("Response:")
        print(r.text)
        return

    fn_responses = []
    for fn in r.function_calls:
        fn_result = call_function(fn, verbose)

        if not fn_result.parts or not fn_result.parts[0].function_response:
            raise Exception("empty function call result")

        if verbose:
            print(f"-> {fn_result.parts[0].function_response.response}")

        fn_responses.append(fn_result.parts[0].function_response.response)

    if not fn_responses:
        raise Expection("no function responses generated")


if __name__ == "__main__":
    main()
