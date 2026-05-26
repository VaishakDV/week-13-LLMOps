import os
from dotenv import load_dotenv
from cached_chat import CachedChat
from guardrails import check_input, check_relevance, validate_output

load_dotenv()

chat = CachedChat()

def process_message(user_message):
    is_valid, error = check_input(user_message)
    if not is_valid:
        print(f"[GUARDRAIL] Blocked: {error}")
        return error

    is_relevant = check_relevance(user_message)
    if not is_relevant:
        msg = "I specialise in Indian geography, culture, and history. Please ask me something related to India!"
        print("[GUARDRAIL] Off-topic message redirected")
        return msg

    response, cache_tokens = chat.chat(user_message)

    is_valid_output, error = validate_output(response)
    if not is_valid_output:
        print("[GUARDRAIL] Invalid output caught")
        return error

    if cache_tokens > 0:
        print(f"[CACHE] {cache_tokens} tokens served from cache")

    return response


def main():
    print("\n" + "="*50)
    print("     INDIA ASSISTANT — LLMOps Edition")
    print("="*50)
    print("With guardrails and prompt caching\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("\nGoodbye!")
            break

        response = process_message(user_input)
        print(f"\nAssistant: {response}\n")


if __name__ == "__main__":
    main()