import argparse
import subprocess
import logging
import json
from pathlib import Path

logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

DEFAULT_TEMPLATES = {
    "python": [
        "src",
        "tests",
        "docs"
    ],
    "c": [
        "src",
        "include",
        "build"
    ],
    "cpp": [
        "src",
        "include",
        "build",
        "tests"
    ],
    "java": [
        "src",
        "lib",
        "bin",
        "resources",
        "tests"
    ],
    "javascript": [
        "src",
        "public",
        "tests"
    ],
    "typescript": [
        "src",
        "public",
        "tests"
    ],
    "react": [
        "src",
        "public",
        "src/components",
        "src/pages",
        "src/hooks",
        "src/assets",
        "src/styles"
    ],
    "node": [
        "src",
        "routes",
        "controllers",
        "models",
        "middleware",
        "config",
        "tests"
    ],
    "go": [
        "cmd",
        "internal",
        "pkg",
        "configs",
        "scripts",
        "tests"
    ],
    "rust": [
        "src",
        "tests",
        "examples"
    ],
    "csharp": [
        "src",
        "tests",
        "docs"
    ]
}

def load_template(config_path):
    if config_path:
        with open(config_path, 'r') as f:
            return json.load(f)
    return None

def init_project(args):
    base = Path(args.name)
    if base.exists():
        logger.error(f"Directory '{args.name}' exists.")
        return

    # Hierarchy: Custom JSON > Default Type
    template = load_template(args.config) if args.config else DEFAULT_TEMPLATES.get(args.type, DEFAULT_TEMPLATES["python"])
    
    base.mkdir()
    for item in template:
        (base / item).mkdir(parents=True, exist_ok=True)
            
    (base / "README.md").write_text(f"# {args.name}")
    
    try:
        subprocess.run(["git", "init"], cwd=args.name, check=True)
        logger.info(f"Project '{args.name}' created.")
    except subprocess.CalledProcessError:
        logger.error("Git init failed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    init = subparsers.add_parser("init")
    init.add_argument("name")
    init.add_argument("--type",choices=list(DEFAULT_TEMPLATES.keys()),default="python",help="Project template to use")
    init.add_argument("--config", help="Path to custom JSON config file")

    args = parser.parse_args()
    if args.command == "init":
        init_project(args)