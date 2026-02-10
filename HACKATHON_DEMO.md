# 🎤 Hackathon Demo Script

Use this script to present Sherlock Scam AI in 3-5 minutes.

## 🎯 Opening (30 seconds)

"Hi everyone! I'm presenting **Sherlock Scam AI** - an AI system that detects scam profiles and messages on social media.

**The Problem:** Social media is flooded with scam accounts using manipulative language, phishing links, and fake profiles. Manual review doesn't scale.

**Our Solution:** Combine NLP and behavioral analysis to automatically detect scams with explainable AI."

## 🏗️ Architecture (1 minute)

"Our system has two main components:

1. **NLP Model** - TF-IDF + Logistic Regression trained on scam vs normal text
2. **Behavior Rules** - Flags risky patterns like new accounts, excessive links, suspicious keywords

We combine these with a 60-40 weighted score to produce a final risk assessment from 0-100%."

[Show architecture diagram or code structure]

## 🎨 Live Demo (2 minutes)

### Demo 1: High Risk Scam

"Let me show you a clear scam example..."

**Input:**
```
Text: 🚨 URGENT! Free money! Click here NOW! DM me for crypto investment!
Account Age: 5 days
Followers: 8
Links: 4
Messages/day: 25
```

[Click Analyze]

"As you can see:
- Risk Score: 85% (HIGH)
- Multiple red flags detected
- Suspicious keywords highlighted
- Action: Send for Review"

### Demo 2: Normal Profile

"Now let's try a normal user..."

**Input:**
```
Text: Love photography and travel. Check out my latest posts! 📸
Account Age: 500 days
Followers: 1200
Links: 1
Messages/day: 2
```

[Click Analyze]

"This shows:
- Risk Score: 15% (LOW)
- No red flags
- Action: No action needed"

### Demo 3: Bulk Analysis

"We also support bulk analysis..."

[Upload sample CSV]

"You can upload a CSV and analyze hundreds of profiles at once. The system shows:
- Summary statistics
- Detailed results table
- Downloadable report"

## 💡 Key Features (30 seconds)

"Key features:
- ✅ Explainable AI - shows WHY something is flagged
- ✅ Fast - analyzes profiles in milliseconds
- ✅ Scalable - bulk processing support
- ✅ No real APIs - uses synthetic data for privacy
- ✅ Beginner-friendly code"

## 🔮 Future Scope (30 seconds)

"Future improvements:
- Deep learning models (BERT, transformers)
- Multi-language support
- Image/video analysis
- Real-time API integration
- Continuous learning from feedback"

## 🎬 Closing (30 seconds)

"Sherlock Scam AI is a hackathon-ready MVP that combines machine learning with rule-based systems to make social media safer.

The code is well-documented, beginner-friendly, and ready to deploy.

Thank you! Questions?"

---

## 🎯 Demo Tips

1. **Practice timing** - Keep it under 5 minutes
2. **Have backup** - Screenshots in case of technical issues
3. **Prepare examples** - Have 2-3 test cases ready
4. **Know your metrics** - Model accuracy, processing speed
5. **Emphasize ethics** - Synthetic data, human-in-the-loop
6. **Show code** - Briefly show clean, commented code

## 📊 Key Metrics to Mention

- 1000+ training samples
- ~85% model accuracy (adjust based on your results)
- <100ms prediction time
- 60-40 NLP-behavior weighting
- 3 risk levels (LOW, MEDIUM, HIGH)

## 🎨 Visual Aids

- Architecture diagram
- Risk gauge visualization
- Highlighted suspicious text
- Bulk analysis results table

## ❓ Expected Questions

**Q: How accurate is it?**
A: ~85% on synthetic data. Would improve with real-world training data and continuous learning.

**Q: Can it handle other languages?**
A: Currently English only, but architecture supports multi-language with translated training data.

**Q: What about false positives?**
A: That's why we have explainability - human moderators can review flagged content with context.

**Q: How does it scale?**
A: Lightweight model processes 1000s of profiles per second. Can be deployed as microservice.

**Q: Privacy concerns?**
A: Uses only synthetic data. In production, would need proper data handling and user consent.

---

**Good luck with your demo! 🚀**
