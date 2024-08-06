"""
Audio Capture Layer for NLP Crypto Assistant.
Handles continuous microphone stream capture and basic setup.
"""
import time
import speech_recognition as sr

SAMPLE_RATE = 16000
CHUNK_SIZE = 1024
DEFAULT_TIMEOUT = 5
PHRASE_TIME_LIMIT = 10

class AudioCaptureEngine:
    """
    AudioCaptureEngine interfaces directly with the hardware microphone using the PyAudio
    and SpeechRecognition wrappers. It provides methods for recording live sound waves,
    calibrating the microphone for ambient noise, and converting the raw audio stream
    into plain text transcriptions via Google's Web Speech API.
    """
    def __init__(self, sample_rate=SAMPLE_RATE, chunk_size=CHUNK_SIZE):
        self.sample_rate = sample_rate
        self.chunk_size = chunk_size
        self.recognizer = sr.Recognizer()
        self.microphone = None
        
        try:
            self.microphone = sr.Microphone(
                sample_rate=self.sample_rate,
                chunk_size=self.chunk_size
            )
            print("[Audio] Microphone interface successfully bound.")
        except Exception as e:
            print(f"Warning: Microphone initialization failed: {e}")

    def capture_live_audio(self):
        """
        Listens to the microphone input and returns raw audio data.
        Blocks until phrase is completed.
        """
        if not self.microphone:
            raise RuntimeError("Microphone interface is not initialized.")
            
        print("[Audio] Listening for command...")
        with self.microphone as source:
            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=DEFAULT_TIMEOUT,
                    phrase_time_limit=PHRASE_TIME_LIMIT
                )
                print("[Audio] Captured voice input successfully.")
                return audio
            except sr.WaitTimeoutError:
                print("[Audio] Listening timed out. No speech detected.")
                return None
            except Exception as e:
                print(f"[Audio] Error capturing audio: {e}")
                return None

    def calibrate_microphone(self, calibration_duration=2.0):
        """
        Adjusts the recognizer's sensitivity for ambient noise.
        """
        if not self.microphone:
            print("[Audio] Calibration skipped: microphone unavailable.")
            return False
            
        print(f"[Audio] Calibrating for ambient noise ({calibration_duration}s)...")
        with self.microphone as source:
            try:
                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=calibration_duration
                )
                print(f"[Audio] Calibration complete. Energy threshold set to: {self.recognizer.energy_threshold:.2f}")
                return True
            except Exception as e:
                print(f"[Audio] Calibration error: {e}")
                return False

    def transcribe_audio(self, audio):
        """
        Converts captured audio data to plain text using Google Web Speech API.
        Includes robust exception handlers.
        """
        if not audio:
            return ""
            
        print("[Audio] Sending audio to transcription engine...")
        try:
            transcription = self.recognizer.recognize_google(audio)
            print(f"[Audio] Transcription result: '{transcription}'")
            return transcription
        except sr.UnknownValueError:
            print("[Audio] Error: Google Speech Recognition could not understand the audio.")
            return ""
        except sr.RequestError as e:
            print(f"[Audio] Error: Could not request results from Google Speech Recognition service; {e}")
            return ""
        except Exception as e:
            print(f"[Audio] Unexpected error in transcription: {e}")
            return ""
