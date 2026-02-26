"""
Command-line interface for the AI Tutor.

Run with: python -m tutor.cli
"""

from tutor.agent import create_tutor_session, load_profile, save_profile


def main():
    profile = load_profile()

    # First-time setup
    if not profile["name"]:
        print("=" * 50)
        print("  Welcome to your AI Coding Tutor!")
        print("=" * 50)
        print()
        name = input("What's your name? ")
        profile["name"] = name
        profile["level"] = "beginner_with_basics"
        profile["current_goals"] = [
            "Learn Python fundamentals",
            "Understand how AI agents work",
            "Build real projects",
        ]
        save_profile(profile)
        print(f"\nGreat to meet you, {name}! Let's start learning.\n")
    else:
        print(f"\nWelcome back, {profile['name']}!")
        print(f"Session #{profile['session_count'] + 1}")
        if profile["topics_covered"]:
            print(f"Topics covered so far: {', '.join(profile['topics_covered'])}")
        print()

    print("Type your questions or what you'd like to learn.")
    print("Type 'quit' to end the session.\n")

    chat = create_tutor_session()

    # Start with a greeting that sets context
    first_message = (
        f"Hi! I'm {profile['name']}. "
        f"I know some basics (variables, loops, functions). "
        f"This is session #{profile['session_count']}. "
    )
    if profile["session_count"] == 1:
        first_message += "I want to learn to build AI agents with Python. Where should we start?"
    else:
        first_message += "What should we work on today?"

    response = chat(first_message)
    print(f"Tutor: {response}\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nSession ended. See you next time!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "bye", "done"):
            response = chat("I'm done for today. Can you give me a quick session summary?")
            print(f"\nTutor: {response}\n")
            break

        response = chat(user_input)
        print(f"\nTutor: {response}\n")


if __name__ == "__main__":
    main()
