import os
import gradio as gr
import cv2
import numpy as np
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO

# Set environment variables for demo mode
os.environ["GOOGLE_API_KEY"] = "demo_key"
os.environ["GROQ_API_KEY"] = "demo_key"
os.environ["ELEVENLABS_API_KEY"] = "demo_key"

# Global variables for webcam
camera = None
is_running = False
last_frame = None

def create_dummy_frame():
    """Create a dummy frame when camera is not available"""
    # Create a colorful dummy frame
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    # Add some text
    cv2.putText(frame, "Camera Not Available", (150, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(frame, "Demo Mode Active", (200, 280), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    return frame

def initialize_camera():
    """Initialize the camera with error handling"""
    global camera
    try:
        if camera is None:
            camera = cv2.VideoCapture(0)
            if camera.isOpened():
                camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                camera.set(cv2.CAP_PROP_FPS, 30)
                camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                return True
            else:
                print("⚠️ Camera not available - running in demo mode")
                return False
    except Exception as e:
        print(f"⚠️ Camera initialization error: {e}")
        return False
    return False

def start_webcam():
    """Start the webcam feed with error handling"""
    global is_running, last_frame
    is_running = True
    
    if not initialize_camera():
        # Return dummy frame if camera not available
        dummy_frame = create_dummy_frame()
        last_frame = dummy_frame
        return dummy_frame
    
    try:
        ret, frame = camera.read()
        if ret and frame is not None:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            last_frame = frame
            return frame
        else:
            # Return dummy frame if camera read fails
            dummy_frame = create_dummy_frame()
            last_frame = dummy_frame
            return dummy_frame
    except Exception as e:
        print(f"⚠️ Camera read error: {e}")
        dummy_frame = create_dummy_frame()
        last_frame = dummy_frame
        return dummy_frame

def stop_webcam():
    """Stop the webcam feed"""
    global is_running, camera
    is_running = False
    if camera is not None:
        try:
            camera.release()
        except:
            pass
        camera = None
    return None

def get_webcam_frame():
    """Get current webcam frame with error handling"""
    global camera, is_running, last_frame
    
    if not is_running:
        return last_frame
    
    if camera is None:
        return last_frame
    
    try:
        ret, frame = camera.read()
        if ret and frame is not None:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            last_frame = frame
            return frame
        else:
            return last_frame
    except Exception as e:
        print(f"⚠️ Camera frame error: {e}")
        return last_frame

def record_audio():
    """Record audio from microphone"""
    try:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("�� Listening... Speak now!")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio_data = recognizer.listen(source, timeout=10, phrase_time_limit=10)
            print("✅ Audio recorded successfully!")
            
            # Convert to text using Google's speech recognition (free)
            try:
                text = recognizer.recognize_google(audio_data)
                print(f"🎯 Recognized: {text}")
                return text
            except sr.UnknownValueError:
                return "Sorry, I couldn't understand what you said. Please try again."
            except sr.RequestError as e:
                return f"Sorry, there was an error with the speech recognition service: {e}"
    except Exception as e:
        print(f"❌ Error recording audio: {e}")
        return f"Error recording audio: {str(e)}"

def get_dora_response(user_input):
    """Get Dora's response to user input"""
    user_input_lower = user_input.lower()
    
    # Simple response logic for demo mode
    if "hello" in user_input_lower or "hi" in user_input_lower:
        return "Hello! I'm Dora, your AI assistant. How can I help you today?"
    elif "how are you" in user_input_lower:
        return "I'm doing great! Thanks for asking. I'm excited to help you with whatever you need!"
    elif "what can you do" in user_input_lower or "help" in user_input_lower:
        return "I can help you with many things! I can answer questions, have conversations, and even see through your webcam. I'm currently running in demo mode, but with real API keys, I can do much more!"
    elif "name" in user_input_lower:
        return "My name is Dora! I'm your personal AI assistant. Nice to meet you!"
    elif "weather" in user_input_lower:
        return "I'd love to check the weather for you! In demo mode, I can't access real-time data, but with proper API keys, I could tell you the current weather conditions."
    elif "time" in user_input_lower:
        return "I can't tell you the exact time right now since I'm in demo mode, but I can help you with many other things!"
    elif "bye" in user_input_lower or "goodbye" in user_input_lower:
        return "Goodbye! It was nice talking to you. Come back anytime!"
    else:
        return f"That's interesting! You said: '{user_input}'. I'm currently running in demo mode, so my responses are limited. With real API keys for Groq, ElevenLabs, and Google AI, I could give you much more detailed and helpful responses!"

def record_and_process():
    """Function to record audio and process it"""
    try:
        # Record audio from microphone
        user_input = record_audio()
        
        if user_input and user_input.strip():
            # Get Dora's response
            response = get_dora_response(user_input)
            return [[user_input, response]]
        else:
            return [["No speech detected", "Please try speaking again. Make sure your microphone is working and you're speaking clearly."]]
    except Exception as e:
        print(f"Error in audio processing: {e}")
        return [["Error", f"Could not process audio: {str(e)}"]]

def clear_chat():
    """Clear the chat history"""
    return []

# Setup UI
with gr.Blocks(title="Dora AI Assistant", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        <div style="text-align: center; padding: 20px;">
            <h1 style="color: #FF6B35; font-size: 3em; margin-bottom: 10px;">👧🏼 Dora</h1>
            <h2 style="color: #4A90E2; font-size: 1.5em; margin-top: 0;">Your Personal AI Assistant</h2>
        </div>
        """
    )

    with gr.Row():
        # Left column - Webcam
        with gr.Column(scale=1):
            gr.Markdown("### 📹 Webcam Feed")
            
            with gr.Row():
                start_btn = gr.Button("🎥 Start Camera", variant="primary", size="sm")
                stop_btn = gr.Button("⏹️ Stop Camera", variant="secondary", size="sm")
            
            webcam_output = gr.Image(
                label="Live Feed",
                streaming=True,
                show_label=False,
                width=640,
                height=480
            )
            
            webcam_timer = gr.Timer(0.033)  # ~30 FPS
        
        # Right column - Chat
        with gr.Column(scale=1):
            gr.Markdown("### 💬 Chat Interface")
            
            chatbot = gr.Chatbot(
                label="Conversation",
                height=400,
                show_label=False
            )
            
            gr.Markdown("*🎤 Click 'Record Audio' to speak to Dora!*")
            
            with gr.Row():
                record_btn = gr.Button("🎤 Record Audio", variant="primary", size="lg")
                clear_btn = gr.Button("🗑️ Clear Chat", variant="secondary", size="sm")
    
    # Event handlers
    start_btn.click(
        fn=start_webcam,
        outputs=webcam_output
    )
    
    stop_btn.click(
        fn=stop_webcam,
        outputs=webcam_output
    )
    
    webcam_timer.tick(
        fn=get_webcam_frame,
        outputs=webcam_output,
        show_progress=False
    )
    
    record_btn.click(
        fn=record_and_process,
        outputs=chatbot
    )
    
    clear_btn.click(
        fn=clear_chat,
        outputs=chatbot
    )

# Launch the app
if __name__ == "__main__":
    print("🚀 Starting Dora AI Assistant...")
    print("📍 Local URL: http://127.0.0.1:7860")
    print("🎯 Demo Mode: Running with test API keys")
    print("🎤 Audio Recording: Enabled (using Google Speech Recognition)")
    print("📝 To enable full features, add real API keys for:")
    print("   - Groq (speech-to-text & vision)")
    print("   - ElevenLabs (text-to-speech)")
    print("   - Google AI (Gemini model)")
    
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        debug=False,
        show_error=True
    )
