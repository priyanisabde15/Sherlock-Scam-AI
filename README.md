# 🕵️ Sherlock Scam AI

An AI-powered system that detects scam profiles and messages on social media. Built during a hackathon weekend!

## 🎯 The Problem

Social media is full of scam accounts - fake investment schemes, phishing attempts, you name it. I wanted to build something that could automatically flag these before they trick people.

## 💡 Our Solution

I combined two approaches:
1. **NLP Model** - A simple but effective TF-IDF + Logistic Regression model that learns scam language patterns
2. **Behavior Rules** - Common-sense rules like "brand new account with tons of links = suspicious"

The system gives you a 0-100% risk score and actually explains WHY something looks sketchy (no black box here!).

## 🏗️ How It Works

```
Your Input → Feature Extraction → ML Model (60%) + Rules (40%) → Risk Score → Explanation
```

The ML model learned from 1500 examples of scam vs normal text. The behavior rules are based on patterns I researched (like scammers loving new accounts and excessive links).

Final risk score is weighted 60% ML, 40% rules. Seemed to work best in my testing!

### NLP Component
- TF-IDF vectorization (turns text into numbers)
- Logistic Regression (simple but effective!)
- Trained on labeled scam vs normal text

### Behavior Rules
- New account penalty (< 30 days)
- Excessive links (> 2)
- Suspicious keywords detection
- High message frequency
- Low follower count

## 🚀 Quick Start

**Option 1: The Easy Way**
```bash
python setup.py
streamlit run src/app.py
```

**Option 2: Step by Step**
```bash
pip install -r requirements.txt
python src/data_loader.py    # generates fake data
python src/train_model.py    # trains the model
streamlit run src/app.py     # launches dashboard
```

Then open http://localhost:8501 in your browser!

## 🎨 What You Get

- **Single Analysis** - Paste in a bio or message, adjust profile features, get instant risk score
- **Bulk Upload** - Upload a CSV and analyze hundreds of profiles at once
- **Explainable Results** - See exactly which keywords and behaviors triggered the alert
- **Pretty Visualizations** - Risk gauges, highlighted text, the works

## 📁 Project Structure

```
sherlock-scam-ai/
├── data/                       # Generated fake data
│   ├── sample_profiles.csv
│   └── sample_messages.csv
├── models/                     # Trained models
│   ├── scam_model.pkl
│   └── vectorizer.pkl
├── src/                        # Source code
│   ├── data_loader.py          # Generate synthetic data
│   ├── feature_engineering.py  # Extract features
│   ├── train_model.py          # Train the model
│   ├── behavior_rules.py       # Rule-based scoring
│   ├── risk_engine.py          # Combine everything
│   ├── explainability.py       # Make it understandable
│   └── app.py                  # Streamlit dashboard
├── requirements.txt            # Python dependencies
├── setup.py                    # One-click setup
└── README.md                   # You are here!
```

## ⚖️ Ethics & Limitations

**This is a hackathon project, not production software!**

Things to know:
- Uses only fake data (no privacy issues)
- Designed to ASSIST humans, not replace them
- Will have false positives and false negatives
- English only right now
- Simple model (not state-of-the-art)

If you actually want to use this for real:
- Get proper training data
- Add human review process
- Test extensively for bias
- Add multi-language support
- Consider privacy laws (GDPR, etc.)

## 🔮 Future Ideas

If I had more time, I'd add:
- Deep learning models (BERT, transformers)
- Image/video analysis
- Multi-language support
- Real-time API
- User feedback loop
- Better visualizations

## 📝 License

MIT License - feel free to use this however you want!

## 🙏 Acknowledgments

Built with:
- Streamlit (for the awesome dashboard framework)
- scikit-learn (ML made easy)
- A lot of coffee ☕

---

**Questions? Found a bug? Want to contribute?** Open an issue or PR!

*Built with ❤️ during a hackathon weekend*
