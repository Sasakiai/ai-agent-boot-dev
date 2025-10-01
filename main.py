import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = sys.argv[1]
    verbose = "--verbose" in sys.argv

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    generate_content(client, messages, verbose)


def generate_content(client, messages, verbose):
    r = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
    )

    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {r.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {r.usage_metadata.candidates_token_count}")

    print(r.text)


if __name__ == "__main__":
    main()
