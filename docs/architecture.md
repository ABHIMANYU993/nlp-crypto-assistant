# NLP Crypto Assistant System Architecture

This document describes the high-level architecture of the NLP-Driven Cryptocurrency Assistant.

## Workflow
1. **Audio Capture Layer**: PyAudio captures sound from the microphone.
2. **Transcription Layer**: SpeechRecognition maps the sound wave to a text string.
3. **Intent Recognition (NLP Engine)**: SpaCy parses the text to find keywords.
4. **Entity Extraction**: EntityRuler maps variables like Recipient, Amount, and Crypto.
5. **Secure Database Layer**: PyMongo writes the structured payload into MongoDB.

```mermaid
graph TD
    A[User Voice] --> B[AudioCaptureEngine]
    B --> C[Google Speech Recognition]
    C --> D[NLPPipeline]
    D --> E[Custom EntityRuler]
    E --> F[DatabaseClient]
    F --> G[(MongoDB Collection)]
```
