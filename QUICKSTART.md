# Quick Start Guide

Get started with the AI/ML production pipeline in 5 minutes!

## For Google Colab Users (Recommended)

### Step 1: Create Your Repositories (5 minutes)

1. **Create Input Repository**
   - Go to GitHub and create a new repository (e.g., `ml-input-data`)
   - Add your training data, test data, or any input files
   - Note the repository URL: `https://github.com/YOUR_USERNAME/ml-input-data.git`

2. **Create Output Repository**
   - Create another repository (e.g., `ml-output-data`)
   - Initialize with a README
   - Note the repository URL: `https://github.com/YOUR_USERNAME/ml-output-data.git`

### Step 2: Get GitHub Token (2 minutes)

1. Go to [GitHub Settings → Developer Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Name it: `Colab ML Pipeline`
4. Select scope: ✓ `repo` (Full control of private repositories)
5. Click "Generate token"
6. **COPY THE TOKEN** (you won't see it again!)

### Step 3: Open in Google Colab (1 minute)

1. Go to [Google Colab](https://colab.research.google.com/)
2. Click File → Open notebook → GitHub tab
3. Enter: `jconnorlaw-ai/AI-ML-Proj20260103`
4. Select: `colab_notebooks/production_pipeline.ipynb`

### Step 4: Configure Colab (2 minutes)

1. Click the 🔑 key icon in the left sidebar (Secrets)
2. Add secret:
   - Name: `GITHUB_TOKEN`
   - Value: Paste your GitHub token
   - Toggle "Notebook access" ON

3. Edit the configuration cell in the notebook:
```python
INPUT_REPO_URL = "https://github.com/YOUR_USERNAME/ml-input-data.git"
OUTPUT_REPO_URL = "https://github.com/YOUR_USERNAME/ml-output-data.git"
```

### Step 5: Run! (1 minute)

1. Click Runtime → Run all
2. Wait for the pipeline to complete
3. Check your output repository on GitHub for results!

## For Local Users

### Prerequisites
```bash
# Install Python 3.8+
python --version

# Install git
git --version
```

### Quick Setup
```bash
# 1. Clone this repository
git clone https://github.com/jconnorlaw-ai/AI-ML-Proj20260103.git
cd AI-ML-Proj20260103

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set environment variables
export GITHUB_TOKEN=your_github_token_here
export INPUT_REPO_URL=https://github.com/YOUR_USERNAME/ml-input-data.git
export OUTPUT_REPO_URL=https://github.com/YOUR_USERNAME/ml-output-data.git

# 4. Run the pipeline
python scripts/run_pipeline.py
```

## Verify It Works

After running the pipeline, check:

1. **Output Repository**: Should have new commits with:
   - `results.json` - Model results
   - `run_metadata.json` - Run information

2. **Console Output**: Should show:
   - ✓ Pipeline initialized
   - ✓ Input data cloned
   - ✓ Output repository ready
   - ✓ Model execution completed
   - ✓ Results pushed successfully!

## Next Steps

✅ **Customize the Model**
- Edit section 6 in the Colab notebook
- Add your actual ML code
- Load your data from the input repository
- Save your results to the output directory

✅ **Add More Outputs**
- Save predictions, metrics, visualizations
- Add custom metadata
- Generate reports

✅ **Automate**
- Set up GitHub Actions (see `.github/workflows/run_pipeline.yml`)
- Schedule regular runs
- Add notifications

✅ **Scale Up**
- Use GPU in Colab (Runtime → Change runtime type → GPU)
- Process larger datasets
- Train bigger models

## Troubleshooting

### "Authentication failed"
→ Check your GitHub token has `repo` permissions

### "Repository not found"
→ Verify repository URLs are correct and accessible

### "Module not found"
→ Run: `pip install -r requirements.txt`

### "No changes to commit"
→ Ensure your model generates output files in OUTPUT_DIR

## Need Help?

- 📖 Full documentation: [SETUP_GUIDE.md](SETUP_GUIDE.md)
- 💬 Open an issue on GitHub
- 📧 Check the README for more information

## Example: Using with Your Own Model

```python
# In Google Colab, section 6 of the notebook:

# 1. Load your data from input repo
import pandas as pd
data = pd.read_csv(f"{INPUT_DIR}/my_data.csv")

# 2. Load or train your model
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 3. Make predictions
predictions = model.predict(X_test)

# 4. Save results to output repo
results_df = pd.DataFrame({
    'id': test_ids,
    'prediction': predictions,
    'confidence': model.predict_proba(X_test).max(axis=1)
})
results_df.to_csv(f"{OUTPUT_DIR}/predictions.csv", index=False)

# 5. Continue with the notebook (it will push results automatically)
```

---

🎉 **You're all set!** Happy modeling!
