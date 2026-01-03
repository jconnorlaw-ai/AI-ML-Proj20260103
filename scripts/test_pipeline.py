"""
Basic tests for the pipeline components
Run with: python scripts/test_pipeline.py
"""

import os
import sys
import tempfile
import json
from pathlib import Path

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))


def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")
    try:
        from github_operations import GitHubPipeline
        print("  ✓ github_operations imported successfully")
        return True
    except ImportError as e:
        print(f"  ✗ Import failed: {e}")
        return False


def test_pipeline_initialization():
    """Test pipeline initialization"""
    print("\nTesting pipeline initialization...")
    try:
        from github_operations import GitHubPipeline
        
        # Test with token
        if os.environ.get('GITHUB_TOKEN'):
            pipeline = GitHubPipeline(github_token=os.environ['GITHUB_TOKEN'])
            print("  ✓ Pipeline initialized with token")
        else:
            print("  ⚠ GITHUB_TOKEN not set, skipping token test")
        
        # Test without token (should fail gracefully)
        try:
            pipeline = GitHubPipeline()
            print("  ✗ Pipeline should require token")
            return False
        except ValueError:
            print("  ✓ Pipeline correctly requires token")
        
        return True
    except Exception as e:
        print(f"  ✗ Initialization failed: {e}")
        return False


def test_metadata_saving():
    """Test metadata saving functionality"""
    print("\nTesting metadata saving...")
    try:
        from github_operations import GitHubPipeline
        
        # Create temporary directory
        with tempfile.TemporaryDirectory() as tmpdir:
            # Need a token for initialization, even if we don't use GitHub ops
            token = os.environ.get('GITHUB_TOKEN', 'dummy_token_for_testing')
            
            # Override to avoid actual GitHub calls
            pipeline = GitHubPipeline.__new__(GitHubPipeline)
            pipeline.github_token = token
            
            # Test metadata saving
            metadata = {
                "test": "data",
                "timestamp": "2026-01-03",
                "accuracy": 0.95
            }
            
            result = pipeline.save_metadata(tmpdir, metadata)
            
            if result:
                # Verify file was created
                metadata_file = Path(tmpdir) / "run_metadata.json"
                if metadata_file.exists():
                    with open(metadata_file) as f:
                        saved_data = json.load(f)
                    if saved_data == [metadata]:
                        print("  ✓ Metadata saved and verified")
                        return True
                    else:
                        print("  ✗ Metadata content mismatch")
                        return False
                else:
                    print("  ✗ Metadata file not created")
                    return False
            else:
                print("  ✗ save_metadata returned False")
                return False
    except Exception as e:
        print(f"  ✗ Metadata test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_configuration_files():
    """Test that all configuration files exist"""
    print("\nTesting configuration files...")
    
    base_path = Path(__file__).parent.parent
    
    files_to_check = [
        'requirements.txt',
        '.env.example',
        '.gitignore',
        'README.md',
        'SETUP_GUIDE.md',
        'config/pipeline_config.yaml',
        'scripts/github_operations.py',
        'scripts/run_pipeline.py',
        'colab_notebooks/production_pipeline.ipynb',
        '.github/workflows/run_pipeline.yml'
    ]
    
    all_exist = True
    for file_path in files_to_check:
        full_path = base_path / file_path
        if full_path.exists():
            print(f"  ✓ {file_path} exists")
        else:
            print(f"  ✗ {file_path} missing")
            all_exist = False
    
    return all_exist


def test_directory_structure():
    """Test that all required directories exist"""
    print("\nTesting directory structure...")
    
    base_path = Path(__file__).parent.parent
    
    dirs_to_check = [
        'scripts',
        'config',
        'colab_notebooks',
        '.github/workflows'
    ]
    
    all_exist = True
    for dir_path in dirs_to_check:
        full_path = base_path / dir_path
        if full_path.exists() and full_path.is_dir():
            print(f"  ✓ {dir_path}/ exists")
        else:
            print(f"  ✗ {dir_path}/ missing")
            all_exist = False
    
    return all_exist


def main():
    """Run all tests"""
    print("="*60)
    print("Pipeline Setup Validation Tests")
    print("="*60)
    
    tests = [
        ("Imports", test_imports),
        ("Pipeline Initialization", test_pipeline_initialization),
        ("Metadata Saving", test_metadata_saving),
        ("Configuration Files", test_configuration_files),
        ("Directory Structure", test_directory_structure)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n✗ Test '{test_name}' crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\n{passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Pipeline is ready to use.")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please review the output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
