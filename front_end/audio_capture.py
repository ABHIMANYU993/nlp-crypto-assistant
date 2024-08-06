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
