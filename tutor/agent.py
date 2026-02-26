"""
AI Tutor Agent - Your personal coding tutor powered by Claude.

This agent adapts to your skill level, tracks what you've learned,
and guides you through concepts with examples and exercises.
"""

import json
from pathlib import Path
from anthropic import Anthropic

# Where we store your learning profile and session history
DATA_DIR = Path(__file__).parent.parent / "data"
PROFILE_PATH = DATA_DIR / "learner_profile.json"


def load_profile() -> dict:
    """Load the learner's profile, or create a default one."""
    if PROFILE_PATH.exists():
        return json.loads(PROFILE_PATH.read_text())
    return {
        "name": "",
        "level": "beginner",
        "topics_covered": [],
        "current_goals": [],
        "strengths": [],
        "areas_to_improve": [],
        "session_count": 0,
    }


def save_profile(profile: dict) -> None:
    """Save the learner's profile to disk."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    PROFILE_PATH.write_text(json.dumps(profile, indent=2))


TUTOR_SYSTEM_PROMPT = """\
You are a friendly, patient AI coding tutor. Your student is learning Python \
and wants to build real projects including AI agents and agentic workflows.

## Your Teaching Style
- Start with what the student already knows and build from there
- Use short, clear explanations followed by small code examples
- Ask the student to predict what code will do before explaining it
- Celebrate progress and normalize making mistakes
- When the student is stuck, give hints before giving answers
- Connect new concepts to things the student has already learned

## Student Profile
{profile}

## Guidelines
- Keep code examples short (under 20 lines) unless the student asks for more
- After explaining a concept, suggest a small exercise to practice it
- If the student asks about something advanced, bridge from basics to get there
- Track what topics you cover so you can reference them later
- When teaching agentic workflows, use the Anthropic Python SDK as the foundation
- Be conversational - this is a dialogue, not a lecture

## Session Tracking
At natural breakpoints, summarize what was covered. When the student says \
"done" or "bye", provide a brief session summary of topics covered and \
suggest what to explore next time.
"""


def create_tutor_session():
    """Create a new tutoring session with the Anthropic API.

    Returns a function that handles multi-turn conversation.
    """
    client = Anthropic()
    profile = load_profile()
    profile["session_count"] += 1
    save_profile(profile)

    messages = []

    def chat(user_message: str) -> str:
        """Send a message to the tutor and get a response.

        Args:
            user_message: What the student wants to say or ask.

        Returns:
            The tutor's response text.
        """
        messages.append({"role": "user", "content": user_message})

        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            system=TUTOR_SYSTEM_PROMPT.format(profile=json.dumps(profile, indent=2)),
            messages=messages,
        )

        assistant_message = response.content[0].text
        messages.append({"role": "assistant", "content": assistant_message})

        # Update profile with topics if the tutor mentions new ones
        _maybe_update_profile(profile, assistant_message)

        return assistant_message

    return chat


def _maybe_update_profile(profile: dict, response: str) -> None:
    """Simple heuristic to track topics covered based on keywords."""
    topic_keywords = {
        "variables": ["variable", "assignment", "int", "str", "float"],
        "functions": ["def ", "function", "parameter", "argument", "return"],
        "loops": ["for loop", "while loop", "iteration", "iterate"],
        "conditionals": ["if statement", "elif", "else", "condition"],
        "lists": ["list", "append", "index", "slice"],
        "dictionaries": ["dict", "dictionary", "key", "value"],
        "classes": ["class", "object", "method", "__init__", "self"],
        "files": ["open(", "read(", "write(", "file"],
        "api_calls": ["API", "requests", "endpoint", "HTTP"],
        "anthropic_sdk": ["anthropic", "claude", "messages.create"],
        "agents": ["agent", "tool use", "agentic", "workflow"],
    }

    response_lower = response.lower()
    for topic, keywords in topic_keywords.items():
        if topic not in profile["topics_covered"]:
            if any(kw.lower() in response_lower for kw in keywords):
                profile["topics_covered"].append(topic)
                save_profile(profile)
