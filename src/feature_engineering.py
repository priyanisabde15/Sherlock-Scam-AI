"""
Feature engineering utilities for extracting features from profiles and messages.
This is where the magic happens - turning text into numbers the model can understand.
"""

import re
import pandas as pd
import numpy as np

# Keywords I found by looking at actual scam messages online
# TODO: Add more keywords, maybe crowdsource this?
SUSPICIOUS_KEYWORDS = [
    "urgent", "free", "otp", "investment", "crypto", "click", "dm me",
    "verify", "suspended", "winner", "prize", "guaranteed", "limited time",
    "act now", "password", "account", "bitcoin", "money", "cash", "earn"
]

def extract_text_features(text):
    """Extract features from text content"""
    
    text_lower = text.lower()
    
    # Basic text stats - keeping it simple for now
    features = {
        'text_length': len(text),
        'num_words': len(text.split()),
        'num_exclamation': text.count('!'),  # Scammers love exclamation marks!
        'num_question': text.count('?'),
        'num_caps': sum(1 for c in text if c.isupper()),
        'num_emojis': len(re.findall(r'[^\w\s,]', text)),  # rough emoji count
        'has_url': int(bool(re.search(r'http[s]?://', text_lower))),
        'num_suspicious_words': sum(1 for keyword in SUSPICIOUS_KEYWORDS if keyword in text_lower)
    }
    
    return features

def extract_behavioral_features(row):
    """Extract behavioral features from profile data"""
    
    features = {}
    
    # Account age risk
    if 'account_age_days' in row:
        age = row['account_age_days']
        features['is_new_account'] = int(age < 30)
        features['is_very_new_account'] = int(age < 7)
    
    # Follower count risk
    if 'follower_count' in row:
        followers = row['follower_count']
        features['has_low_followers'] = int(followers < 50)
        features['has_very_low_followers'] = int(followers < 10)
    
    # Link count risk
    if 'num_links' in row:
        links = row['num_links']
        features['has_many_links'] = int(links > 2)
        features['has_excessive_links'] = int(links > 5)
    
    # Activity risk
    if 'messages_per_day' in row:
        msg_rate = row['messages_per_day']
        features['high_message_rate'] = int(msg_rate > 10)
        features['very_high_message_rate'] = int(msg_rate > 20)
    
    # Post count risk
    if 'post_count' in row:
        posts = row['post_count']
        features['has_few_posts'] = int(posts < 10)
    
    return features

def create_feature_dataframe(df):
    """Create feature dataframe from raw data"""
    
    features_list = []
    
    for idx, row in df.iterrows():
        features = {}
        
        # Extract text features
        if 'text' in row:
            text_features = extract_text_features(row['text'])
            features.update(text_features)
        
        # Extract behavioral features
        behavioral_features = extract_behavioral_features(row)
        features.update(behavioral_features)
        
        # Add original features
        for col in df.columns:
            if col not in ['text', 'profile_id', 'message_id', 'is_scam']:
                features[col] = row[col]
        
        features_list.append(features)
    
    return pd.DataFrame(features_list)

def get_suspicious_words(text):
    """Return list of suspicious words found in text"""
    
    text_lower = text.lower()
    found_words = []
    
    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in text_lower:
            found_words.append(keyword)
    
    return found_words

if __name__ == "__main__":
    # Test feature extraction
    sample_text = "🚨 URGENT! Free money! Click here NOW! Limited time offer! 💰"
    
    print("Sample text:", sample_text)
    print("\nText features:")
    print(extract_text_features(sample_text))
    
    print("\nSuspicious words found:")
    print(get_suspicious_words(sample_text))
