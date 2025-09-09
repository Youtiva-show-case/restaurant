#!/usr/bin/env python3
"""
Simple script to create a .env file for the restaurant dashboard
"""

import os
from pathlib import Path

def create_env_file():
    """Create a .env file with OpenAI API key template"""
    env_path = Path(".env")
    
    if env_path.exists():
        print("❌ .env file already exists!")
        print(f"📁 Location: {env_path.absolute()}")
        
        # Check if it has the API key
        with open(env_path, 'r') as f:
            content = f.read()
            if "OPENAI_API_KEY=" in content and "your_openai_api_key_here" not in content:
                print("✅ API key appears to be set")
            else:
                print("⚠️  API key not properly set")
        return
    
    # Create .env file
    env_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Instructions:
# 1. Replace 'your_openai_api_key_here' with your actual OpenAI API key
# 2. Get your API key from: https://platform.openai.com/api-keys
# 3. Keep this file secure and never commit it to version control
"""
    
    try:
        with open(env_path, 'w') as f:
            f.write(env_content)
        
        print("✅ Created .env file successfully!")
        print(f"📁 Location: {env_path.absolute()}")
        print("\n📝 Next steps:")
        print("1. Get your OpenAI API key from: https://platform.openai.com/api-keys")
        print("2. Edit the .env file and replace 'your_openai_api_key_here' with your actual API key")
        print("3. Save the file and restart your Streamlit app")
        
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")

if __name__ == "__main__":
    print("🔧 Restaurant Dashboard - .env File Creator")
    print("=" * 50)
    create_env_file()
