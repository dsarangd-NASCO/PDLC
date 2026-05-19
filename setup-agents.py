"""
One-time setup: creates the .github/agents/ and .github/prompts/ directories
and moves the agent/prompt files from the repo root into the correct locations
for GitHub Copilot CLI agent discovery in VS Code.

Run once from the repo root:
    python setup-agents.py
"""

import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).parent

AGENT_FILES = ["pdlc-triad.agent.md"]

PROMPT_FILES = [
    "pdlc-01-discover.prompt.md",
    "pdlc-02-plan.prompt.md",
    "pdlc-03-design.prompt.md",
    "pdlc-04-build.prompt.md",
    "pdlc-05-test.prompt.md",
    "pdlc-06-ship.prompt.md",
    "pdlc-07-run.prompt.md",
    "pdlc-08-evolve.prompt.md",
]

AGENTS_DIR = REPO_ROOT / ".github" / "agents"
PROMPTS_DIR = REPO_ROOT / ".github" / "prompts"


def main():
    print("Creating .github directory structure...")
    AGENTS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"  ✓ .github/agents/")
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"  ✓ .github/prompts/")

    print("\nMoving agent file(s) into .github/agents/...")
    for name in AGENT_FILES:
        src = REPO_ROOT / name
        dst = AGENTS_DIR / name
        if src.exists():
            shutil.move(str(src), str(dst))
            print(f"  ✓ .github/agents/{name}")
        else:
            print(f"  ⚠ Not found at repo root: {name} (already moved?)")

    print("\nMoving prompt files into .github/prompts/...")
    for name in PROMPT_FILES:
        src = REPO_ROOT / name
        dst = PROMPTS_DIR / name
        if src.exists():
            shutil.move(str(src), str(dst))
            print(f"  ✓ .github/prompts/{name}")
        else:
            print(f"  ⚠ Not found at repo root: {name} (already moved?)")

    print("\n✅ Setup complete.")
    print("   Reload VS Code (Ctrl+Shift+P → 'Developer: Reload Window') to pick up the new agents.")
    print("   Then open Copilot Chat and type '@' to see 'PDLC Triad' in the agent picker.")
    print("   Or type '/' to see the 8 phase prompt files as slash commands.")


if __name__ == "__main__":
    main()
