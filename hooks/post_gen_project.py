import getpass
import os
import shutil
import subprocess
import sys
from urllib.parse import quote

def remove_dir(path):
    if os.path.exists(path):
        shutil.rmtree(path)

def clone_enterprise(repo_url):
    print("\n==============================Setting up Odoo Enterprise==============================")
    # print("\nSetting up Odoo Enterprise...")
    print(f"Targeting version: {{ cookiecutter.odoo_version }}")
    
    if repo_url.startswith("http"):
        print(f"Enter credentials for {repo_url}")
        try:
            username = input("Username: ").strip()
            password = getpass.getpass("Password: ").strip()
            
            scheme, rest = repo_url.split("://", 1)
            # Handle if username is already in url but not password, though usually raw url is passed
            if "@" in rest:
                # Url might already have auth, but let's assume raw for simplicity or replace
                rest = rest.split("@", 1)[1]
            
            auth_url = f"{scheme}://{quote(username)}:{quote(password)}@{rest}"
            
            subprocess.check_call([
                "git", "clone", 
                auth_url, 
                "enterprise", 
                "--depth", "1", 
                "--branch", "{{ cookiecutter.odoo_version }}"
            ])
        except subprocess.CalledProcessError:
            print("Git clone failed. Please verify credentials/permissions.")
            sys.exit(1)
    else:
        print("Cloning via SSH...")
        try:
            subprocess.check_call([
                "git", "clone", 
                repo_url, 
                "enterprise", 
                "--depth", "1", 
                "--branch", "{{ cookiecutter.odoo_version }}"
            ])
        except subprocess.CalledProcessError:
            print("Git clone failed. Please check your SSH keys.")
            # Don't exit, just warn? User asked to "ask login", so stopping might be better if it fails.
            print("Skipping Enterprise setup. You can clone manually.")

def main():
    use_docker = "{{ cookiecutter.use_docker }}"
    use_enterprise = "{{ cookiecutter.use_enterprise }}"
    enterprise_url = "{{ cookiecutter.enterprise_repo_url }}"
    version_control_system = "{{ cookiecutter.version_control_system }}"

    if use_docker == "n":
        remove_dir("compose")
        if os.path.exists("docker-compose.local.yml"):
            os.remove("docker-compose.local.yml")
        if os.path.exists("docker-compose.production.yml"):
            os.remove("docker-compose.production.yml")

    if use_enterprise == "n":
        remove_dir("enterprise")

    # CI/CD Cleanup
    if version_control_system != "gitlab":
        if os.path.exists(".gitlab-ci.yml"):
            os.remove(".gitlab-ci.yml")
    
    if version_control_system != "github":
        remove_dir(".github")
    
    # Initialize git repository
    try:
        subprocess.check_call(["git", "init"])
        # Clone Odoo Community repository
        print("Cloning Odoo Community repository...")
        remove_dir("odoo")
        subprocess.check_call([
            "git", "clone", 
            "--depth", "1",
            "-b", "{{ cookiecutter.odoo_version }}",
            "https://github.com/odoo/odoo.git", 
            "odoo"
        ])
    except Exception as e:
        print(f"Git initialization failed: {e}")

    if use_enterprise == "y":
        clone_enterprise(enterprise_url)

    print("\n{{ cookiecutter.project_name }} is ready!")
    if use_docker == "y":
        print("\nTo start:")
        print("  cd {{ cookiecutter.project_slug }}")
        print("  docker-compose -f docker-compose.local.yml up --build")

if __name__ == "__main__":
    main()
