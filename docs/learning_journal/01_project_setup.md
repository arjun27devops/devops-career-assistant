# Session 01 - Project Setup & GitHub Integration

**Project:** DevOps Career Assistant

**Date:** 2026-06-30

**Duration:** ~1 Hour

**Status:** ✅ Completed

---

# Objective

The goal of this session was to set up a professional development environment for the **DevOps Career Assistant** project and connect it with GitHub using SSH authentication.

---

# What We Accomplished

* Created the project directory
* Initialized Git
* Created a professional project structure
* Created a Python virtual environment
* Installed required Python packages
* Created `.gitignore`
* Created `README.md`
* Configured GitHub repository
* Generated SSH key
* Connected GitHub using SSH
* Made the first Git commit
* Successfully pushed the project to GitHub

---

# Environment

| Component | Version             |
| --------- | ------------------- |
| OS        | Ubuntu 24.04.4 LTS  |
| Git       | 2.43.0              |
| Docker    | 29.6.0              |
| Python    | (Installed)         |
| GitHub    | Connected using SSH |

---

# Project Structure

```text
ai-job-agent/
├── data/
├── docs/
├── logs/
├── src/
│   ├── config.py
│   ├── filter.py
│   ├── job_search.py
│   ├── main.py
│   └── notifier.py
├── tests/
├── README.md
├── requirements.txt
├── .gitignore
└── .env.example
```

---

# Commands Used

## Create Project

```bash
mkdir ai-job-agent
cd ai-job-agent
```

**Purpose**

Creates a new project directory and enters it.

---

## Initialize Git

```bash
git init
```

**Purpose**

Creates a new Git repository.

---

## Create Project Structure

```bash
mkdir src data docs logs tests

touch README.md
touch requirements.txt
touch .gitignore
touch .env.example

touch src/main.py
touch src/config.py
touch src/job_search.py
touch src/filter.py
touch src/notifier.py
```

**Purpose**

Creates a professional project layout.

---

## Display Folder Structure

```bash
tree
```

**Purpose**

Displays the directory structure.

---

## Create Python Virtual Environment

```bash
python3 -m venv .venv
```

**Purpose**

Creates an isolated Python environment for this project.

---

## Activate Virtual Environment

```bash
source .venv/bin/activate
```

**Purpose**

Activates the virtual environment.

The prompt changes to:

```text
(.venv)
```

---

## Install Python Packages

```bash
pip install requests pandas python-dotenv
```

### requests

Used to communicate with APIs and download data.

### pandas

Used for data analysis and saving data into CSV files.

### python-dotenv

Loads configuration values from a `.env` file, keeping secrets such as API keys out of the source code.

---

## Save Installed Packages

```bash
pip freeze > requirements.txt
```

**Purpose**

Stores all installed package versions.

To recreate the environment later:

```bash
pip install -r requirements.txt
```

---

## Configure Git Identity

```bash
git config --global user.name "Arjun Mallikarjun"

git config --global user.email "YOUR_GITHUB_EMAIL"
```

**Purpose**

Associates commits with your identity.

---

## Generate SSH Key

```bash
ssh-keygen -t ed25519 -C "YOUR_GITHUB_EMAIL"
```

**Purpose**

Creates a secure SSH key pair for GitHub authentication.

---

## Start SSH Agent

```bash
eval "$(ssh-agent -s)"
```

**Purpose**

Starts the SSH agent to manage your private keys.

---

## Add SSH Key

```bash
ssh-add ~/.ssh/id_ed25519
```

**Purpose**

Loads your private key into the SSH agent.

---

## Display Public Key

```bash
cat ~/.ssh/id_ed25519.pub
```

**Purpose**

Shows the public key so it can be added to GitHub.

---

## Test GitHub Authentication

```bash
ssh -T git@github.com
```

Expected output:

```text
Hi arjun27devops!
You've successfully authenticated...
```

**Purpose**

Verifies that GitHub SSH authentication is working.

---

## Change Remote to SSH

```bash
git remote set-url origin git@github.com:arjun27devops/devops-career-assistant.git
```

**Purpose**

Switches the Git remote from HTTPS to SSH.

---

## Stage Files

```bash
git add .
```

**Purpose**

Stages all changes for the next commit.

---

## Commit

```bash
git commit -m "Initial project structure"
```

**Purpose**

Creates the first snapshot of the project.

---

## Push to GitHub

```bash
git push -u origin main
```

**Purpose**

Uploads the local repository to GitHub.

The `-u` option sets the upstream branch, allowing future pushes with:

```bash
git push
```

---

# New Concepts Learned

* Git Repository
* GitHub Repository
* Commit
* Push
* Remote Repository
* SSH Authentication
* Python Virtual Environment
* Package Management
* Project Structure
* `requirements.txt`
* `.gitignore`

---

# Real-World Use Cases

These practices are used in almost every professional software development and DevOps team:

* Git tracks source code history.
* GitHub stores repositories and enables collaboration.
* Virtual environments isolate project dependencies.
* `requirements.txt` ensures consistent environments across machines.
* SSH provides secure authentication without repeatedly entering credentials.

---

# Challenges Faced

## 1. Incorrect Package Name

Entered:

```bash
pip install requests pandas pythin-dotenv
```

Correct command:

```bash
pip install requests pandas python-dotenv
```

---

## 2. Git Push Error

Error:

```text
error: src refspec main does not match any
```

**Cause**

No commits existed yet.

**Solution**

Create the initial commit before pushing.

---

## 3. GitHub Authentication

Initially used HTTPS.

Switched to SSH for a more secure and convenient authentication method.

---

# Interview Questions

### What is Git?

A distributed version control system used to track changes in source code.

---

### What is GitHub?

A cloud platform for hosting Git repositories and collaborating on software projects.

---

### What is a virtual environment?

An isolated Python environment that keeps project dependencies separate from the system Python and other projects.

---

### Why do we use `requirements.txt`?

To record the exact package versions required by a project so the environment can be recreated consistently.

---

### Why is SSH preferred over HTTPS for Git?

SSH provides secure authentication using key pairs and avoids repeated username/password or token prompts.

---

# Homework

* Install Visual Studio Code (if not already installed).
* Install the Python, Pylance, Docker, GitLens, and YAML extensions.
* Review Git basics (`status`, `add`, `commit`, `push`).

---

# Next Session

* Create a feature branch.
* Fetch DevOps job listings from a public source.
* Display job details.
* Save jobs to a CSV file.
* Commit changes using the feature branch workflow.

---

# Session Summary

Today's session established the development foundation for the DevOps Career Assistant project. We configured the environment, initialized version control, connected GitHub using SSH, and published the initial project to GitHub following professional development practices.
