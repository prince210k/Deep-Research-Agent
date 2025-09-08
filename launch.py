#!/usr/bin/env python3
"""
Deep Research Agent Launcher
Simple script to launch the research agent with configuration validation
"""

import sys
import os
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_env_file():
    """Check if .env file exists"""
    env_path = Path(".env")
    if not env_path.exists():
        print("❌ Error: .env file not found")
        print("📝 Please copy .env.template to .env and fill in your API keys")
        print("💡 Example: cp .env.template .env")
        return False
    print("✅ Environment file found")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import gradio
        import openai
        import requests
        import pydantic
        print("✅ Required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Error: Missing required package - {e.name}")
        print("📦 Please install requirements: pip install -r Requirements.txt")
        return False

def validate_api_keys():
    """Validate that required API keys are present"""
    from dotenv import load_dotenv
    load_dotenv()
    
    required_keys = ["GEMINI_API_KEY", "SERPER_API_KEY"]
    missing_keys = []
    
    for key in required_keys:
        if not os.getenv(key):
            missing_keys.append(key)
    
    if missing_keys:
        print(f"❌ Error: Missing required API keys: {', '.join(missing_keys)}")
        print("🔑 Please add these to your .env file")
        return False
    
    print("✅ Required API keys are configured")
    return True

def main():
    """Main launcher function"""
    print("🚀 Deep Research Agent Launcher")
    print("=" * 50)
    
    # Run all checks
    checks = [
        ("Python Version", check_python_version),
        ("Environment File", check_env_file),
        ("Dependencies", check_dependencies),
        ("API Keys", validate_api_keys)
    ]
    
    for check_name, check_func in checks:
        print(f"\n🔍 Checking {check_name}...")
        if not check_func():
            print(f"\n❌ Startup failed at: {check_name}")
            print("Please fix the above issues and try again.")
            sys.exit(1)
    
    print("\n✅ All checks passed!")
    print("🚀 Launching Deep Research Agent...")
    print("🌐 The interface will open in your browser")
    print("⏹️  Press Ctrl+C to stop the application")
    print("=" * 50)
    
    try:
        # Launch the main application
        subprocess.run([sys.executable, "deep_research.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Goodbye! Deep Research Agent stopped.")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error launching application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
