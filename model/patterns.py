"""
Custom rules and patterns for SpaCy entity recognition.
Defines matcher rules for identifying specific cryptocurrencies.
"""
from spacy.pipeline import EntityRuler

CRYPTO_PATTERNS = [
    {"label": "CRYPTO", "pattern": [{"LOWER": "btc"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "bitcoin"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "eth"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "ethereum"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "sol"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "solana"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "usdt"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "tether"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "ada"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "cardano"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "doge"}]},
    {"label": "CRYPTO", "pattern": [{"LOWER": "dogecoin"}]},
]

def add_custom_rules(nlp):
    """
    Appends custom EntityRuler to the SpaCy pipeline.
    """
    if "entity_ruler" not in nlp.pipe_names:
        ruler = nlp.add_pipe("entity_ruler", before="ner")
    else:
        ruler = nlp.get_pipe("entity_ruler")
        
    ruler.add_patterns(CRYPTO_PATTERNS)
    return nlp
