# 🎯 START HERE - Sherlock Scam AI

**Welcome!** This is your complete guide to getting started with Sherlock Scam AI.

## 🚀 Quick Start (5 Minutes)

### Option 1: Automated (Easiest)
```bash
python setup.py
streamlit run src/app.py
```

### Option 2: Manual
```bash
pip install -r requirements.txt
python src/data_loader.py
python src/train_model.py
streamlit run src/app.py
```

**That's it!** Open http://localhost:8501

---

## 📚 Documentation Guide

Choose your path based on your goal:

### 🏃 I want to run it NOW
→ Read: **QUICKSTART.md** (3 min read)

### 💻 I need installation help
→ Read: **INSTALLATION.md** (5 min read)

### 🎤 I'm presenting at a hackathon
→ Read: **HACKATHON_DEMO.md** (10 min read)
→ Use: **HACKATHON_CHECKLIST.md** (checklist)

### 🧠 I want to understand the system
→ Read: **PROJECT_OVERVIEW.md** (15 min read)
→ Read: **README.md** (10 min read)

### 👨‍💻 I want to extend/modify the code
→ Read: **API_REFERENCE.md** (20 min read)

### ⚖️ I care about ethics and responsible AI
→ Read: **ETHICS.md** (10 min read)

---

## 🎯 What is Sherlock Scam AI?

An AI system that detects scam profiles and messages on social media by:

1. **Analyzing text** with NLP (TF-IDF + Logistic Regression)
2. **Checking behavior** with rule-based scoring
3. **Combining scores** (60% NLP + 40% behavior)
4. **Explaining results** with highlighted keywords and red flags
5. **Recommending actions** (Warn User / Send for Review)

**Key Features:**
- ✅ 85%+ accuracy
- ✅ <100ms prediction time
- ✅ Explainable AI
- ✅ Privacy-first (synthetic data)
- ✅ Beautiful Streamlit dashboard

---

## 📁 Project Structure

```
sherlock-scam-ai/
├── 📄 START_HERE.md              ← You are here!
├── 📄 README.md                  ← Project overview
├── 📄 QUICKSTART.md              ← 5-minute guide
├── 📄 INSTALLATION.md            ← Detailed setup
├── 📄 HACKATHON_DEMO.md          ← Demo script
├── 📄 HACKATHON_CHECKLIST.md     ← Pre-demo checklist
├── 📄 PROJECT_OVERVIEW.md        ← Architecture deep-dive
├── 📄 API_REFERENCE.md           ← Developer docs
├── 📄 ETHICS.md                  ← Responsible AI
│
├── 📁 src/                       ← Source code
│   ├── data_loader.py            ← Generate data
│   ├── feature_engineering.py    ← Extract features
│   ├── train_model.py            ← Train ML model
│   ├── behavior_rules.py         ← Rule-based scoring
│   ├── risk_engine.py            ← Combine scores
│   ├── explainability.py         ← Generate explanations
│   └── app.py                    ← Streamlit dashboard
│
├── 📁 data/                      ← Generated datasets
├── 📁 models/                    ← Trained models
│
├── 📄 requirements.txt           ← Dependencies
├── 📄 setup.py                   ← Automated setup
├── 📄 test_system.py             ← System tests
└── 📄 sample_upload_template.csv ← CSV template
```

---

## 🎓 Learning Path

### Beginner
1. Run the system (QUICKSTART.md)
2. Try the dashboard
3. Upload sample CSV
4. Read README.md

### Intermediate
1. Read PROJECT_OVERVIEW.md
2. Understand the architecture
3. Modify behavior rules
4. Retrain the model

### Advanced
1. Read API_REFERENCE.md
2. Extend the system
3. Add new features
4. Deploy to production

---

## 🎯 Common Tasks

### Run the dashboard
```bash
streamlit run src/app.py
```

### Generate new data
```bash
python src/data_loader.py
```

### Retrain model
```bash
python src/train_model.py
```

### Test system
```bash
python test_system.py
```

### Analyze from Python
```python
from src.risk_engine import RiskEngine

engine = RiskEngine()
result = engine.predict(
    text="🚨 URGENT! Free money!",
    profile_data={
        'account_age_days': 5,
        'follower_count': 8,
        'num_links': 4,
        'messages_per_day': 25,
        'post_count': 3
    }
)
print(f"Risk: {result['risk_score']:.1f}%")
```

---

## 🎤 Hackathon Prep (30 Minutes)

1. **Setup** (10 min)
   - Run `python setup.py`
   - Verify dashboard works
   - Test all features

2. **Practice** (15 min)
   - Read HACKATHON_DEMO.md
   - Practice demo 2-3 times
   - Prepare test cases

3. **Checklist** (5 min)
   - Review HACKATHON_CHECKLIST.md
   - Take screenshots as backup
   - Prepare for questions

---

## 🐛 Troubleshooting

### Dashboard won't start
```bash
# Check if Streamlit is installed
pip install streamlit

# Try different port
streamlit run src/app.py --server.port 8502
```

### Model not found
```bash
python src/train_model.py
```

### Data not found
```bash
python src/data_loader.py
```

### Import errors
```bash
pip install -r requirements.txt
```

---

## 💡 Pro Tips

1. **Use virtual environment** - Keeps dependencies isolated
2. **Read ETHICS.md** - Understand responsible AI
3. **Customize rules** - Edit `src/behavior_rules.py`
4. **Add more data** - Improve model accuracy
5. **Practice demo** - Confidence is key!

---

## 🎯 Success Criteria

You're ready when:
- ✅ Dashboard launches without errors
- ✅ Can analyze single profiles
- ✅ Can upload and analyze CSV
- ✅ Understand the risk scoring
- ✅ Can explain how it works

---

## 📞 Need Help?

1. Check the relevant documentation file
2. Run `python test_system.py` to diagnose
3. Review error messages carefully
4. Check that all files exist

---

## 🎉 You're Ready!

Everything you need is in this project:
- ✅ Complete working system
- ✅ Comprehensive documentation
- ✅ Sample data and models
- ✅ Beautiful dashboard
- ✅ Hackathon-ready demo

**Now go build something amazing! 🚀**

---

## 📖 Recommended Reading Order

1. **START_HERE.md** (this file) - 5 min
2. **QUICKSTART.md** - 3 min
3. **README.md** - 10 min
4. **PROJECT_OVERVIEW.md** - 15 min
5. **HACKATHON_DEMO.md** (if presenting) - 10 min

**Total: ~45 minutes to full understanding**

---

**Built with ❤️ for safer social media**

*Sherlock Scam AI v1.0*
