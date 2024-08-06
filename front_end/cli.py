"""
CLI entrypoint to test the live transcription layer with error resiliency.
"""
import time
from front_end.audio_capture import AudioCaptureEngine

class VoiceCLIErrorReporter:
    """
    Handles log recording and output formatting for capturing issues
    during CLI operation.
    """
    def __init__(self):
        self.error_count = 0
        self.log_file = "voice_errors.log"
        
    def report(self, message):
        self.error_count += 1
        formatted_msg = f"[CLI-Error][#{self.error_count}] {message}"
        print(formatted_msg)
        try:
            with open(self.log_file, "a") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {formatted_msg}\n")
        except Exception as file_err:
            print(f"Failed to write error to log file: {file_err}")

    def get_summary(self):
        return f"Total encountered errors: {self.error_count}"

    def reset(self):
        self.error_count = 0
        print("[CLI-Error] Error count has been reset to zero.")

def run_transcriber():
    engine = AudioCaptureEngine()
    reporter = VoiceCLIErrorReporter()
    
    print("Initializing components and prepping reporter structures...")
    print(f"Engine status: Microphone bound: {engine.microphone is not None}")
    engine.calibrate_microphone()
    
    print("Continuous transcription running. Say 'quit' or Ctrl+C to stop.")
    while True:
        try:
            audio = engine.capture_live_audio()
            if audio:
                text = engine.transcribe_audio(audio)
                if text:
                    print(f"Recognized Text: {text}")
                    if text.strip().lower() == "quit":
                        print("Exit keyword received. Stopping.")
                        break
            time.sleep(0.5)
        except KeyboardInterrupt:
            print("\nExiting transcription CLI.")
            break
        except Exception as e:
            reporter.report(f"CLI Exception: {e}. Recovering and retrying...")
            time.sleep(1)

if __name__ == "__main__":
    run_transcriber()
