import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions
from functions.call_function import call_function
from config import MAX_ITER


def main():
    """Function python ai agent."""
    print("Hello from python-ai-agent!")
    load_dotenv()

    input_args = sys.argv[1:]

    if not input_args:
        no_args()
    else:
        # print("ARGS", sys.argv)
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)

        args, user_options = args_and_options()

        user_prompt = " ".join(args)
        is_verbose = "--verbose" in user_options

        if is_verbose:
            print(f"User prompt: {user_prompt}")

        messages = [
            types.Content(
                role="user",
                parts=[types.Part(
                    text=user_prompt
                )]
            )
        ]

        iters = 0
        while True:
            iters += 1
            if iters > MAX_ITER:
                print(f"Maximum iterations ({MAX_ITER}) reached.")
                sys.exit(1)

            try:
                final_response = generate_content(client, messages, is_verbose)
                if final_response:
                    print("Final response:")
                    print(final_response)
                    break
            except Exception as e:
                print(f"Error in generate_content: {e}")


def generate_content(client, messages, is_verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    if is_verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)

    if not response.function_calls:
        return response.text

    function_responses = []
    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, is_verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("empty function call result")
        if is_verbose:
            print(
                f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")

    messages.append(types.Content(role="user", parts=function_responses))


def args_and_options():
    """Separate user args from user options"""

    args_options = sys.argv[1:]
    args = []
    options = []
    for arg in args_options:
        if arg.startswith("--") or arg.startswith("-"):
            options.append(arg)
        else:
            args.append(arg)
    return (args, options)


def no_args():
    """Print messages if user didn't put any arguments"""

    print("AI Code Assistant")
    print('\nUsage: python main.py "your prompt here"')
    print('Example: python main.py "How do I build a calculator app?"')
    sys.exit(1)


if __name__ == "__main__":
    main()
