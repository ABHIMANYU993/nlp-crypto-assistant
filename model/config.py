# model_config.py - Configurations for NLP Engine
SPACY_MODEL = "en_core_web_sm"
ACTION_VERBS = {"send", "transfer", "pay", "give", "wire", "deposit", "stage"}
CONFIDENCE_THRESHOLD = 0.85
DEBUG_NLP_PIPELINE = True

class PipelineSetupConfig:
    """
    Holds optimization settings for inference times and disables
    lemmatizer/tagger layers if requested.
    """
    def __init__(self, use_gpu=False, debug_mode=DEBUG_NLP_PIPELINE):
        self.use_gpu = use_gpu
        self.debug_mode = debug_mode
        self.action_verbs = ACTION_VERBS
        self.threshold = CONFIDENCE_THRESHOLD
