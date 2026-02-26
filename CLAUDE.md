# Learning Homebase

A personal learning hub and AI tutor for learning Python, AI agents, and building real projects.

## Project Structure

```
learning-homebase/
  tutor/          - AI tutor agent (Anthropic SDK)
    agent.py      - Core tutor logic and multi-turn conversation
    cli.py        - Interactive command-line tutor interface
  homebase/       - Learning tracker and project management
    tracker.py    - Roadmap, milestones, and project tracking
    cli.py        - Interactive homebase dashboard
  data/           - Generated at runtime, stores learner profile and roadmap
  projects/       - Directory for hands-on project work
```

## Running

```bash
# Start a tutoring session
python -m tutor.cli

# Open the learning homebase dashboard
python -m homebase.cli
```

## Conventions

- Python 3.10+
- Use the Anthropic Python SDK for all AI interactions
- Keep code simple and well-commented - this is a learning project
- Store all persistent data as JSON in the `data/` directory
- The learner profile and roadmap are the source of truth for progress

## Dependencies

- `anthropic` - Anthropic Python SDK for Claude API access

## Environment

- Requires `ANTHROPIC_API_KEY` environment variable to be set for the tutor
