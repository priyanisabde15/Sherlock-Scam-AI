"""
Quick setup script for Sherlock Scam AI
"""

import subprocess
import sys
from pathlib import Path

def run_command(cmd, description):
    """Run a command and print status"""
    print(f"\n{'='*60}")
    print(f"🔄 {description}")
    print(f"{'='*60}")
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✅ {description} - SUCCESS")
        if result.stdout:
            print(result.stdout)
    else:
        print(f"❌ {description} - FAILED")
        if result.stderr:
            print(result.stderr)
        return False
    
    return True

def main():
    print("🕵️ Sherlock Scam AI - Setup Script")
    print("="*60)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}")
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        return
    
    # Generate sample data
    if not run_command("python src/data_loader.py", "Generating sample data"):
        return
    
    # Train model
    if not run_command("python src/train_model.py", "Training ML model"):
        return
    
    print("\n" + "="*60)
    print("✨ Setup complete!")
    print("="*60)
    print("\n💡 Next steps:")
    print("   1. Run the dashboard: streamlit run src/app.py")
    print("   2. Open browser at: http://localhost:8501")
    print("\n🎉 Happy scam hunting!")

if __name__ == "__main__":
    main()
