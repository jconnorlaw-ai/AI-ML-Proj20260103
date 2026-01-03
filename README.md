# AI/ML Production Pipeline

> **Seamlessly connect Google Colab with GitHub repositories for automated ML workflows**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Google Colab](https://img.shields.io/badge/launch-Google%20Colab-orange.svg)](https://colab.research.google.com/)

## 🎯 Overview

This project provides a production-ready pipeline for AI/ML workflows that:

- **Pulls data** from a GitHub repository (input data)
- **Runs models** in Google Colab or local environment
- **Pushes results** to another GitHub repository (outputs)
- **Tracks metadata** for reproducibility and monitoring

## ✨ Features

- 🔄 **Automated GitHub Integration** - Seamless clone, pull, and push operations
- 📊 **Metadata Tracking** - Automatic logging of runs, metrics, and model versions
- 🔐 **Secure Authentication** - Uses GitHub Personal Access Tokens (PAT)
- 📓 **Ready-to-use Colab Notebook** - Pre-configured template for immediate use
- ⚙️ **Flexible Configuration** - YAML-based config for easy customization
- 🚀 **Production Ready** - Error handling, logging, and best practices

## 🚀 Quick Start

### 1. Prerequisites

- GitHub account with two repositories (input and output)
- Google Colab account (free tier works!)
- GitHub Personal Access Token with `repo` permissions

### 2. Installation

```bash
# Clone this repository
git clone https://github.com/jconnorlaw-ai/AI-ML-Proj20260103.git
cd AI-ML-Proj20260103

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your settings
# - Add your GitHub token
# - Set input/output repository URLs
```

### 4. Run in Google Colab

1. Open the notebook: [`colab_notebooks/production_pipeline.ipynb`](colab_notebooks/production_pipeline.ipynb)
2. Upload to Google Colab
3. Add your GitHub token to Colab secrets (key: `GITHUB_TOKEN`)
4. Update repository URLs in the configuration cell
5. Run all cells!

## 📚 Documentation

- **[Setup Guide](SETUP_GUIDE.md)** - Detailed installation and configuration instructions
- **[Example Notebook](colab_notebooks/production_pipeline.ipynb)** - Ready-to-use Colab notebook
- **[Configuration Guide](config/pipeline_config.yaml)** - Configuration options

## 🏗️ Project Structure

```
AI-ML-Proj20260103/
├── colab_notebooks/          # Google Colab notebooks
│   └── production_pipeline.ipynb
├── scripts/                  # Python scripts
│   └── github_operations.py  # Core GitHub operations
├── config/                   # Configuration files
│   └── pipeline_config.yaml
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .gitignore               # Git ignore rules
├── README.md                # This file
└── SETUP_GUIDE.md           # Detailed setup instructions
```

## 💡 Usage Example

### Python Script

```python
from scripts.github_operations import GitHubPipeline
import os

# Initialize pipeline
pipeline = GitHubPipeline(github_token=os.environ['GITHUB_TOKEN'])

# Clone input data
pipeline.clone_input_repo(
    "https://github.com/user/ml-input-data.git",
    "./input_data"
)

# Run your model
# ... your ML code here ...

# Setup output repo and push results
pipeline.setup_output_repo(
    "https://github.com/user/ml-output-data.git",
    "./output_data"
)

# Save metadata
metadata = {
    "timestamp": "2026-01-03T19:05:00Z",
    "model_version": "1.0.0",
    "accuracy": 0.95
}
pipeline.save_metadata("./output_data", metadata)

# Push results
pipeline.push_outputs("./output_data", "Model run completed")
```

### Google Colab

See the complete example in [`colab_notebooks/production_pipeline.ipynb`](colab_notebooks/production_pipeline.ipynb)

## 🔧 Configuration

Edit `config/pipeline_config.yaml`:

```yaml
repositories:
  input:
    url: "https://github.com/YOUR_USERNAME/input-repo.git"
    branch: "main"
  output:
    url: "https://github.com/YOUR_USERNAME/output-repo.git"
    branch: "main"

model:
  version: "1.0.0"
  name: "production_model"
```

## 🔐 Security Best Practices

- ✅ Never commit your `.env` file or tokens
- ✅ Use Colab secrets for sensitive data
- ✅ Rotate tokens periodically
- ✅ Use repository-scoped tokens when possible
- ✅ Keep input/output repos private if containing sensitive data

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

- **Issues**: Open an issue on GitHub
- **Setup Help**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Questions**: Start a discussion on GitHub

## 🎓 Use Cases

- **Model Training Pipelines** - Automate training on new data
- **Inference Services** - Run batch predictions and store results
- **Experiment Tracking** - Version control for ML experiments
- **Data Processing** - ETL pipelines with GitHub as storage
- **Model Monitoring** - Track performance over time

## 🔄 Workflow

```
┌─────────────────┐
│  Input GitHub   │
│   Repository    │
│  (Training Data)│
└────────┬────────┘
         │ Clone
         ▼
┌─────────────────┐
│  Google Colab   │
│  or Local Env   │
│  (Run Model)    │
└────────┬────────┘
         │ Push
         ▼
┌─────────────────┐
│ Output GitHub   │
│   Repository    │
│ (Results/Metrics)│
└─────────────────┘
```

## 🚀 Next Steps

After setup:
1. Customize the notebook for your model
2. Set up GitHub Actions for automation (optional)
3. Add monitoring and alerting
4. Implement model versioning
5. Scale to production workloads

---

Made with ❤️ for the AI/ML community
