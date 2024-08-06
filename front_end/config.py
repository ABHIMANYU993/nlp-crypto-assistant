# config.py - Configurations for audio capture hardware
AUDIO_SAMPLE_RATE = 16000
AUDIO_CHUNK_SIZE = 1024
CAPTURE_TIMEOUT_SECONDS = 5
MAX_PHRASE_DURATION_SECONDS = 10
CALIBRATION_DURATION_SECONDS = 2.0

# Dynamic thresholds settings
DYNAMIC_ENERGY_THRESHOLD = True
DYNAMIC_ENERGY_ADJUSTMENT_RATIO = 1.5
MIN_ENERGY_THRESHOLD = 50.0

class AmbientNoiseConfig:
    """
    Configuration class to hold ambient sound filtering settings.
    Helps isolate background static from the live audio stream.
    """
    def __init__(self, calibration_time=CALIBRATION_DURATION_SECONDS, dynamic_adjust=DYNAMIC_ENERGY_THRESHOLD):
        self.calibration_time = calibration_time
        self.dynamic_adjust = dynamic_adjust
        self.adjustment_ratio = DYNAMIC_ENERGY_ADJUSTMENT_RATIO
        self.min_threshold = MIN_ENERGY_THRESHOLD
