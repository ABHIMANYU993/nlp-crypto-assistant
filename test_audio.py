# test_audio.py - Basic verification for voice capture
import sys
from front_end.audio_capture import AudioCaptureEngine

def main():
    print("Initializing Audio Capture Test...")
    engine = AudioCaptureEngine()
    if not engine.microphone:
        print("Microphone not available. Exiting test.")
        sys.exit(1)
        
    print("Calibrating ambient sound levels...")
    success = engine.calibrate_microphone(calibration_duration=3.0)
    print(f"Calibration status: {success}")
    
    print("Testing capture (please speak standard phrase)...")
    audio = engine.capture_live_audio()
    if audio:
        print("Capture successful.")
    else:
        print("Capture failed.")

if __name__ == "__main__":
    main()
