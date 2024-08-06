"""
CLI entrypoint to test the live transcription layer.
"""
from front_end.audio_capture import AudioCaptureEngine

def run_transcriber():
    engine = AudioCaptureEngine()
    engine.calibrate_microphone()
    
    print("Beginning transcription CLI loop. Press Ctrl+C to exit.")
    while True:
        try:
            audio = engine.capture_live_audio()
            if audio:
                text = engine.transcribe_audio(audio)
                print(f"Recognized: {text}")
        except KeyboardInterrupt:
            print("\nExiting transcription CLI.")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    run_transcriber()
