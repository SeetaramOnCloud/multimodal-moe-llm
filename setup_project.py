#!/usr/bin/env python3
"""
Git Setup and Initial Commit Script
Cross-platform Python script to initialize git repo and push to GitHub
Usage: python setup_git.py
"""

import os
import sys
import subprocess
import platform
from pathlib import Path
from datetime import datetime


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def colored(text, color):
    """Return colored text if terminal supports it"""
    if platform.system() == "Windows":
        # Enable ANSI colors on Windows
        os.system("")
    return f"{color}{text}{Colors.RESET}"


def locate_project_root():
    """Find the project root directory by checking various indicators"""
    cwd = Path.cwd()

    # Check if current directory has project indicators
    indicators = [
        "setup_project.py",  # This script itself
        ".git",              # Git repository
        "requirements.txt",  # Python requirements
        "setup.py",          # Setup file
        "pyproject.toml",    # Modern Python project
        "src",               # Source directory
        "README.md"          # Documentation
    ]

    # Check current directory
    for indicator in indicators:
        if (cwd / indicator).exists():
            return cwd

    # Check if current directory is named multimodal-moe-llm
    if cwd.name == "multimodal-moe-llm":
        return cwd

    # Check parent directory for multimodal-moe-llm subdirectory
    if (cwd.parent / "multimodal-moe-llm").exists():
        return cwd.parent / "multimodal-moe-llm"

    # Check if parent has setup.py
    if (cwd.parent / "setup.py").exists():
        return cwd.parent

    return cwd  # Return current directory as fallback


def run_command(cmd, capture_output=False, check=True):
    """Execute shell command and return output"""
    try:
        if capture_output:
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                check=check
            )
            return result.stdout.strip()
        else:
            subprocess.run(cmd, shell=True, check=check)
            return None
    except subprocess.CalledProcessError as e:
        if check:
            print(colored(f"❌ Error running command: {cmd}", Colors.RED))
            print(colored(f"Error: {e}", Colors.RED))
            return None
        return None


def check_git_installed():
    """Check if git is installed"""
    try:
        version = run_command("git --version", capture_output=True)
        print(colored(f"✅ Git found: {version}", Colors.GREEN))
        return True
    except:
        print(colored("❌ Git is not installed!", Colors.RED))
        print(colored("Please install Git from: https://git-scm.com/", Colors.YELLOW))
        return False


def get_user_input(prompt, default=""):
    """Get user input with optional default"""
    if default:
        user_input = input(f"{prompt} [{default}]: ").strip()
        return user_input if user_input else default
    return input(f"{prompt}: ").strip()


def confirm(prompt):
    """Ask for yes/no confirmation"""
    while True:
        response = input(f"{prompt} (y/n): ").lower().strip()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        print("Please answer 'y' or 'n'")


def initialize_git():
    """Initialize git repository"""
    if Path(".git").exists():
        print(colored("✅ Git repository already exists", Colors.GREEN))
        return True

    print(colored("📦 Initializing Git repository...", Colors.CYAN))
    run_command("git init")
    print(colored("✅ Git initialized", Colors.GREEN))
    return True


def configure_git():
    """Configure git user name and email"""
    print(colored("\n⚙️  Configuring Git...", Colors.CYAN))

    # Check current config
    current_name = run_command("git config user.name", capture_output=True, check=False)
    current_email = run_command("git config user.email", capture_output=True, check=False)

    if current_name and current_email:
        print(colored(f"Current config: {current_name} <{current_email}>", Colors.YELLOW))
        if not confirm("Do you want to change it?"):
            return

    name = get_user_input("Enter your name (for Git commits)")
    email = get_user_input("Enter your email (for Git commits)")

    if name:
        run_command(f'git config user.name "{name}"')
        print(colored(f"✅ Git user name set to: {name}", Colors.GREEN))

    if email:
        run_command(f'git config user.email "{email}"')
        print(colored(f"✅ Git user email set to: {email}", Colors.GREEN))


def create_gitattributes():
    """Create .gitattributes file"""
    print(colored("\n📝 Creating .gitattributes...", Colors.CYAN))

    gitattributes_content = """# Auto detect text files and perform LF normalization
* text=auto

# Python files
*.py text eol=lf
*.pyx text eol=lf
*.pyi text eol=lf

# Configuration files
*.yaml text eol=lf
*.yml text eol=lf
*.toml text eol=lf
*.ini text eol=lf
*.cfg text eol=lf

# Documentation
*.md text eol=lf
*.txt text eol=lf
*.rst text eol=lf

# Scripts
*.sh text eol=lf
*.bash text eol=lf
*.ps1 text eol=crlf

# Jupyter notebooks
*.ipynb text eol=lf

# Binary files
*.pkl binary
*.npy binary
*.npz binary
*.pt binary
*.pth binary
*.bin binary
*.safetensors binary
*.png binary
*.jpg binary
*.jpeg binary
*.gif binary
*.ico binary
*.pdf binary
"""

    with open(".gitattributes", "w", encoding="utf-8") as f:
        f.write(gitattributes_content)

    print(colored("✅ .gitattributes created", Colors.GREEN))


def create_license():
    """Create MIT License file"""
    if Path("LICENSE").exists():
        print(colored("✅ LICENSE file already exists", Colors.YELLOW))
        return False

    print(colored("\n📄 Creating LICENSE file...", Colors.CYAN))

    if not confirm("Add MIT License?"):
        return False

    year = datetime.now().year
    copyright_holder = get_user_input("Enter copyright holder name")

    if not copyright_holder:
        print(colored("Skipping LICENSE creation", Colors.YELLOW))
        return False

    license_content = f"""MIT License

Copyright (c) {year} {copyright_holder}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

    with open("LICENSE", "w", encoding="utf-8") as f:
        f.write(license_content)

    print(colored("✅ MIT License created", Colors.GREEN))
    return True


def create_github_actions():
    """Create GitHub Actions CI/CD workflow"""
    workflow_dir = Path(".github/workflows")

    if (workflow_dir / "ci.yml").exists():
        print(colored("✅ GitHub Actions workflow already exists", Colors.YELLOW))
        return False

    print(colored("\n🔄 Creating GitHub Actions workflow...", Colors.CYAN))

    if not confirm("Add GitHub Actions CI/CD workflow?"):
        return False

    workflow_dir.mkdir(parents=True, exist_ok=True)

    workflow_content = """name: CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main, develop ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.10", "3.11"]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements-dev.txt
    
    - name: Lint with flake8
      run: |
        flake8 src --count --select=E9,F63,F7,F82 --show-source --statistics
    
    - name: Format check with black
      run: |
        black --check src
    
    - name: Run tests
      run: |
        pytest tests/ --cov=src --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
"""

    with open(workflow_dir / "ci.yml", "w", encoding="utf-8") as f:
        f.write(workflow_content)

    print(colored("✅ GitHub Actions workflow created", Colors.GREEN))
    return True


def stage_and_commit():
    """Stage all files and create initial commit"""
    print(colored("\n📦 Staging files...", Colors.CYAN))
    run_command("git add .")

    print(colored("\n📋 Files to be committed:", Colors.CYAN))
    run_command("git status --short")

    print()
    if not confirm("Create initial commit?"):
        print(colored("⏭️  Skipping commit", Colors.YELLOW))
        return False

    commit_message = """feat: Initial project setup - Multimodal MoE LLM

- Add project structure with src/, scripts/, tests/ directories
- Add configuration files (requirements.txt, setup.py, pyproject.toml)
- Add Docker setup with Dockerfile and docker-compose
- Add YAML configs for model, training, and inference
- Add placeholder implementations for MoE, router, and experts
- Add example scripts and basic tests
- Add comprehensive documentation in README.md

This is a production-ready template for building efficient
Mixture-of-Experts multimodal LLMs using open-source models."""

    print(colored("💾 Creating initial commit...", Colors.CYAN))
    run_command(f'git commit -m "{commit_message}"')
    print(colored("✅ Initial commit created!", Colors.GREEN))
    return True


def create_branches():
    """Create development branch"""
    print()
    if not confirm("Create a 'develop' branch?"):
        return

    run_command("git checkout -b develop", check=False)
    print(colored("✅ Created and switched to 'develop' branch", Colors.GREEN))

    # Switch back to main/master
    current_branch = run_command("git branch --show-current", capture_output=True)
    if current_branch == "develop":
        run_command("git checkout main", check=False) or run_command("git checkout master", check=False)


def setup_remote():
    """Setup GitHub remote and push"""
    print(colored("\n🌐 GitHub Setup", Colors.BOLD))
    print("=" * 50)

    if not confirm("Connect to a GitHub repository?"):
        return

    # Check if remote already exists
    existing_remote = run_command("git remote get-url origin", capture_output=True, check=False)

    if existing_remote:
        print(colored(f"Current remote: {existing_remote}", Colors.YELLOW))
        if not confirm("Update remote URL?"):
            github_url = existing_remote
        else:
            github_url = get_user_input("Enter GitHub repository URL")
            run_command(f'git remote set-url origin "{github_url}"')
    else:
        github_url = get_user_input(
            "Enter GitHub repository URL",
            "https://github.com/username/multimodal-moe-llm.git"
        )

        if github_url:
            run_command(f'git remote add origin "{github_url}"')
            print(colored(f"✅ Remote 'origin' configured: {github_url}", Colors.GREEN))

    if not github_url:
        return

    print()
    if confirm("Push to GitHub now?"):
        print(colored("📤 Pushing to GitHub...", Colors.CYAN))

        current_branch = run_command("git branch --show-current", capture_output=True)

        # Push main branch
        result = run_command(f"git push -u origin {current_branch}", check=False)

        if result is None:
            print(colored("✅ Pushed to GitHub successfully!", Colors.GREEN))
        else:
            print(colored("⚠️  Push may have failed. Check GitHub authentication.", Colors.YELLOW))
            print(colored("You can push manually with: git push -u origin main", Colors.YELLOW))


def setup_git_aliases():
    """Setup useful git aliases"""
    print()
    if not confirm("Set up useful Git aliases?"):
        return

    aliases = {
        "st": "status -sb",
        "co": "checkout",
        "br": "branch",
        "ci": "commit",
        "unstage": "reset HEAD --",
        "last": "log -1 HEAD",
        "visual": "log --graph --oneline --all --decorate",
        "amend": "commit --amend --no-edit"
    }

    for alias, command in aliases.items():
        run_command(f'git config alias.{alias} "{command}"')

    print(colored("✅ Git aliases configured!", Colors.GREEN))
    print("\nAvailable aliases:")
    for alias, command in aliases.items():
        print(f"   git {alias:<10} - {command}")


def print_summary():
    """Print summary and helpful commands"""
    print(colored("\n" + "=" * 50, Colors.BOLD))
    print(colored("🎉 Git Setup Complete!", Colors.GREEN + Colors.BOLD))
    print(colored("=" * 50, Colors.BOLD))

    print(colored("\n📊 Repository Status:", Colors.CYAN))
    run_command("git log --oneline -5", check=False)

    print(colored("\n🌿 Branches:", Colors.CYAN))
    run_command("git branch -a")

    print(colored("\n📝 Quick Reference:", Colors.CYAN))
    print("   git status          - Check status")
    print("   git add .           - Stage all changes")
    print("   git commit -m 'msg' - Commit changes")
    print("   git push            - Push to remote")
    print("   git pull            - Pull from remote")

    print(colored("\n🔗 Useful Commands:", Colors.CYAN))
    print("   git checkout -b feature-name  - Create new feature branch")
    print("   git merge branch-name         - Merge branch")
    print("   git tag v0.1.0                - Create version tag")
    print("   git push --tags               - Push tags to remote")

    remote_url = run_command("git remote get-url origin", capture_output=True, check=False)
    if remote_url:
        print(colored(f"\n🔗 GitHub Repo: {remote_url}", Colors.CYAN))

    print(colored("\n✨ Happy coding!", Colors.GREEN + Colors.BOLD))


def main():
    """Main execution flow"""
    print(colored("🔧 Git Setup for Multimodal MoE LLM Project", Colors.GREEN + Colors.BOLD))
    print(colored("=" * 50, Colors.GREEN))
    print()

    # Locate and change to project root
    project_root = locate_project_root()

    # Change to project root if different from current directory
    if project_root != Path.cwd():
        os.chdir(project_root)
        print(colored(f"📂 Changed to project directory: {os.getcwd()}", Colors.YELLOW))
        print()

    # Check git installation
    if not check_git_installed():
        sys.exit(1)

    # Execute setup steps
    try:
        initialize_git()
        configure_git()
        create_gitattributes()

        license_created = create_license()
        workflow_created = create_github_actions()

        stage_and_commit()

        # Commit license and workflow if created
        if license_created or workflow_created:
            run_command("git add .", check=False)
            if license_created:
                run_command('git commit -m "docs: Add MIT License"', check=False)
            if workflow_created:
                run_command('git commit -m "ci: Add GitHub Actions workflow"', check=False)

        create_branches()
        setup_remote()
        setup_git_aliases()

        print_summary()

    except KeyboardInterrupt:
        print(colored("\n\n⚠️  Setup interrupted by user", Colors.YELLOW))
        sys.exit(0)
    except Exception as e:
        print(colored(f"\n❌ Error during setup: {e}", Colors.RED))
        sys.exit(1)


if __name__ == "__main__":
    main()