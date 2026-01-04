"""
Example usage script for the ML pipeline
Run this locally to test the pipeline before using in Colab
"""

import os
import sys
from pathlib import Path
from datetime import datetime
import json

# Add parent directory to path to import from scripts module
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.github_operations import GitHubPipeline


def example_ml_model(input_dir: str, output_dir: str):
    """
    Example ML model function
    Replace this with your actual model code
    
    Args:
        input_dir: Directory containing input data
        output_dir: Directory to save outputs
    """
    print("Running example ML model...")
    
    # Example: Read input data
    # import pandas as pd
    # data = pd.read_csv(f"{input_dir}/data.csv")
    
    # Example: Generate predictions
    predictions = [0.1, 0.2, 0.3, 0.4, 0.5]
    accuracy = 0.95
    
    # Save results
    results = {
        "predictions": predictions,
        "accuracy": accuracy,
        "model_version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }
    
    output_file = Path(output_dir) / "results.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"Results saved to {output_file}")
    
    return results


def main():
    """
    Main pipeline execution
    """
    print("="*60)
    print("AI/ML Production Pipeline - Example Run")
    print("="*60)
    
    # Configuration - update these with your repository URLs
    INPUT_REPO_URL = os.environ.get(
        'INPUT_REPO_URL',
        'https://github.com/YOUR_USERNAME/ml-input-data.git'
    )
    OUTPUT_REPO_URL = os.environ.get(
        'OUTPUT_REPO_URL',
        'https://github.com/YOUR_USERNAME/ml-output-data.git'
    )
    
    # Check for GitHub token
    github_token = os.environ.get('GITHUB_TOKEN')
    if not github_token:
        print("\n⚠️  ERROR: GITHUB_TOKEN environment variable not set!")
        print("Please set it with: export GITHUB_TOKEN=your_token_here")
        print("\nTo create a token:")
        print("1. Go to GitHub Settings → Developer settings → Personal access tokens")
        print("2. Generate new token with 'repo' permissions")
        sys.exit(1)
    
    # Check if URLs are still default
    if 'YOUR_USERNAME' in INPUT_REPO_URL or 'YOUR_USERNAME' in OUTPUT_REPO_URL:
        print("\n⚠️  WARNING: Using default repository URLs!")
        print("Please set environment variables:")
        print("  export INPUT_REPO_URL=https://github.com/user/input-repo.git")
        print("  export OUTPUT_REPO_URL=https://github.com/user/output-repo.git")
        print("\nContinuing with example run (will fail without valid repos)...")
    
    try:
        # Initialize pipeline
        print("\n1. Initializing pipeline...")
        pipeline = GitHubPipeline(github_token=github_token)
        print("   ✓ Pipeline initialized")
        
        # Clone input repository
        print("\n2. Cloning input data repository...")
        input_dir = "./input_data"
        if pipeline.clone_input_repo(INPUT_REPO_URL, input_dir):
            print(f"   ✓ Input data cloned to {input_dir}")
        else:
            print("   ✗ Failed to clone input data")
            sys.exit(1)
        
        # Setup output repository
        print("\n3. Setting up output repository...")
        output_dir = "./output_data"
        if pipeline.setup_output_repo(OUTPUT_REPO_URL, output_dir):
            print(f"   ✓ Output repository ready at {output_dir}")
        else:
            print("   ✗ Failed to setup output repository")
            sys.exit(1)
        
        # Run ML model
        print("\n4. Running ML model...")
        results = example_ml_model(input_dir, output_dir)
        print("   ✓ Model execution completed")
        
        # Save metadata
        print("\n5. Saving run metadata...")
        metadata = {
            "timestamp": datetime.now().isoformat(),
            "model_version": results.get("model_version", "1.0.0"),
            "accuracy": results.get("accuracy", 0.0),
            "input_repo": INPUT_REPO_URL,
            "output_repo": OUTPUT_REPO_URL,
            "environment": "local"
        }
        
        if pipeline.save_metadata(output_dir, metadata):
            print("   ✓ Metadata saved")
        else:
            print("   ⚠ Failed to save metadata (continuing...)")
        
        # Push results
        print("\n6. Pushing results to output repository...")
        commit_message = f"Model run completed - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        if pipeline.push_outputs(output_dir, commit_message):
            print("   ✓ Results pushed successfully!")
            print(f"\n🎉 Pipeline completed successfully!")
            print(f"View results at: {OUTPUT_REPO_URL.replace('.git', '')}")
        else:
            print("   ✗ Failed to push results")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Pipeline interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Pipeline failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
