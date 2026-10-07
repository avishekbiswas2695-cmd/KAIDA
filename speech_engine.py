import speech_recognition as sr
import pyttsx3
import threading
import queue
import time


class SpeechEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts_engine = pyttsx3.init()
        self.command_queue = queue.Queue()

        # Configure TTS
        self.tts_engine.setProperty('rate', 150)
        self.tts_engine.setProperty('volume', 0.8)

        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)

    def listen_continuous(self):
        """Continuous listening in background thread"""

        def listen_loop():
            while True:
                try:
                    print("🎤 Listening...")
                    with self.microphone as source:
                        audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)

                    text = self.recognizer.recognize_google(audio)
                    print(f"User said: {text}")
                    self.command_queue.put(text)

                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    print("Could not understand audio")
                except Exception as e:
                    print(f"Error in speech recognition: {e}")

        thread = threading.Thread(target=listen_loop, daemon=True)
        thread.start()

    def speak(self, text: str):
        """Convert text to speech"""

        def speak_thread():
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()

        thread = threading.Thread(target=speak_thread, daemon=True)
        thread.start()

    def get_command(self):
        """Get latest command from queue"""
        try:
            return self.command_queue.get_nowait()
        except queue.Empty:
            return None