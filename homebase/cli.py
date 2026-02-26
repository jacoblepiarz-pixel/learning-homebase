"""
Command-line interface for the Learning Homebase.

Run with: python -m homebase.cli
"""

from homebase.tracker import load_roadmap, save_roadmap, add_project, show_progress


def main():
    roadmap = load_roadmap()
    save_roadmap(roadmap)  # Ensure file exists on first run

    while True:
        print("\n" + show_progress(roadmap))
        print("\n--- Commands ---")
        print("  [1] Mark a milestone complete")
        print("  [2] Add a project idea")
        print("  [3] View projects")
        print("  [q] Quit")

        choice = input("\nChoice: ").strip()

        if choice == "1":
            _mark_milestone(roadmap)
        elif choice == "2":
            _add_project(roadmap)
        elif choice == "3":
            _view_projects(roadmap)
        elif choice.lower() == "q":
            print("See you next time!")
            break


def _mark_milestone(roadmap: dict) -> None:
    """Interactive milestone completion."""
    tracks = list(roadmap["learning_tracks"].items())
    print("\nWhich track?")
    for i, (_, track) in enumerate(tracks):
        print(f"  [{i + 1}] {track['title']}")

    try:
        track_idx = int(input("Track: ").strip()) - 1
        track_id, track = tracks[track_idx]
    except (ValueError, IndexError):
        print("Invalid choice.")
        return

    incomplete = [(i, m) for i, m in enumerate(track["milestones"]) if not m["done"]]
    if not incomplete:
        print("All milestones complete in this track!")
        return

    print("\nWhich milestone did you complete?")
    for j, (i, m) in enumerate(incomplete):
        print(f"  [{j + 1}] {m['name']}")

    try:
        choice = int(input("Milestone: ").strip()) - 1
        idx, milestone = incomplete[choice]
    except (ValueError, IndexError):
        print("Invalid choice.")
        return

    milestone["done"] = True
    save_roadmap(roadmap)
    print(f"\nNice work! Marked '{milestone['name']}' as complete.")


def _add_project(roadmap: dict) -> None:
    """Add a new project interactively."""
    print("\nCategory:")
    print("  [1] Professional")
    print("  [2] Personal")
    cat_choice = input("Category: ").strip()
    category = "professional" if cat_choice == "1" else "personal"

    name = input("Project name: ").strip()
    description = input("Brief description: ").strip()

    if name:
        add_project(roadmap, category, name, description)
        print(f"\nAdded '{name}' to {category} projects!")


def _view_projects(roadmap: dict) -> None:
    """Display all projects."""
    for category in ("professional", "personal"):
        projects = roadmap["projects"][category]
        print(f"\n{category.title()} Projects:")
        if not projects:
            print("  (none yet)")
        for p in projects:
            print(f"  - {p['name']} ({p['status']})")
            print(f"    {p['description']}")


if __name__ == "__main__":
    main()
