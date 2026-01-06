# final_debug.py
import os
import sys

print("=" * 50)
print("FINAL DEBUG SESSION")
print("=" * 50)

# 1. Show current location
current_dir = os.getcwd()
print(f"📍 Current directory: {current_dir}")
print(f"📂 Contents: {os.listdir(current_dir)}")

# 2. Check models folder
models_path = os.path.join(current_dir, "models")
print(f"\n📁 Models folder: {models_path}")
print(f"   Exists: {os.path.exists(models_path)}")
if os.path.exists(models_path):
    print(f"   Contents: {os.listdir(models_path)}")
    
    # Check sentimentmodel.py content
    sm_path = os.path.join(models_path, "sentimentmodel.py")
    if os.path.exists(sm_path):
        print(f"\n📄 sentimentmodel.py exists!")
        with open(sm_path, 'r') as f:
            lines = f.readlines()
            print(f"   File size: {len(lines)} lines")
            # Show first 10 lines
            print("   First 10 lines:")
            for i, line in enumerate(lines[:10], 1):
                print(f"   {i:2}: {line.rstrip()}")

# 3. Check Python path
print(f"\n🐍 Python search path:")
for i, path in enumerate(sys.path[:5], 1):
    print(f"   {i}. {path}")
print("   ...")

# 4. Add current directory to path
sys.path.insert(0, current_dir)
print(f"\n➕ Added to path: {current_dir}")

# 5. Try import
print("\n" + "=" * 50)
print("ATTEMPTING IMPORT...")
print("=" * 50)

try:
    # Method 1: Direct import
    print("Method 1: from models.sentimentmodel import Sentiment_Model")
    from models.sentimentmodel import Sentiment_Model
    print("✅ SUCCESS!")
    
    # Test the class
    print("\n🧪 Testing class...")
    model = Sentiment_Model()
    print("✅ Object created!")
    
    # Check if predict exists
    if hasattr(model, 'predict'):
        print("✅ predict() method exists!")
        result = model.predict("Test message")
        print(f"✅ Predict works: {result}")
    else:
        print("❌ predict() method NOT found!")
        
except ImportError as e:
    print(f"❌ ImportError: {e}")
    
    # Try alternative imports
    print("\n🔄 Trying alternative imports...")
    
    # Method 2: Import module first
    try:
        import models.sentimentmodel as sm
        print(f"✅ Imported module: {sm}")
        print(f"   Module location: {sm.__file__}")
        
        # Check what's in the module
        print(f"   Contents: {dir(sm)}")
        if 'Sentiment_Model' in dir(sm):
            print("✅ Sentiment_Model found in module!")
        else:
            print("❌ Sentiment_Model NOT in module!")
            
    except Exception as e2:
        print(f"❌ Module import failed: {e2}")
        
except Exception as e:
    print(f"❌ Other error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 50)
print("DEBUG COMPLETE")
print("=" * 50)