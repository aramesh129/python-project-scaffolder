import argparse
import subprocess
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_project_structure(project_name):
    base = Path(project_name)
    
    if base.exists():
        logger.error(f"Directory '{project_name}' already exists.")
        return 

    structure = [base / "src", base / "tests", base / "docs"]

    for folder in structure:
        folder.mkdir(parents=True, exist_ok=True)
        if "src" in str(folder):
            (folder / "__init__.py").touch()
            logger.info(f"Created package directory: {folder}")

    (base / "README.md").write_text(f"# {project_name}\n\nInitialized by Scaffolder.")
    (base / ".gitignore").write_text("__pycache__/\n*.pyc\n.env\n")
    logger.info("Created boilerplate files: README.md, .gitignore")

    try:
        subprocess.run(["git", "init"], cwd=project_name, check=True)
        logger.info(f"Successfully initialized git in {project_name}")
    except subprocess.CalledProcessError:
        logger.error("Failed to initialize git. Ensure git is installed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scaffold a new Python project.")
    parser.add_argument("name", help="The name of the project folder to create")
    
    args = parser.parse_args()
    create_project_structure(args.name)