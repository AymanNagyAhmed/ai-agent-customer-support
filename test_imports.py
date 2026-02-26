import sys
print("Testing imports...")

try:
    from app import app
    print("✓ App imported successfully")
except Exception as e:
    print(f"✗ App import failed: {e}")
    sys.exit(1)

try:
    from services.ml_service import predict_ml
    print("✓ ML service imported")
except Exception as e:
    print(f"✗ ML service import failed: {e}")
    sys.exit(1)

try:
    from services.nlp_service import analysis_sentiment
    print("✓ NLP service imported")
except Exception as e:
    print(f"✗ NLP service import failed: {e}")
    sys.exit(1)

try:
    from services.rag_service import get_rag_system
    print("✓ RAG service imported")
except Exception as e:
    print(f"✗ RAG service import failed: {e}")
    sys.exit(1)

print("\nAll imports successful! The app is ready to run.")
print("\nTo start the server, run:")
print('  uvicorn app:app --reload')
