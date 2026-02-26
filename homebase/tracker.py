"""
Learning Homebase Tracker - Organize your learning goals and projects.

This module manages your personal and professional learning roadmap,
tracking goals, projects, and milestones.
"""

import json
from datetime import date
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
ROADMAP_PATH = DATA_DIR / "roadmap.json"


def load_roadmap() -> dict:
    """Load the learning roadmap, or create a default one."""
    if ROADMAP_PATH.exists():
        return json.loads(ROADMAP_PATH.read_text())
    return _create_default_roadmap()


def save_roadmap(roadmap: dict) -> None:
    """Save the learning roadmap to disk."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    ROADMAP_PATH.write_text(json.dumps(roadmap, indent=2))


def _create_default_roadmap() -> dict:
    """Create a starter roadmap for a beginner learning Python and AI agents."""
    return {
        "created": str(date.today()),
        "last_updated": str(date.today()),
        "learning_tracks": {
            "python_fundamentals": {
                "title": "Python Fundamentals",
                "status": "in_progress",
                "milestones": [
                    {"name": "Data types and variables", "done": True},
                    {"name": "Control flow (if/else, loops)", "done": True},
                    {"name": "Functions and scope", "done": True},
                    {"name": "Data structures (lists, dicts, sets)", "done": False},
                    {"name": "File I/O and error handling", "done": False},
                    {"name": "Modules and packages", "done": False},
                    {"name": "Classes and OOP basics", "done": False},
                ],
            },
            "ai_and_agents": {
                "title": "AI Agents & Agentic Workflows",
                "status": "not_started",
                "milestones": [
                    {"name": "Understand API basics (HTTP, JSON)", "done": False},
                    {"name": "Make your first Claude API call", "done": False},
                    {"name": "Multi-turn conversations", "done": False},
                    {"name": "System prompts and prompt engineering", "done": False},
                    {"name": "Tool use / function calling", "done": False},
                    {"name": "Build a simple agent loop", "done": False},
                    {"name": "Agentic patterns (ReAct, planning, reflection)", "done": False},
                ],
            },
            "real_projects": {
                "title": "Building Real Projects",
                "status": "not_started",
                "milestones": [
                    {"name": "Set up a project with git", "done": False},
                    {"name": "Write and run tests", "done": False},
                    {"name": "Build a CLI tool", "done": False},
                    {"name": "Work with external APIs", "done": False},
                    {"name": "Deploy something others can use", "done": False},
                ],
            },
        },
        "projects": {
            "professional": [],
            "personal": [],
        },
    }


def add_project(roadmap: dict, category: str, name: str, description: str) -> None:
    """Add a new project to the roadmap.

    Args:
        roadmap: The roadmap dict.
        category: 'professional' or 'personal'.
        name: Short project name.
        description: What the project is about.
    """
    project = {
        "name": name,
        "description": description,
        "status": "idea",
        "created": str(date.today()),
        "tasks": [],
    }
    roadmap["projects"][category].append(project)
    roadmap["last_updated"] = str(date.today())
    save_roadmap(roadmap)


def show_progress(roadmap: dict) -> str:
    """Generate a text summary of learning progress."""
    lines = []
    lines.append("=" * 50)
    lines.append("  Your Learning Homebase")
    lines.append("=" * 50)

    for track_id, track in roadmap["learning_tracks"].items():
        milestones = track["milestones"]
        done = sum(1 for m in milestones if m["done"])
        total = len(milestones)
        bar = _progress_bar(done, total)
        lines.append(f"\n{track['title']} {bar} {done}/{total}")
        for m in milestones:
            check = "[x]" if m["done"] else "[ ]"
            lines.append(f"  {check} {m['name']}")

    for category in ("professional", "personal"):
        projects = roadmap["projects"][category]
        if projects:
            lines.append(f"\n{category.title()} Projects:")
            for p in projects:
                lines.append(f"  - {p['name']} ({p['status']}): {p['description']}")

    return "\n".join(lines)


def _progress_bar(done: int, total: int, width: int = 15) -> str:
    """Render a simple text progress bar."""
    if total == 0:
        return "[" + " " * width + "]"
    filled = int(width * done / total)
    return "[" + "#" * filled + "." * (width - filled) + "]"
