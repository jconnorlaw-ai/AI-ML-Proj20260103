# Setup Guide: AI/ML Production Pipeline

This guide walks you through setting up a production pipeline between Google Colab and GitHub repositories for AI/ML workflows.

## Overview

This pipeline enables you to:
- Pull training/test data from a GitHub repository (input repo)
- Run your ML model in Google Colab
- Push results, predictions, and metadata to another GitHub repository (output repo)

## Prerequisites

1. **GitHub Account** with:
   - Two repositories created (one for input, one for output)
   - A Personal Access Token (PAT) with `repo` permissions

2. **Google Colab Account** (free tier works)

3. **Basic knowledge of**:
   - Python
   - Git/GitHub
   - Jupyter notebooks

## Step 1: Create GitHub Repositories

### 1.1 Create Input Data Repository

```bash
# Create a new repository on GitHub (or use existing)
# Example: https://github.com/YOUR_USERNAME/ml-input-data

# Initialize with a README and add your data files:
# - training_data.csv
# - test_data.csv
# - Any other input files your model needs
```

### 1.2 Create Output Data Repository

```bash
# Create another repository for outputs
# Example: https://github.com/YOUR_USERNAME/ml-output-data

# Initialize with a README
# This repo will store:
# - Model predictions
# - Metrics and evaluation results
# - Run metadata
```

## Step 2: Generate GitHub Personal Access Token

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a descriptive name (e.g., "Colab ML Pipeline")
4. Select scopes:
   - ✓ `repo` (Full control of private repositories)
5. Click "Generate token"
6. **IMPORTANT**: Copy the token immediately (you won't see it again!)

## Step 3: Set Up Google Colab

### 3.1 Add GitHub Token to Colab Secrets

1. Open Google Colab: https://colab.research.google.com
2. Click the key icon 🔑 in the left sidebar (Secrets)
3. Click "Add new secret"
4. Name: `GITHUB_TOKEN`
5. Value: Paste your GitHub Personal Access Token
6. Toggle "Notebook access" to ON

### 3.2 Open the Pipeline Notebook

Option A: Upload the notebook
1. Download `colab_notebooks/production_pipeline.ipynb` from this repository
2. In Colab, go to File → Upload notebook
3. Upload the downloaded file

Option B: Open from GitHub
1. In Colab, go to File → Open notebook
2. Select the "GitHub" tab
3. Enter: `jconnorlaw-ai/AI-ML-Proj20260103`
4. Select `colab_notebooks/production_pipeline.ipynb`

### 3.3 Configure the Notebook

Edit the configuration cell in the notebook:

```python
# Update these with your repository URLs
INPUT_REPO_URL = "https://github.com/YOUR_USERNAME/ml-input-data.git"
OUTPUT_REPO_URL = "https://github.com/YOUR_USERNAME/ml-output-data.git"
```

## Step 4: Run the Pipeline

### 4.1 First Run

1. Run the cells in order (Runtime → Run all)
2. The notebook will:
   - Install dependencies
   - Clone your input data repository
   - Set up the output repository
   - Run your model (customize this section)
   - Push results to the output repository

### 4.2 Verify Results

1. Check your output repository on GitHub
2. You should see:
   - `results.json` - Model predictions/results
   - `run_metadata.json` - Metadata about the run
   - Latest commit with timestamp

## Step 5: Customize for Your Model

### 5.1 Add Your ML Code

Replace the example model code in section 6 of the notebook with your actual model:

```python
# Load your data
data = pd.read_csv(f"{INPUT_DIR}/your_data.csv")

# Load or train your model
import joblib
model = joblib.load('your_model.pkl')

# Make predictions
predictions = model.predict(data)

# Save results
results_df = pd.DataFrame({'predictions': predictions})
results_df.to_csv(f"{OUTPUT_DIR}/predictions.csv", index=False)
```

### 5.2 Configure Output Files

Modify the output saving section to match your needs:

```python
# Save multiple outputs
output_files = {
    'predictions.csv': predictions_df,
    'metrics.json': metrics_dict,
    'model_info.txt': model_info
}

for filename, data in output_files.items():
    # Save each file to OUTPUT_DIR
```

## Step 6: Automate with GitHub Actions (Optional)

### 6.1 Create Workflow File

Create `.github/workflows/run_model.yml`:

```yaml
name: Run ML Model

on:
  schedule:
    - cron: '0 0 * * *'  # Daily at midnight
  workflow_dispatch:  # Manual trigger

jobs:
  run-model:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      
      - name: Run pipeline
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          INPUT_REPO_URL: ${{ secrets.INPUT_REPO_URL }}
          OUTPUT_REPO_URL: ${{ secrets.OUTPUT_REPO_URL }}
        run: |
          python scripts/github_operations.py
```

### 6.2 Add Repository Secrets

In your repository settings:
1. Go to Settings → Secrets and variables → Actions
2. Add:
   - `INPUT_REPO_URL`
   - `OUTPUT_REPO_URL`
   - `GITHUB_TOKEN` (if using a different token)

## Step 7: Best Practices

### Security
- ✓ Never commit your `.env` file or GitHub token
- ✓ Use Colab secrets for sensitive data
- ✓ Rotate tokens periodically
- ✓ Use repository-scoped tokens when possible

### Data Management
- ✓ Keep input data repository organized
- ✓ Use clear file naming conventions
- ✓ Include README files explaining data structure
- ✓ Version your data with Git tags

### Model Tracking
- ✓ Save metadata with each run (timestamp, version, metrics)
- ✓ Use semantic versioning for models
- ✓ Document model changes in commit messages
- ✓ Track hyperparameters and results

### Performance
- ✓ Use `.gitignore` to exclude large files
- ✓ Consider Git LFS for large datasets
- ✓ Clean up old runs periodically
- ✓ Use incremental updates when possible

## Troubleshooting

### Issue: Authentication Failed

```
Error: Authentication failed
```

**Solution**: 
- Verify your GitHub token is correct
- Ensure token has `repo` permissions
- Check if token has expired

### Issue: Cannot Clone Repository

```
Error: Repository not found
```

**Solution**:
- Verify repository URLs are correct
- Ensure repositories exist and are accessible
- Check if repositories are private (token needs access)

### Issue: Nothing to Commit

```
Warning: No changes to commit
```

**Solution**:
- This is normal if you haven't made changes
- Ensure your model is generating output files
- Check that files are being saved to OUTPUT_DIR

### Issue: Push Failed

```
Error: Failed to push
```

**Solution**:
- Check if output repository has new commits (pull first)
- Verify write permissions on output repository
- Ensure git is configured correctly

## Advanced Configuration

### Custom Commit Messages

Edit the commit message template:

```python
commit_message = f"""
Model Run Summary
- Timestamp: {datetime.now()}
- Model: {model_version}
- Accuracy: {accuracy}
- Data: {input_data_version}
"""
```

### Multiple Input Repositories

Clone multiple input sources:

```python
pipeline.clone_input_repo(INPUT_REPO_1, "./input_data_1")
pipeline.clone_input_repo(INPUT_REPO_2, "./input_data_2")
```

### Conditional Outputs

Only push if metrics meet threshold:

```python
if accuracy > 0.9:
    pipeline.push_outputs(OUTPUT_DIR, "High accuracy run")
else:
    print("Accuracy too low, not pushing results")
```

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review the example notebook for correct usage
3. Open an issue on GitHub with:
   - Error message
   - Steps to reproduce
   - Environment details (Python version, Colab, etc.)

## Next Steps

- Customize the notebook for your specific model
- Set up automated runs with GitHub Actions
- Add monitoring and alerting
- Implement model versioning
- Add unit tests for your pipeline code

## Resources

- [GitHub Personal Access Tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)
- [Google Colab Guide](https://colab.research.google.com/notebooks/intro.ipynb)
- [Git LFS for Large Files](https://git-lfs.github.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
