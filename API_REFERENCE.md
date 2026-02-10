# 🔧 API Reference

Developer documentation for extending Sherlock Scam AI.

## Module Overview

```
src/
├── data_loader.py          # Data generation
├── feature_engineering.py  # Feature extraction
├── train_model.py         # Model training
├── behavior_rules.py      # Rule-based scoring
├── risk_engine.py         # Risk assessment
├── explainability.py      # Explanation generation
└── app.py                 # Streamlit UI
```

---

## data_loader.py

### Functions

#### `generate_profiles(n_samples=1000, scam_ratio=0.3)`

Generate synthetic profile dataset.

**Parameters:**
- `n_samples` (int): Total number of profiles to generate
- `scam_ratio` (float): Proportion of scam profiles (0-1)

**Returns:**
- `pd.DataFrame`: DataFrame with columns:
  - profile_id
  - text
  - account_age_days
  - follower_count
  - post_count
  - num_links
  - messages_per_day
  - is_scam

**Example:**
```python
from data_loader import generate_profiles

df = generate_profiles(n_samples=500, scam_ratio=0.4)
print(df.head())
```

#### `generate_messages(n_samples=500, scam_ratio=0.3)`

Generate synthetic message dataset.

**Parameters:**
- `n_samples` (int): Total number of messages
- `scam_ratio` (float): Proportion of scam messages

**Returns:**
- `pd.DataFrame`: DataFrame with message data

---

## feature_engineering.py

### Constants

#### `SUSPICIOUS_KEYWORDS`

List of keywords commonly found in scams:
```python
["urgent", "free", "otp", "investment", "crypto", ...]
```

### Functions

#### `extract_text_features(text)`

Extract NLP features from text.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `dict`: Features including:
  - text_length
  - num_words
  - num_exclamation
  - num_question
  - num_caps
  - num_emojis
  - has_url
  - num_suspicious_words

**Example:**
```python
from feature_engineering import extract_text_features

text = "🚨 URGENT! Free money!"
features = extract_text_features(text)
print(features)
# {'text_length': 23, 'num_words': 4, ...}
```

#### `extract_behavioral_features(row)`

Extract behavioral features from profile data.

**Parameters:**
- `row` (dict or pd.Series): Profile data

**Returns:**
- `dict`: Binary features for risk indicators

#### `get_suspicious_words(text)`

Find suspicious keywords in text.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `list`: Found suspicious keywords

**Example:**
```python
from feature_engineering import get_suspicious_words

text = "Free crypto investment opportunity!"
words = get_suspicious_words(text)
print(words)  # ['free', 'crypto', 'investment']
```

---

## behavior_rules.py

### Class: BehaviorRiskScorer

Rule-based risk scoring system.

#### `__init__()`

Initialize scorer.

```python
from behavior_rules import BehaviorRiskScorer

scorer = BehaviorRiskScorer()
```

#### `calculate_score(profile_data, text)`

Calculate behavior risk score.

**Parameters:**
- `profile_data` (dict): Profile features
  - account_age_days
  - follower_count
  - post_count
  - num_links
  - messages_per_day
- `text` (str): Bio or message text

**Returns:**
- `tuple`: (score, triggered_rules)
  - score (float): Risk score 0-100
  - triggered_rules (list): List of rule descriptions

**Example:**
```python
from behavior_rules import BehaviorRiskScorer

scorer = BehaviorRiskScorer()

profile = {
    'account_age_days': 5,
    'follower_count': 8,
    'num_links': 4,
    'messages_per_day': 25,
    'post_count': 3
}

text = "🚨 URGENT! Free money!"

score, rules = scorer.calculate_score(profile, text)
print(f"Score: {score}")
print(f"Rules: {rules}")
```

#### `get_risk_level(score)`

Convert score to risk level.

**Parameters:**
- `score` (float): Risk score 0-100

**Returns:**
- `tuple`: (level, emoji)
  - level (str): "LOW", "MEDIUM", or "HIGH"
  - emoji (str): Risk indicator emoji

---

## risk_engine.py

### Class: RiskEngine

Combines NLP and behavior scores.

#### `__init__(model_path, vectorizer_path)`

Initialize risk engine.

**Parameters:**
- `model_path` (str): Path to trained model
- `vectorizer_path` (str): Path to TF-IDF vectorizer

```python
from risk_engine import RiskEngine

engine = RiskEngine(
    model_path='models/scam_model.pkl',
    vectorizer_path='models/vectorizer.pkl'
)
```

#### `predict(text, profile_data)`

Generate risk prediction.

**Parameters:**
- `text` (str): Bio or message text
- `profile_data` (dict): Profile features

**Returns:**
- `dict`: Prediction results
  - risk_score (float): Final risk 0-100
  - risk_level (str): "LOW", "MEDIUM", "HIGH"
  - risk_emoji (str): Visual indicator
  - nlp_score (float): NLP model score
  - behavior_score (float): Behavior rules score
  - triggered_rules (list): Triggered rule descriptions
  - action (str): Recommended action
  - action_color (str): Color for UI

**Example:**
```python
from risk_engine import RiskEngine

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
print(f"Level: {result['risk_level']}")
print(f"Action: {result['action']}")
```

---

## explainability.py

### Functions

#### `highlight_suspicious_words(text)`

Highlight suspicious keywords with HTML.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `tuple`: (highlighted_text, found_keywords)
  - highlighted_text (str): HTML with highlighting
  - found_keywords (list): List of found keywords

**Example:**
```python
from explainability import highlight_suspicious_words

text = "Free crypto investment!"
html, keywords = highlight_suspicious_words(text)
print(keywords)  # ['free', 'crypto', 'investment']
```

#### `generate_explanation(result, text, profile_data)`

Generate human-readable explanation.

**Parameters:**
- `result` (dict): Prediction result from RiskEngine
- `text` (str): Original text
- `profile_data` (dict): Profile features

**Returns:**
- `dict`: Explanation components
  - summary (str): Overall summary
  - red_flags (list): List of red flags
  - highlighted_text (str): HTML highlighted text
  - suspicious_keywords (list): Found keywords

**Example:**
```python
from risk_engine import RiskEngine
from explainability import generate_explanation

engine = RiskEngine()
result = engine.predict(text, profile_data)
explanation = generate_explanation(result, text, profile_data)

print(explanation['summary'])
for flag in explanation['red_flags']:
    print(f"- {flag}")
```

---

## train_model.py

### Functions

#### `load_data()`

Load training data from CSV files.

**Returns:**
- `tuple`: (X, y)
  - X (pd.Series): Text data
  - y (pd.Series): Labels (0=normal, 1=scam)

#### `train_model(X, y)`

Train TF-IDF + Logistic Regression model.

**Parameters:**
- `X` (pd.Series): Text data
- `y` (pd.Series): Labels

**Returns:**
- `tuple`: (model, vectorizer)
  - model: Trained LogisticRegression
  - vectorizer: Fitted TfidfVectorizer

#### `save_model(model, vectorizer)`

Save trained model and vectorizer.

**Parameters:**
- `model`: Trained model
- `vectorizer`: Fitted vectorizer

---

## Usage Examples

### Example 1: Analyze Single Profile

```python
from risk_engine import RiskEngine
from explainability import generate_explanation

# Initialize
engine = RiskEngine()

# Profile data
text = "🚨 URGENT! Free money! Click now!"
profile = {
    'account_age_days': 5,
    'follower_count': 8,
    'num_links': 4,
    'messages_per_day': 25,
    'post_count': 3
}

# Predict
result = engine.predict(text, profile)

# Explain
explanation = generate_explanation(result, text, profile)

# Display
print(f"Risk: {result['risk_score']:.1f}%")
print(f"Level: {result['risk_level']}")
print(f"\nRed Flags:")
for flag in explanation['red_flags']:
    print(f"  - {flag}")
```

### Example 2: Batch Processing

```python
import pandas as pd
from risk_engine import RiskEngine

# Load data
df = pd.read_csv('profiles.csv')

# Initialize engine
engine = RiskEngine()

# Process all
results = []
for idx, row in df.iterrows():
    profile_data = {
        'account_age_days': row['account_age_days'],
        'follower_count': row['follower_count'],
        'post_count': row['post_count'],
        'num_links': row['num_links'],
        'messages_per_day': row['messages_per_day']
    }
    
    result = engine.predict(row['text'], profile_data)
    results.append(result)

# Create results DataFrame
results_df = pd.DataFrame(results)
print(results_df[['risk_score', 'risk_level', 'action']])
```

### Example 3: Custom Behavior Rules

```python
from behavior_rules import BehaviorRiskScorer

class CustomScorer(BehaviorRiskScorer):
    def calculate_score(self, profile_data, text):
        score, rules = super().calculate_score(profile_data, text)
        
        # Add custom rule
        if 'bitcoin' in text.lower():
            score += 25
            rules.append("🚨 Cryptocurrency mention +25")
        
        return min(score, 100), rules

# Use custom scorer
scorer = CustomScorer()
score, rules = scorer.calculate_score(profile, text)
```

### Example 4: Retrain Model

```python
from train_model import load_data, train_model, save_model

# Load data
X, y = load_data()

# Train
model, vectorizer = train_model(X, y)

# Save
save_model(model, vectorizer)
```

---

## Integration Guide

### REST API (Future)

```python
from flask import Flask, request, jsonify
from risk_engine import RiskEngine

app = Flask(__name__)
engine = RiskEngine()

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    result = engine.predict(
        text=data['text'],
        profile_data=data['profile']
    )
    return jsonify(result)

if __name__ == '__main__':
    app.run(port=5000)
```

### Python Package

```python
# Install
pip install sherlock-scam-ai

# Use
from sherlock_scam_ai import RiskEngine

engine = RiskEngine()
result = engine.predict(text, profile)
```

---

## Performance Tips

1. **Batch Processing:** Process multiple profiles at once
2. **Caching:** Cache model loading
3. **Async:** Use async for I/O operations
4. **Vectorization:** Vectorize feature extraction
5. **GPU:** Use GPU for deep learning models (future)

---

## Contributing

To add new features:

1. Add function to appropriate module
2. Write docstring with parameters and returns
3. Add unit tests
4. Update this documentation
5. Submit pull request

---

**Happy coding! 🚀**
