"""
Generate synthetic social media profile and message data for training.
Run this script to create sample CSV files if they don't exist.

Note: This is all fake data - no real user info here!
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path

# Scam keywords and phrases - collected from various sources online
SCAM_KEYWORDS = [
    "urgent", "free money", "click here", "dm me", "investment opportunity",
    "crypto", "bitcoin", "guaranteed returns", "limited time", "act now",
    "verify your account", "suspended", "otp", "password reset", "winner",
    "congratulations", "claim your prize", "risk free", "double your money",
    "work from home", "easy money", "no experience needed"
]

# Normal phrases that regular people actually use
NORMAL_PHRASES = [
    "love photography", "coffee enthusiast", "travel blogger", "fitness journey",
    "software engineer", "proud parent", "book lover", "music fan",
    "foodie", "nature lover", "artist", "entrepreneur", "student",
    "just sharing my thoughts", "living my best life", "grateful for everything",
    "follow for daily inspiration", "passionate about technology"
]

def generate_scam_text():
    """Generate scam-like text"""
    templates = [
        f"🚨 URGENT! {np.random.choice(SCAM_KEYWORDS)}! Click link in bio NOW! Limited time offer! 💰",
        f"Hey! {np.random.choice(SCAM_KEYWORDS)}. DM me for details. Fast money guaranteed! 🤑",
        f"⚠️ Your account needs verification! {np.random.choice(SCAM_KEYWORDS)}. Act immediately!",
        f"Congratulations! You won! {np.random.choice(SCAM_KEYWORDS)}. Click here to claim 🎁",
        f"Investment opportunity! {np.random.choice(SCAM_KEYWORDS)}. 100% returns guaranteed! 📈"
    ]
    return np.random.choice(templates)

def generate_normal_text():
    """Generate normal user text"""
    templates = [
        f"{np.random.choice(NORMAL_PHRASES)}. Check out my latest posts!",
        f"Just a regular person who loves {np.random.choice(NORMAL_PHRASES).lower()}. Welcome to my page!",
        f"{np.random.choice(NORMAL_PHRASES)} | Sharing my journey with you all ✨",
        f"Hi! I'm into {np.random.choice(NORMAL_PHRASES).lower()}. Let's connect!",
        f"{np.random.choice(NORMAL_PHRASES)}. Thanks for stopping by! 😊"
    ]
    return np.random.choice(templates)

def generate_profiles(n_samples=1000, scam_ratio=0.3):
    """Generate synthetic profile dataset"""
    
    n_scam = int(n_samples * scam_ratio)
    n_normal = n_samples - n_scam
    
    profiles = []
    
    # Generate scam profiles
    for i in range(n_scam):
        profile = {
            'profile_id': f'scam_{i}',
            'text': generate_scam_text(),
            'account_age_days': np.random.randint(1, 60),  # New accounts
            'follower_count': np.random.randint(0, 100),   # Low followers
            'post_count': np.random.randint(1, 20),        # Few posts
            'num_links': np.random.randint(2, 8),          # Many links
            'messages_per_day': np.random.uniform(10, 50), # High activity
            'is_scam': 1
        }
        profiles.append(profile)
    
    # Generate normal profiles
    for i in range(n_normal):
        profile = {
            'profile_id': f'normal_{i}',
            'text': generate_normal_text(),
            'account_age_days': np.random.randint(30, 2000),  # Older accounts
            'follower_count': np.random.randint(50, 5000),    # More followers
            'post_count': np.random.randint(20, 500),         # More posts
            'num_links': np.random.randint(0, 2),             # Few links
            'messages_per_day': np.random.uniform(0.5, 5),    # Normal activity
            'is_scam': 0
        }
        profiles.append(profile)
    
    df = pd.DataFrame(profiles)
    return df.sample(frac=1).reset_index(drop=True)  # Shuffle

def generate_messages(n_samples=500, scam_ratio=0.3):
    """Generate synthetic message dataset"""
    
    n_scam = int(n_samples * scam_ratio)
    n_normal = n_samples - n_scam
    
    messages = []
    
    # Generate scam messages
    for i in range(n_scam):
        message = {
            'message_id': f'msg_scam_{i}',
            'text': generate_scam_text(),
            'num_links': np.random.randint(1, 5),
            'has_urgency': 1,
            'is_scam': 1
        }
        messages.append(message)
    
    # Generate normal messages
    for i in range(n_normal):
        message = {
            'message_id': f'msg_normal_{i}',
            'text': generate_normal_text(),
            'num_links': np.random.randint(0, 1),
            'has_urgency': 0,
            'is_scam': 0
        }
        messages.append(message)
    
    df = pd.DataFrame(messages)
    return df.sample(frac=1).reset_index(drop=True)  # Shuffle

def main():
    """Generate and save sample datasets"""
    
    # Create data directory if it doesn't exist
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    
    print("🔄 Generating synthetic data...")
    print("(This might take a few seconds...)")
    
    # Generate profiles - using 1000 samples, 30% scam ratio seemed reasonable
    profiles_df = generate_profiles(n_samples=1000, scam_ratio=0.3)
    profiles_path = data_dir / 'sample_profiles.csv'
    profiles_df.to_csv(profiles_path, index=False)
    print(f"✅ Generated {len(profiles_df)} profiles → {profiles_path}")
    print(f"   Scam: {profiles_df['is_scam'].sum()}, Normal: {len(profiles_df) - profiles_df['is_scam'].sum()}")
    
    # Generate messages
    messages_df = generate_messages(n_samples=500, scam_ratio=0.3)
    messages_path = data_dir / 'sample_messages.csv'
    messages_df.to_csv(messages_path, index=False)
    print(f"✅ Generated {len(messages_df)} messages → {messages_path}")
    print(f"   Scam: {messages_df['is_scam'].sum()}, Normal: {len(messages_df) - messages_df['is_scam'].sum()}")
    
    print("\n✨ Data generation complete!")
    print("💡 Tip: You can regenerate this anytime by running this script again")

if __name__ == "__main__":
    main()
