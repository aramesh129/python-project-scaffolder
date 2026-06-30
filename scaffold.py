import os
import argparse
import subprocess
from pathlib import Path

def create_project_structure(project_name):
    base = Path(project_name)
    structure = [base / "src", base / "tests", base / "docs"]

    for folder in structure:
        folder.mkdir(parents=True, exist_ok=True)
        if "src" in str(folder):
            (folder / "__init__.py").touch()

    (base / "README.md").write_text(f"# {project_name}\n\nInitialized by Scaffolder.")
    (base / ".gitignore").write_text("__pycache__/\n*.pyc\n.env\n")

    # The Git Step
    try:
        subprocess.run(["git", "init"], cwd=project_name, check=True)
        print(f"Project '{project_name}' created and git initialized.")
    except subprocess.CalledProcessError:
        print("Failed to initialize git. Make sure git is installed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("name", help="Name of the new project")
    args = parser.parse_args()
    create_project_structure(args.name)