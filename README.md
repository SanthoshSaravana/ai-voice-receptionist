# 🤖 AI Voice Receptionist

An AI-powered voice receptionist that handles phone-like conversations automatically — listens to the customer, understands their request, responds in a realistic human voice, and saves the full conversation to Google Sheets.

---

## 🎯 What It Does

- 🎤 **Listens** to the customer using a microphone
- 🧠 **Understands** and generates intelligent replies using Groq + LLaMA 3.3
- 🔊 **Speaks** back in a realistic AI voice using ElevenLabs
- 💬 **Remembers** the full conversation history
- 📄 **Saves** every call summary to Google Sheets automatically
- 🐳 **Runs on any machine** using Docker
- ☸️ **Scales automatically** using Kubernetes

---

## 🏗️ Architecture

```
Customer Speaks
      ↓
🎤 Whisper (Speech to Text)
      ↓
🧠 Groq + LLaMA 3.3 (AI Brain)
      ↓
🔊 ElevenLabs (Text to Speech)
      ↓
Customer Hears Response
      ↓
📄 Google Sheets (Call Summary Saved)
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| Whisper (OpenAI) | Speech to Text conversion |
| Groq + LLaMA 3.3 | AI brain — understands and responds |
| ElevenLabs | Realistic Text to Speech voice |
| Google Sheets API | Cloud storage for call logs |
| pygame | Audio playback inside Python |
| python-dotenv | Secure API key management |
| Docker | Containerization — runs on any machine |
| Kubernetes | Orchestration — scales automatically |

---

## 📁 Project Structure

```
ai-voice-receptionist/
├── .venv/                  ← isolated Python environment
├── .env                    ← secure API keys (not pushed to GitHub)
├── credentials.json        ← Google Cloud access (not pushed to GitHub)
├── receptionist.py         ← main controller file
├── stt.py                  ← Speech to Text module
├── tts.py                  ← Text to Speech module
├── memory.py               ← conversation history manager
├── storage.py              ← Google Sheets integration
├── requirements.txt        ← all Python dependencies
├── Dockerfile              ← Docker container configuration
├── deployment.yaml         ← Kubernetes deployment config
└── README.md               ← project documentation
```

---

## ⚙️ How Each Module Works

### 🎤 `stt.py` — Speech to Text
- Records customer voice from microphone using `sounddevice`
- Saves recording as `input.wav` using `scipy`
- Whisper AI transcribes voice to text
- Returns transcribed text to main program

### 🔊 `tts.py` — Text to Speech
- Receives AI reply text
- Sends to ElevenLabs API for voice generation
- Downloads realistic voice audio as MP3
- Plays audio using `pygame` — no media player needed

### 💬 `memory.py` — Conversation Memory
- Stores full conversation as list of dictionaries
- Each message has `role` (user/assistant/system) and `content`
- Sends entire history to Groq so AI remembers context
- Clears memory after call ends

### 📄 `storage.py` — Google Sheets Storage
- Connects to Google Sheets using service account credentials
- Saves every message with timestamp, role, and content
- Skips system prompt — only saves real conversation
- Creates permanent call log for every call

### 🎯 `receptionist.py` — Main Controller
- Imports and connects all modules
- Sets AI behavior using system prompt
- Greets customer when call starts
- Runs continuous loop: listen → think → speak
- Detects ending words (bye, goodbye, thank you)
- Saves conversation and ends call cleanly

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Docker Desktop
- Minikube
- kubectl

### 1. Clone the repository
```bash
git clone https://github.com/SanthoshSaravana/ai-voice-receptionist
cd ai-voice-receptionist
```

### 2. Create virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the project root:
```
GROQ_API_KEY=your-groq-api-key
ELEVENLABS_API_KEY=your-elevenlabs-api-key
```

### 5. Set up Google Sheets
- Create a Google Cloud project
- Enable Google Sheets API and Google Drive API
- Create a service account and download `credentials.json`
- Create a Google Sheet and share it with the service account email
- Add the Sheet ID to `storage.py`

### 6. Run the application
```bash
python receptionist.py
```

---

## 🐳 Docker Setup

### Build the image
```bash
docker build -t ai-receptionist .
```

### Run the container
```bash
docker run -it --device /dev/snd ai-receptionist
```

---

## ☸️ Kubernetes Setup

### Start Minikube
```bash
minikube start --driver=docker
```

### Load Docker image
```bash
minikube image load ai-receptionist:latest --daemon
```

### Create secrets
```bash
kubectl create secret generic ai-secrets \
  --from-literal=GROQ_API_KEY=your-groq-key \
  --from-literal=ELEVENLABS_API_KEY=your-elevenlabs-key
```

### Deploy
```bash
kubectl apply -f deployment.yaml
```

### Check pods
```bash
kubectl get pods
```

---

## 🔑 API Keys Required

| API | Where to get | Free? |
|---|---|---|
| Groq API | [console.groq.com](https://console.groq.com) 
| ElevenLabs | [elevenlabs.io](https://elevenlabs.io)
| Google Sheets | [console.cloud.google.com](https://console.cloud.google.com) 

---

## 🔒 Security

- API keys stored in `.env` file — never pushed to GitHub
- Google credentials stored in `credentials.json` — never pushed to GitHub
- Kubernetes secrets used for secure key management in production
- `.gitignore` configured to exclude all sensitive files

---

## 🔮 Future Improvements

- [ ] Voice Activity Detection (VAD) — auto stop when customer stops talking
- [ ] Web dashboard for call management and analytics
- [ ] Appointment booking with Google Calendar integration
- [ ] Multiple language support using multilingual Whisper
- [ ] Real phone call integration using Twilio API
- [ ] Deploy to Google Kubernetes Engine (GKE) for production

---

## 📊 Key Concepts Demonstrated

- LLM API integration (Groq + LLaMA 3.3)
- Speech AI — STT (Whisper) and TTS (ElevenLabs)
- Conversation memory management
- Cloud storage integration (Google Sheets API)
- Modular Python architecture
- Secure API key management
- Docker containerization
- Kubernetes orchestration
- Virtual environment setup

---

## 👨‍💻 Author

**Santhosh Saravanana Sundaram**

- GitHub: [@yourusername](https://github.com/SanthoshSaravana)
- LinkedIn: [your-linkedin](https://www.linkedin.com/in/santhosh-saravana-sundaram-a5a61620b/)

---

## 📄 License

This project is licensed under the MIT License.
