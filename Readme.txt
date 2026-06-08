# AI Voice Agent using LiveKit and Google AI

This project demonstrates how to build a real-time AI voice agent using LiveKit for audio/video communication and Google AI models for speech and language processing.

## Features

- Real-time voice interaction
- Speech-to-Text (STT)
- Large Language Model (LLM) responses
- Text-to-Speech (TTS)
- LiveKit room integration
- Google AI model support
- Secure API key management using environment variables

---

## Prerequisites

Before running this project, ensure you have:

- Python 3.10 or higher
- LiveKit Cloud account
- Google AI Studio account
- Git

---

## Required API Keys

### 1. LiveKit Credentials

Create a project in LiveKit and obtain:

- LiveKit URL
- LiveKit API Key
- LiveKit API Secret

### 2. Google AI Credentials

Create an API key from Google AI Studio.

Required:

- Google AI API Key

---

## Project Structure

```text
ai-agent/
│
├── agent.py
├── requirements.txt
├── .env
├── README.md
└── utils/
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/ai-agent.git

cd ai-agent
```

### Create Virtual Environment

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
LIVEKIT_URL=wss://your-livekit-url.livekit.cloud

LIVEKIT_API_KEY=your_livekit_api_key

LIVEKIT_API_SECRET=your_livekit_api_secret

GOOGLE_API_KEY=your_google_api_key
```

---

## Example Requirements

```txt
livekit-agents
livekit
google-generativeai
python-dotenv
asyncio
```

Install manually:

```bash
pip install livekit-agents livekit google-generativeai python-dotenv
```

---

## Sample Code

```python
import os
from dotenv import load_dotenv

load_dotenv()

LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

print("Configuration Loaded Successfully")
```

---

## Running the Agent

```bash
python agent.py
```

If everything is configured correctly, the AI agent will connect to the LiveKit room and begin processing user interactions.

---

## Security Best Practices

- Never commit `.env` files to GitHub.
- Add `.env` to `.gitignore`.
- Rotate API keys periodically.
- Use environment variables in production deployments.

Example `.gitignore`:

```gitignore
.env
venv/
__pycache__/
```

---

## Troubleshooting

### Invalid API Key

Verify:

```env
GOOGLE_API_KEY=your_valid_key
```

### LiveKit Connection Failed

Verify:

```env
LIVEKIT_URL=wss://your-project.livekit.cloud
```

Check that API Key and Secret match your LiveKit project.

### Missing Package Error

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Technologies Used

- Python
- LiveKit
- Google Generative AI
- WebRTC
- AsyncIO

---

## Future Enhancements

- Multi-language support
- Conversation memory
- RAG (Retrieval-Augmented Generation)
- Database integration
- Custom voice cloning
- Web dashboard

---

## License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files.