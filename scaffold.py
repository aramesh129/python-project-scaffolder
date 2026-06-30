import os
import argparse
import subprocess
from pathlib import Path

def create_project_structure(project_name):
    base = Path(project_name)
    
    if base.exists():
        print(f"Error: A directory named '{project_name}' already exists in this location.")
        return # Stop the script to prevent accidental overwriting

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
        print(f"Successfully scaffolded and git-initialized: {project_name}")
    except subprocess.CalledProcessError:
        print("Failed to initialize git. Make sure git is installed on your system.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scaffold a new Python project.")
    parser.add_argument("name", help="The name of the project folder to create")
    
    args = parser.parse_args()
    create_project_structure(args.name)