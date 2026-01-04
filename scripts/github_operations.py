"""
GitHub Operations Module for AI/ML Pipeline
Handles cloning input data and pushing output results to GitHub repositories
"""

import os
import subprocess
import json
import shutil
from pathlib import Path
from typing import Optional, Dict
from datetime import datetime


class GitHubPipeline:
    """Manages GitHub operations for the ML pipeline"""
    
    def __init__(self, github_token: Optional[str] = None, skip_auth_check: bool = False):
        """
        Initialize GitHub Pipeline
        
        Args:
            github_token: GitHub personal access token (or use GITHUB_TOKEN env var)
            skip_auth_check: If True, skip token validation (for testing only)
        """
        self.github_token = github_token or os.environ.get('GITHUB_TOKEN')
        if not skip_auth_check and not self.github_token:
            raise ValueError("GitHub token must be provided or set in GITHUB_TOKEN environment variable")
    
    def clone_input_repo(self, repo_url: str, destination: str = "./input_data") -> bool:
        """
        Clone the input data repository
        
        Args:
            repo_url: GitHub repository URL (e.g., 'https://github.com/user/repo.git')
            destination: Local path to clone the repository
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Remove existing directory if it exists
            if os.path.exists(destination):
                shutil.rmtree(destination)
            
            # Use GIT_ASKPASS environment to provide credentials securely
            env = os.environ.copy()
            # Check if URL starts with GitHub domain (more secure than 'in' check)
            if repo_url.startswith('https://github.com/'):
                # Use extraheader for authentication (safer than URL embedding)
                env['GIT_TERMINAL_PROMPT'] = '0'
                result = subprocess.run(
                    ['git', 'clone', 
                     '-c', f'http.extraheader=Authorization: token {self.github_token}',
                     repo_url, destination],
                    capture_output=True,
                    text=True,
                    check=True,
                    env=env
                )
            else:
                print("Warning: Non-GitHub URL provided, attempting without authentication")
                result = subprocess.run(
                    ['git', 'clone', repo_url, destination],
                    capture_output=True,
                    text=True,
                    check=True
                )
            
            print(f"Successfully cloned input repository to {destination}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error cloning repository: {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error: {str(e)}")
            return False
    
    def setup_output_repo(self, repo_url: str, destination: str = "./output_data") -> bool:
        """
        Clone or initialize the output data repository
        
        Args:
            repo_url: GitHub repository URL for outputs
            destination: Local path for the output repository
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Use environment-based authentication
            env = os.environ.copy()
            # Check if URL starts with GitHub domain (more secure than 'in' check)
            is_github_url = repo_url.startswith('https://github.com/')
            if is_github_url:
                env['GIT_TERMINAL_PROMPT'] = '0'
            
            # Try to clone the repository
            if os.path.exists(destination):
                # If directory exists, pull latest changes
                # Set up credential for pulling
                if is_github_url:
                    subprocess.run(
                        ['git', '-C', destination, 'config', 
                         'http.extraheader', f'Authorization: token {self.github_token}'],
                        capture_output=True
                    )
                
                result = subprocess.run(
                    ['git', '-C', destination, 'pull'],
                    capture_output=True,
                    text=True,
                    check=True,
                    env=env
                )
                print(f"Updated existing output repository at {destination}")
            else:
                # Clone the repository with authentication
                if is_github_url:
                    result = subprocess.run(
                        ['git', 'clone',
                         '-c', f'http.extraheader=Authorization: token {self.github_token}',
                         repo_url, destination],
                        capture_output=True,
                        text=True,
                        check=True,
                        env=env
                    )
                else:
                    result = subprocess.run(
                        ['git', 'clone', repo_url, destination],
                        capture_output=True,
                        text=True,
                        check=True
                    )
                print(f"Cloned output repository to {destination}")
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error setting up output repository: {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error: {str(e)}")
            return False
    
    def push_outputs(self, output_dir: str, commit_message: str = "Update model outputs") -> bool:
        """
        Push model outputs to the output repository
        
        Args:
            output_dir: Directory containing the output repository
            commit_message: Commit message for the changes
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Configure git user if not already configured
            subprocess.run(
                ['git', '-C', output_dir, 'config', 'user.email', 'colab-pipeline@example.com'],
                capture_output=True
            )
            subprocess.run(
                ['git', '-C', output_dir, 'config', 'user.name', 'Colab Pipeline'],
                capture_output=True
            )
            
            # Add all changes
            subprocess.run(
                ['git', '-C', output_dir, 'add', '.'],
                check=True,
                capture_output=True
            )
            
            # Commit changes
            result = subprocess.run(
                ['git', '-C', output_dir, 'commit', '-m', commit_message],
                capture_output=True,
                text=True
            )
            
            # Check if there were no changes to commit
            # Git returns exit code 1 when there's nothing to commit
            if result.returncode == 1:
                combined_output = result.stdout + result.stderr
                if "nothing to commit" in combined_output:
                    print("No changes to commit")
                    return True
            
            # If commit failed for other reasons, report error
            if result.returncode != 0:
                print(f"Commit failed: {result.stderr}")
                return False
            
            # Push changes
            subprocess.run(
                ['git', '-C', output_dir, 'push'],
                check=True,
                capture_output=True,
                text=True
            )
            
            print(f"Successfully pushed outputs to repository")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error pushing outputs: {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error: {str(e)}")
            return False
    
    def save_metadata(self, output_dir: str, metadata: Dict) -> bool:
        """
        Save run metadata to the output repository
        
        Args:
            output_dir: Directory containing the output repository
            metadata: Dictionary containing metadata to save
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            metadata_path = Path(output_dir) / "run_metadata.json"
            
            # Load existing metadata if it exists
            existing_metadata = []
            if metadata_path.exists():
                with open(metadata_path, 'r') as f:
                    existing_metadata = json.load(f)
            
            # Append new metadata
            existing_metadata.append(metadata)
            
            # Save updated metadata
            with open(metadata_path, 'w') as f:
                json.dump(existing_metadata, f, indent=2)
            
            print(f"Saved metadata to {metadata_path}")
            return True
            
        except Exception as e:
            print(f"Error saving metadata: {str(e)}")
            return False


def main():
    """Example usage of the GitHub Pipeline"""
    print("This is an example. Please use scripts/run_pipeline.py instead.")
    print("Or set up environment variables and modify this function for your use case.")
    
    # Check for required environment variables
    if not os.environ.get('GITHUB_TOKEN'):
        print("\nError: GITHUB_TOKEN environment variable not set")
        print("Please set it with: export GITHUB_TOKEN=your_token_here")
        return
    
    # Example configuration - update these with your repository URLs
    INPUT_REPO = os.environ.get('INPUT_REPO_URL', "https://github.com/user/ml-input-data.git")
    OUTPUT_REPO = os.environ.get('OUTPUT_REPO_URL', "https://github.com/user/ml-output-data.git")
    
    # Initialize pipeline
    try:
        pipeline = GitHubPipeline()
        
        # Clone input data
        if pipeline.clone_input_repo(INPUT_REPO, "./input_data"):
            print("Input data ready")
        
        # Setup output repository
        if pipeline.setup_output_repo(OUTPUT_REPO, "./output_data"):
            print("Output repository ready")
        
        # Your ML model processing would go here
        # ...
        
        # Save metadata
        metadata = {
            "timestamp": datetime.now().isoformat(),
            "model_version": "1.0.0",
            "accuracy": 0.95
        }
        pipeline.save_metadata("./output_data", metadata)
        
        # Push results
        pipeline.push_outputs("./output_data", "Update: Model run completed")
    except ValueError as e:
        print(f"Error: {e}")
        print("Please ensure GITHUB_TOKEN is set properly.")


if __name__ == "__main__":
    main()
