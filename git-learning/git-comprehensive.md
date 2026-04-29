# Git Basics — A Complete Guide for Beginners 🚀

So you've heard about Git but have no idea where to start. That's completely fine — everyone starts there. This guide walks you through everything from "what is Git" to making your first real open source contribution, with actual commands you can copy and run.

---

## Table of Contents

1. [What is Git (and why should you care)?](#1-what-is-git)
2. [Installing Git](#2-installing-git)
3. [First-Time Setup](#3-first-time-setup)
4. [Core Concepts You Must Understand](#4-core-concepts)
5. [Essential Commands](#5-essential-commands)
6. [Your First Workflow](#6-your-first-workflow)
7. [Working with Branches](#7-working-with-branches)
8. [Collaborating on GitHub](#8-collaborating-on-github)
9. [Undoing Mistakes](#9-undoing-mistakes)
10. [Good Commit Message Habits](#10-good-commit-messages)
11. [Quick Reference Cheatsheet](#11-cheatsheet)

---

## 1. What is Git?

Git is a **version control system** — it tracks every change you make to your code over time. Think of it like a detailed save history where you can:

- See exactly what changed, when, and who changed it
- Go back to any previous version of your code
- Work on new features without breaking the working version
- Collaborate with other developers without overwriting each other's work

**Git** is the tool you run locally on your computer. **GitHub** is a website where you host your Git repositories online and collaborate with others. They're related but not the same thing.

---

## 2. Installing Git

**Windows:**
Download from [git-scm.com/download/win](https://git-scm.com/download/win) and run the installer. Use all default settings.

**macOS:**
```bash
xcode-select --install
```
Or install via Homebrew: `brew install git`

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install git
```

**Verify the installation:**
```bash
git --version
# Output: git version 2.x.x
```

---

## 3. First-Time Setup

Before you use Git, tell it your name and email. This gets attached to every commit you make:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Set your default editor (optional, but helpful):
```bash
git config --global core.editor "code --wait"   # VS Code
git config --global core.editor "nano"           # Nano (simpler)
```

View your config anytime:
```bash
git config --list
```

---

## 4. Core Concepts

Before jumping into commands, understand these four ideas — they explain why Git works the way it does.

### Repository (Repo)
A folder that Git is tracking. It contains your project files plus a hidden `.git` folder where Git stores all the history.

### Commit
A snapshot of your project at a specific point in time. Every commit has a unique ID (called a hash) and a message you write to describe what changed.

### Branch
An independent line of development. The default branch is called `main`. When you want to add a feature or fix a bug, you create a new branch so your changes don't affect the main code until you're ready.

```
main ──●──●──●──────────────●  (stable)
              \            /
feature        ●──●──●──●     (your work)
```

### Staging Area
A middle step between editing files and committing them. You first "stage" files with `git add`, then "commit" the staged changes. This lets you choose exactly which changes to include in each commit.

```
Working Directory  →  Staging Area  →  Repository
   (edit files)       (git add)        (git commit)
```

---

## 5. Essential Commands

### Starting Out

```bash
# Create a new repo in the current folder
git init

# Download an existing repo from GitHub
git clone https://github.com/username/repo-name.git

# Clone into a specific folder name
git clone https://github.com/username/repo-name.git my-folder
```

### Checking State

```bash
# See which files changed, staged, or untracked
git status

# See the full commit history
git log

# See a compact one-line version
git log --oneline

# See what exactly changed in your files (unstaged)
git diff

# See what's staged and ready to commit
git diff --staged
```

### Staging and Committing

```bash
# Stage a specific file
git add filename.py

# Stage all changed files
git add .

# Stage parts of a file interactively
git add -p filename.py

# Commit staged changes with a message
git commit -m "fix: handle edge case in fibonacci for n=0"

# Stage all tracked files and commit in one step
git commit -am "update README"
```

### Pushing and Pulling

```bash
# Push your commits to GitHub
git push origin branch-name

# Pull latest changes from GitHub
git pull origin main

# Fetch changes without merging
git fetch origin
```

### Viewing History

```bash
# Full log with details
git log

# Compact one-liner per commit
git log --oneline

# See changes introduced by each commit
git log -p

# See only the last 5 commits
git log -5 --oneline
```

---

## 6. Your First Workflow

Here's the exact sequence you'll follow when contributing to an open source project:

### Step 1 — Fork the repo
Go to the project on GitHub and click **Fork** (top right). This creates your personal copy under your account.

### Step 2 — Clone your fork
```bash
git clone https://github.com/YOUR_USERNAME/repo-name.git
cd repo-name
```

### Step 3 — Add the original repo as "upstream" (important!)
```bash
git remote add upstream https://github.com/ORIGINAL_OWNER/repo-name.git
```
This lets you pull in updates from the original repo later.

### Step 4 — Create a branch for your work
```bash
git checkout -b fix/palindrome-spaces
```
Never work directly on `main`. Always use a separate branch.

### Step 5 — Make your changes
Edit the files, write your code, test it.

### Step 6 — Stage and commit
```bash
git add .
git commit -m "fix: strip spaces in palindrome check (closes #28)"
```

### Step 7 — Push your branch
```bash
git push origin fix/palindrome-spaces
```

### Step 8 — Open a Pull Request
Go to your fork on GitHub. You'll see a **"Compare & pull request"** button. Click it, write a clear description, and submit.

---

## 7. Working with Branches

Branches are one of Git's most powerful features. Get comfortable with them early.

```bash
# See all local branches
git branch

# See all branches including remote
git branch -a

# Create a new branch
git branch feature-name

# Switch to a branch
git checkout feature-name

# Create AND switch in one command (most common)
git checkout -b feature-name

# Merge a branch into current branch
git merge feature-name

# Delete a branch after merging
git branch -d feature-name

# Force delete (use carefully)
git branch -D feature-name

# Rename current branch
git branch -m new-name
```

### Branch Naming Conventions
- `fix/` — for bug fixes → `fix/login-error`
- `feat/` — for new features → `feat/dark-mode`
- `docs/` — for documentation → `docs/update-readme`
- `refactor/` — for code cleanup → `refactor/clean-utils`

---

## 8. Collaborating on GitHub

### Keeping Your Fork Updated

If the original repo gets new commits while you're working:

```bash
# Fetch changes from the original repo
git fetch upstream

# Switch to your main branch
git checkout main

# Merge the upstream changes
git merge upstream/main

# Push the updated main to your fork
git push origin main
```

### Handling Merge Conflicts

A conflict happens when two people changed the same line. Git marks it like this:

```
<<<<<<< HEAD
your version of the line
=======
their version of the line
>>>>>>> upstream/main
```

To resolve: edit the file to keep what you want, remove the markers, then:

```bash
git add conflicted-file.py
git commit -m "resolve merge conflict"
```

---

## 9. Undoing Mistakes

Everyone makes mistakes. Here's how to fix the common ones:

```bash
# Undo unstaged changes to a file (restore to last commit)
git restore filename.py

# Unstage a file (keep changes, just un-add it)
git restore --staged filename.py

# Undo last commit but keep the changes (soft reset)
git reset --soft HEAD~1

# Undo last commit and discard changes (hard reset — careful!)
git reset --hard HEAD~1

# Create a new commit that reverses a previous commit (safe for shared branches)
git revert <commit-hash>

# Temporarily save changes without committing
git stash

# Bring back stashed changes
git stash pop

# See all stashes
git stash list
```

> ⚠️ Avoid `git reset --hard` on branches that others are using. It rewrites history and can cause problems for teammates.

---

## 10. Good Commit Messages

A good commit message tells the story of your project. Here's the widely used **Conventional Commits** format:

```
type: short description (max 72 chars)

Optional longer explanation if needed.
Closes #28
```

**Types:**
- `fix:` — bug fix
- `feat:` — new feature
- `docs:` — documentation only
- `refactor:` — code restructure, no behavior change
- `test:` — adding or updating tests
- `chore:` — misc tasks (updating dependencies, etc.)

**Examples:**
```bash
# Good ✅
git commit -m "fix: handle empty array in bubble sort (closes #31)"
git commit -m "feat: add iterative fibonacci solution"
git commit -m "docs: add git basics guide for beginners"

# Bad ❌
git commit -m "fix"
git commit -m "changes"
git commit -m "asdfgh"
```

The test: could a stranger read your commit message and know exactly what changed? If yes, it's a good message.

---

## 11. Quick Reference Cheatsheet

| Command | What it does |
|---|---|
| `git init` | Initialize a new repo |
| `git clone <url>` | Download a repo |
| `git status` | See current state |
| `git add .` | Stage all changes |
| `git add <file>` | Stage a specific file |
| `git commit -m "msg"` | Save a snapshot |
| `git push origin <branch>` | Upload branch to GitHub |
| `git pull` | Download + merge latest |
| `git fetch` | Download without merging |
| `git checkout -b <name>` | Create + switch branch |
| `git checkout <name>` | Switch branch |
| `git merge <branch>` | Merge branch into current |
| `git branch -d <name>` | Delete a branch |
| `git log --oneline` | See compact history |
| `git diff` | See unstaged changes |
| `git stash` | Temporarily save changes |
| `git stash pop` | Restore stashed changes |
| `git reset --soft HEAD~1` | Undo last commit (keep changes) |
| `git restore <file>` | Discard unstaged changes |
| `git remote add upstream <url>` | Track original repo |

---

## Where to Go From Here

- Practice on [learngitbranching.js.org](https://learngitbranching.js.org) — interactive visual Git exercises
- Read the [official Git docs](https://git-scm.com/doc)
- Contribute to a beginner-friendly repo and put these commands to real use

The best way to learn Git is to just use it. Make commits, break things, fix things. You'll get comfortable faster than you think. 💪