"""
Train the NLP scam detection model using TF-IDF + Logistic Regression.

Keeping it simple with Logistic Regression - tried fancier models but this
works well enough and trains super fast. Perfect for a hackathon!
"""

import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import joblib

def load_data():
    """Load training data from CSV files"""
    
    profiles_path = Path('data/sample_profiles.csv')
    messages_path = Path('data/sample_messages.csv')
    
    # Load profiles
    if profiles_path.exists():
        profiles_df = pd.read_csv(profiles_path)
        print(f"✅ Loaded {len(profiles_df)} profiles")
    else:
        print("❌ Profiles data not found. Run data_loader.py first!")
        return None, None
    
    # Load messages (optional)
    if messages_path.exists():
        messages_df = pd.read_csv(messages_path)
        print(f"✅ Loaded {len(messages_df)} messages")
        
        # Combine datasets
        combined_df = pd.concat([
            profiles_df[['text', 'is_scam']],
            messages_df[['text', 'is_scam']]
        ], ignore_index=True)
    else:
        combined_df = profiles_df[['text', 'is_scam']]
    
    print(f"📊 Total samples: {len(combined_df)}")
    print(f"   Scam: {combined_df['is_scam'].sum()} ({combined_df['is_scam'].mean():.1%})")
    print(f"   Normal: {len(combined_df) - combined_df['is_scam'].sum()}")
    
    return combined_df['text'], combined_df['is_scam']

def train_model(X, y):
    """Train TF-IDF + Logistic Regression model"""
    
    print("\n🔄 Training model...")
    print("(Grab a coffee, this takes about 30 seconds...)")
    
    # Split data - 80/20 split is pretty standard
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples")
    
    # Create TF-IDF vectorizer - these params worked well in my experiments
    vectorizer = TfidfVectorizer(
        max_features=1000,  # keeping it reasonable
        ngram_range=(1, 2),  # unigrams and bigrams catch more patterns
        min_df=2,  # ignore super rare words
        stop_words='english'  # remove common words like "the", "a", etc.
    )
    
    # Fit and transform training data
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    
    print(f"TF-IDF features: {X_train_tfidf.shape[1]}")
    
    # Train Logistic Regression
    model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight='balanced'  # Handle class imbalance
    )
    
    model.fit(X_train_tfidf, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_tfidf)
    y_pred_proba = model.predict_proba(X_test_tfidf)[:, 1]
    
    print("\n📊 Model Performance:")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Normal', 'Scam']))
    
    print("\nConfusion Matrix:")
    cm = confusion_matrix(y_test, y_pred)
    print(f"True Negatives: {cm[0][0]}, False Positives: {cm[0][1]}")
    print(f"False Negatives: {cm[1][0]}, True Positives: {cm[1][1]}")
    
    auc_score = roc_auc_score(y_test, y_pred_proba)
    print(f"\nROC-AUC Score: {auc_score:.3f}")
    
    return model, vectorizer

def save_model(model, vectorizer):
    """Save trained model and vectorizer"""
    
    models_dir = Path('models')
    models_dir.mkdir(exist_ok=True)
    
    model_path = models_dir / 'scam_model.pkl'
    vectorizer_path = models_dir / 'vectorizer.pkl'
    
    joblib.dump(model, model_path)
    joblib.dump(vectorizer, vectorizer_path)
    
    print(f"\n✅ Model saved to {model_path}")
    print(f"✅ Vectorizer saved to {vectorizer_path}")

def main():
    """Main training pipeline"""
    
    print("🕵️ Sherlock Scam AI - Model Training\n")
    
    # Load data
    X, y = load_data()
    
    if X is None:
        return
    
    # Train model
    model, vectorizer = train_model(X, y)
    
    # Save model
    save_model(model, vectorizer)
    
    print("\n✨ Training complete!")
    print("\n💡 Next steps:")
    print("   Run: streamlit run src/app.py")

if __name__ == "__main__":
    main()
