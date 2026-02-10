# 💻 Installation Guide

Complete installation instructions for Sherlock Scam AI.

## System Requirements

### Minimum
- Python 3.8 or higher
- 2GB RAM
- 500MB disk space
- Internet connection (for pip install)

### Recommended
- Python 3.9+
- 4GB RAM
- 1GB disk space
- Modern web browser (Chrome, Firefox, Safari)

## Installation Methods

### Method 1: Automated Setup (Easiest)

**Step 1:** Clone or download the project
```bash
cd sherlock-scam-ai
```

**Step 2:** Run setup script
```bash
python setup.py
```

This automatically:
- Installs dependencies
- Generates sample data
- Trains the model
- Prepares everything

**Step 3:** Launch dashboard
```bash
streamlit run src/app.py
```

**Done!** Open http://localhost:8501

---

### Method 2: Manual Setup (Step-by-Step)

#### Step 1: Verify Python

```bash
python --version
```

Should show Python 3.8 or higher.

#### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- streamlit (dashboard)
- pandas (data handling)
- numpy (numerical operations)
- scikit-learn (ML models)
- plotly (visualizations)
- joblib (model saving)

#### Step 4: Generate Sample Data

```bash
python src/data_loader.py
```

Output:
```
🔄 Generating synthetic data...
✅ Generated 1000 profiles → data/sample_profiles.csv
   Scam: 300, Normal: 700
✅ Generated 500 messages → data/sample_messages.csv
   Scam: 150, Normal: 350
✨ Data generation complete!
```

#### Step 5: Train Model

```bash
python src/train_model.py
```

Output:
```
🕵️ Sherlock Scam AI - Model Training
✅ Loaded 1000 profiles
✅ Loaded 500 messages
📊 Total samples: 1500
🔄 Training model...
📊 Model Performance:
   Accuracy: 0.85
   ROC-AUC Score: 0.90
✅ Model saved to models/scam_model.pkl
✨ Training complete!
```

#### Step 6: Test System (Optional)

```bash
python test_system.py
```

#### Step 7: Launch Dashboard

```bash
streamlit run src/app.py
```

Browser opens automatically at http://localhost:8501

---

### Method 3: Docker (Advanced)

**Coming soon!**

---

## Troubleshooting

### Issue: Python not found

**Solution:**
- Install Python from python.org
- Make sure Python is in PATH
- Try `python3` instead of `python`

### Issue: pip install fails

**Solution:**
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Try again
pip install -r requirements.txt
```

### Issue: Module not found errors

**Solution:**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: Data files not found

**Solution:**
```bash
# Generate data
python src/data_loader.py
```

### Issue: Model not found

**Solution:**
```bash
# Train model
python src/train_model.py
```

### Issue: Streamlit won't start

**Solution:**
```bash
# Check if port 8501 is in use
# Try different port
streamlit run src/app.py --server.port 8502
```

### Issue: Permission denied

**Solution:**
```bash
# Windows: Run as administrator
# Mac/Linux: Use sudo or fix permissions
chmod +x setup.py
```

## Verification

After installation, verify everything works:

```bash
# Test 1: Check Python
python --version

# Test 2: Check dependencies
pip list | grep streamlit

# Test 3: Check data
ls data/

# Test 4: Check models
ls models/

# Test 5: Run system test
python test_system.py

# Test 6: Launch dashboard
streamlit run src/app.py
```

## Uninstallation

### Remove Virtual Environment
```bash
# Deactivate
deactivate

# Delete
rm -rf venv/  # Mac/Linux
rmdir /s venv  # Windows
```

### Remove Project
```bash
cd ..
rm -rf sherlock-scam-ai/  # Mac/Linux
rmdir /s sherlock-scam-ai  # Windows
```

## Next Steps

After successful installation:

1. Read QUICKSTART.md for usage guide
2. Try sample test cases
3. Upload your own CSV data
4. Customize behavior rules
5. Retrain model with more data

## Getting Help

- Check README.md for overview
- See QUICKSTART.md for usage
- Review HACKATHON_DEMO.md for demo tips
- Read ETHICS.md for responsible use

---

**Installation complete! Happy scam hunting! 🕵️**
