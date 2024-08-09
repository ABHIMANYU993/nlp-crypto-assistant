"""
Setup helper to ensure the required SpaCy model is downloaded.
"""
import sys
import subprocess
import spacy

MODEL_NAME = "en_core_web_sm"

def download_spacy_model():
    print(f"[NLP] Checking for SpaCy model: {MODEL_NAME}...")
    try:
        spacy.load(MODEL_NAME)
        print(f"[NLP] Model {MODEL_NAME} is already installed.")
    except OSError:
        print(f"[NLP] Model {MODEL_NAME} not found. Attempting download...")
        try:
            subprocess.check_call([sys.executable, "-m", "spacy", "download", MODEL_NAME])
            print(f"[NLP] Successfully downloaded {MODEL_NAME}.")
        except Exception as e:
            print(f"[NLP] Error downloading {MODEL_NAME}: {e}")
            sys.exit(1)

def verify_installation():
    """
    Performs verification by trying to load the model after setup.
    """
    try:
        spacy.load(MODEL_NAME)
        print(f"[NLP] Verification PASSED. Loaded model: {MODEL_NAME}")
        return True
    except Exception as e:
        print(f"[NLP] Verification FAILED: {e}")
        return False

if __name__ == "__main__":
    download_spacy_model()
    verify_installation()
