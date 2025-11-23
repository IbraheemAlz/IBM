#!/usr/bin/env python3
"""
Quick test script to verify FastAPI setup
"""
import sys
import subprocess

def check_import(module_name):
    """Check if a module can be imported"""
    try:
        __import__(module_name)
        return True, None
    except ImportError as e:
        return False, str(e)

def main():
    print("🧪 Testing FastAPI Setup\n")
    
    # Test imports
    modules = [
        ("fastapi", "FastAPI"),
        ("uvicorn", "Uvicorn"),
        ("pydantic", "Pydantic"),
        ("dotenv", "python-dotenv"),
    ]
    
    all_ok = True
    for module, name in modules:
        ok, error = check_import(module)
        if ok:
            print(f"✅ {name} installed")
        else:
            print(f"❌ {name} not installed: {error}")
            all_ok = False
    
    print()
    
    if not all_ok:
        print("❌ Some dependencies are missing. Run:")
        print("   pip install -r fastapi_requirements.txt")
        sys.exit(1)
    
    # Test main.py syntax
    print("📝 Checking main.py syntax...")
    result = subprocess.run(
        [sys.executable, "-m", "py_compile", "main.py"],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("✅ main.py syntax is valid")
    else:
        print(f"❌ main.py has syntax errors:\n{result.stderr}")
        sys.exit(1)
    
    print()
    print("✅ All tests passed!")
    print()
    print("Next steps:")
    print("1. Start the server: ./run_server.sh")
    print("2. Visit: http://localhost:8000/docs")
    print("3. Expose via Ngrok: ./expose_ngrok.sh")

if __name__ == "__main__":
    main()
