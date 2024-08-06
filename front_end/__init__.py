"""
Front-end components for speech capture and conversion.
Provides interface with system microphone and Google Web Speech API.

Usage:
    from front_end.audio_capture import AudioCaptureEngine
    engine = AudioCaptureEngine()
    engine.calibrate_microphone()
    audio = engine.capture_live_audio()
    text = engine.transcribe_audio(audio)
"""
__version__ = "1.0.0"
__author__ = "ABHIMANYU993"
__email__ = "abhimanyubadiger1001@gmail.com"
