# 👧🏼 Dora - AI Assistant with Speech Recognition & Computer Vision

A sophisticated AI assistant that combines speech recognition, computer vision, and natural language processing to create an interactive conversational experience. Built with modern AI technologies and a beautiful web interface.

## 🚀 Live Demo

**Access the application**: http://127.0.0.1:7860 (when running locally)

## ✨ Key Features

### 🎤 **Speech Recognition & Processing**
- Real-time audio recording from microphone
- Google Speech Recognition API integration
- Natural language understanding and response generation
- Multi-language support capability

### 👁️ **Computer Vision Integration**
- Live webcam feed processing
- OpenCV-based image capture and analysis
- Vision-based question answering
- Real-time video streaming

### 🤖 **AI-Powered Conversations**
- Intelligent response generation
- Context-aware conversations
- Personality-driven interactions
- Multi-turn dialogue support

### 🎨 **Modern Web Interface**
- Beautiful Gradio-based UI
- Responsive design
- Real-time chat interface
- Live webcam feed display

## 🛠️ Technology Stack

### **Core Technologies**
- **Python 3.12+** - Main programming language
- **Gradio** - Web interface framework
- **OpenCV** - Computer vision processing
- **SpeechRecognition** - Audio processing

### **AI & ML Services**
- **Google Speech Recognition** - Speech-to-text conversion
- **Groq API** - High-performance AI inference
- **ElevenLabs** - Natural text-to-speech
- **Google Gemini** - Advanced language model

### **Development Tools**
- **UV** - Fast Python package manager
- **Poetry** - Dependency management
- **Git** - Version control

## 📋 Project Structure

```
dora-ai-assistant/
├── main.py              # Main application entry point
├── ai_agent.py          # AI conversation logic
├── speech_to_text.py    # Audio processing module
├── text_to_speech.py    # Speech synthesis
├── tools.py             # Computer vision tools
├── pyproject.toml       # Project configuration
├── README.md           # Project documentation
└── requirements.txt    # Dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Microphone access
- Webcam (optional)
- Internet connection

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/dora-ai-assistant.git
   cd dora-ai-assistant
   ```

2. **Install dependencies using UV**
   ```bash
   uv sync
   ```

3. **Set up API keys** (optional for full features)
   ```bash
   # Create .env file with your API keys
   GROQ_API_KEY=your_groq_api_key
   ELEVENLABS_API_KEY=your_elevenlabs_api_key
   GOOGLE_API_KEY=your_google_api_key
   ```

4. **Run the application**
   ```bash
   uv run python main.py
   ```

5. **Access the web interface**
   - Open your browser
   - Go to: http://127.0.0.1:7860

## 🎯 Usage

### **Basic Interaction**
1. Click **"🎤 Record Audio"** to speak to Dora
2. Ask questions or have conversations
3. Dora will respond intelligently

### **Webcam Features**
1. Click **"🎥 Start Camera"** to enable webcam
2. Ask vision-based questions
3. Dora can analyze what she sees

### **Demo Mode**
- Works without API keys
- Basic conversation capabilities
- Demonstrates core functionality

## 🔧 Configuration

### **Environment Variables**
```bash
GROQ_API_KEY=your_groq_api_key          # For AI inference
ELEVENLABS_API_KEY=your_elevenlabs_key  # For text-to-speech
GOOGLE_API_KEY=your_google_api_key      # For Gemini model
```

### **API Services Setup**
- **Groq**: https://console.groq.com/
- **ElevenLabs**: https://elevenlabs.io/
- **Google AI**: https://makersuite.google.com/app/apikey

## 🎨 Features in Detail

### **Speech Recognition**
- Real-time microphone input
- Noise reduction and ambient sound adjustment
- Multi-language speech recognition
- Error handling and fallback mechanisms

### **Computer Vision**
- Live webcam integration
- Image capture and processing
- Vision-based question answering
- Real-time video streaming

### **AI Conversation**
- Natural language understanding
- Context-aware responses
- Personality-driven interactions
- Multi-turn dialogue support

### **Web Interface**
- Modern, responsive design
- Real-time chat interface
- Live video feed
- Intuitive user controls

## 🏗️ Architecture

### **Frontend**
- **Gradio Blocks** - Modern web interface
- **Real-time streaming** - Live audio and video
- **Responsive design** - Works on all devices

### **Backend**
- **Modular architecture** - Separate concerns
- **Error handling** - Robust error management
- **API integration** - Multiple AI services

### **AI Pipeline**
- **Speech → Text** - Audio processing
- **Text → Understanding** - NLP processing
- **Understanding → Response** - AI generation
- **Response → Speech** - Text-to-speech

## 🚀 Performance Features

- **Real-time processing** - Instant responses
- **Optimized video streaming** - 30 FPS webcam feed
- **Efficient audio processing** - Low latency
- **Memory management** - Optimized resource usage

## 🔒 Security & Privacy

- **Local processing** - Audio processed locally
- **Secure API calls** - Encrypted communication
- **No data storage** - Conversations not saved
- **Privacy-focused** - User data protection

## 🛠️ Development

### **Running in Development**
```bash
uv run python main.py --debug
```

### **Testing**
```bash
# Test audio recording
python -c "from speech_to_text import record_audio; record_audio('test.mp3')"

# Test AI agent
python -c "from ai_agent import ask_agent; print(ask_agent('Hello'))"
```

## 📊 Project Metrics

- **Lines of Code**: 500+
- **Dependencies**: 15+ packages
- **API Integrations**: 4 services
- **Features**: 10+ core features

## 🎯 Future Enhancements

- [ ] Multi-language support
- [ ] Voice cloning capabilities
- [ ] Advanced computer vision
- [ ] Mobile app development
- [ ] Cloud deployment
- [ ] Multi-user support

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- **Gradio** for the amazing web interface framework
- **OpenCV** for computer vision capabilities
- **Google** for speech recognition services
- **Groq** for high-performance AI inference
- **ElevenLabs** for natural text-to-speech

---

⭐ **Star this repository if you found it helpful!**
