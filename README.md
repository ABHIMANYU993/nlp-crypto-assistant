# NLP-Driven Cryptocurrency Assistant

An asynchronous Natural Language Processing pipeline that processes live spoken commands into structured, validated cryptocurrency transaction payloads, and logs them in an immutable database.

---

## 🌟 Key Features
- **Real-Time Audio Capture**: Leverages SpeechRecognition and PyAudio to capture spoken commands continuously.
- **Ambient Noise Calibration**: Automated noise filtering to ensure precise speech recognition in diverse audio environments.
- **Asynchronous Intent Engine**: Parallel execution pipeline utilizing SpaCy NLP to interpret commands such as *"Send 2 BTC to Alice"*.
- **Semantic Entity Extraction**: Custom EntityRuler parser configured to extract transaction details (Amount, Crypto token, Recipient).
- **Secure Immutable Database**: Staged logs are saved using PyMongo to a MongoDB instance configured with JSON schema validation rules.
- **Fault Tolerance**: Automatic reconnection retries using exponential backoff to handle network and database outages.

---

## 📂 Repository Layout
```
nlp-crypto-assistant/
│
├── main.py              # Central orchestrator coordinating audio queue and NLP parsing.
├── run.py               # Main CLI execution launcher.
├── requirements.txt     # Complete Python package requirements.
│
├── front_end/           # Speech capture and raw speech-to-text pipeline.
│   ├── __init__.py
│   ├── audio_capture.py # Audio recording and Google Speech transcription.
│   └── cli.py           # Verification CLI script.
│
├── model/               # Intent matching and entity extraction.
│   ├── __init__.py
│   ├── nlp_engine.py    # SpaCy pipeline loading and semantic parsing.
│   ├── patterns.py      # Custom regex patterns for cryptocurrency names.
│   ├── test_nlp.py      # Unit tests for text command parsing.
│   └── benchmark.py     # Latency performance benchmarks.
│
├── back_end/            # Secure database configuration and storage.
│   ├── __init__.py
│   ├── db.py            # MongoDB connection interface and immutability settings.
│   ├── models.py        # Pydantic schemas and UUID payload constructor.
│   └── test_db.py       # Integration tests for database connectivity.
│
└── docs/                # Architecture diagrams and system documents.
    ├── architecture.md
    └── api.md
```

---

## ⚙️ Environment Setup & Installation

### 1. Pre-requisites
Ensure you have Python 3.10+ installed. PyAudio compiles against system audio APIs:
- **Fedora/RHEL**: `sudo dnf install portaudio-devel redhat-rpm-config gcc`
- **Ubuntu/Debian**: `sudo apt install portaudio19-dev python3-dev build-essential`
- **Arch Linux**: `sudo pacman -S portaudio gcc`

### 2. Virtual Environment Setup
```bash
python -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. NLP Model Download
```bash
python -m model.setup_models
```

---

## 🚀 Running the Assistant
To launch the full orchestrator:
1. Ensure your MongoDB instance is running locally (`mongodb://localhost:27017`) or export a custom URI:
   ```bash
   export MONGO_URI="mongodb://your-username:your-password@your-host:27017"
   ```
2. Execute the runner:
   ```bash
   python run.py
   ```
3. Command syntax example:
   - *"Send 3.5 BTC to Alice"*
   - *"Please transfer 1.2 ether to John"*

---

## 🧪 Testing and Verification
Unit tests are included to verify parsing logic:
```bash
python -m unittest model/test_nlp.py
```
To run the database integration test:
```bash
python back_end/test_db.py
```
To verify the NLP parser speed:
```bash
python model/benchmark.py
```
