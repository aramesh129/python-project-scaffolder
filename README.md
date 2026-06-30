# Scaffolder

A CLI tool to automate the creation of project folder structures. Stop manually setting up directories.

---

## Features

* **Automated Scaffolding**: Rapidly generate folder structures.
* **Template Support**: Use built in defaults (`python`, `c`) or provide custom JSON configurations.
* **Git Integration**: Automatically initializes a Git repository inside your new project folder.
* **Error Handling**: Prevents accidental overwriting of existing directories.

---

## Usage

### Prerequisites
* Python 3.x
* Git installed and configured

### Commands

**1. Create a default project:**
```bash
python scaffold.py init MyProject

Creates a Python project with the default structure:

```text
MyProject/
├── src/
├── tests/
├── docs/
├── README.md
├── .gitignore
└── .git/
```

---

### Create a project using the C template

```bash
python scaffold.py init MyCProject --type c
```

---

### Create a project using a custom template

Create a JSON configuration file:

```json
[
  "app",
  "assets",
  "config",
  "scripts"
]
```

Then initialize the project:

```bash
python scaffold.py init MyCustomProject --config my_template.json
```

---

## How It Works

When you run the `init` command, Scaffolder performs the following steps:

1. Validates that the target project directory does not already exist.
2. Loads either a built in template or your custom JSON configuration.
3. Creates the requested directory structure.
4. Generates common starter files such as:
   - `README.md`
   - `.gitignore`
5. Initializes a Git repository inside the new project directory.
   
---
