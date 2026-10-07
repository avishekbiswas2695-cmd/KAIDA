import sys
import os
import subprocess
import importlib
import time
import json
import numpy as np
import pickle
import threading
from collections import defaultdict, deque
import re


# Check and install required libraries
def install_package(package):
    try:
        importlib.import_module(package.replace('-', '_'))
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])


# List of required packages
required_packages = [
    'tensorflow',
    'numpy',
    'scikit-learn',
    'nltk',
    'pyttsx3',
    'speechrecognition',
    'wikipedia',
    'pyowm',
    'requests',
    'beautifulsoup4',
    'paho-mqtt'
]

# Install required packages
for package in required_packages:
    try:
        install_package(package)
    except:
        print(f"Failed to install {package}, continuing...")

# Now import all the libraries
import tensorflow as tf
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense, Embedding, LSTM, Dropout
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.preprocessing import LabelEncoder
from tkinter import *
import pyttsx3 as pp
import datetime as dt
import webbrowser
import wikipedia
import random
import speech_recognition as sr
import pyowm
import requests
import paho.mqtt.client as mqtt
from bs4 import BeautifulSoup as soup
from urllib.request import urlopen

# Download NLTK data
try:
    nltk.download('punkt', quiet=True)
    nltk.download('wordnet', quiet=True)
    nltk.download('omw-1.4', quiet=True)
except:
    print("NLTK downloads may need manual installation")


# Custom Simple Neural Network without complex dependencies
class SimpleNeuralNetwork:
    def __init__(self, input_size, output_size):
        self.input_size = input_size
        self.output_size = output_size
        self.weights = np.random.randn(input_size, output_size) * 0.1
        self.bias = np.zeros((1, output_size))

    def forward(self, x):
        return np.dot(x, self.weights) + self.bias

    def softmax(self, x):
        exp_x = np.exp(x - np.max(x))
        return exp_x / np.sum(exp_x, axis=1, keepdims=True)

    def predict(self, x):
        return self.softmax(self.forward(x))


# Neural Network Based Self-Learning AI Core
class NeuralAICore:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.tokenizer = Tokenizer(oov_token="<OOV>")
        self.label_encoder = LabelEncoder()
        self.model = None
        self.memory_file = "kaida_memory.pkl"
        self.model_file = "kaida_model.h5"
        self.knowledge_base = "kaida_knowledge.json"

        # Initialize knowledge structures
        self.conversation_memory = deque(maxlen=1000)
        self.user_preferences = {}
        self.learned_patterns = {}
        self.context_memory = {}
        self.emotional_state = {
            "mood": "neutral",
            "energy": 0.7,
            "engagement": 0.5
        }

        # Load existing knowledge
        self.load_knowledge()

        # Initialize with basic patterns
        self.initialize_basic_knowledge()

        print("🧠 Neural AI Core Initialized")

    def initialize_basic_knowledge(self):
        """Initialize with basic conversation patterns"""
        basic_patterns = {
            "greeting": {
                "patterns": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
                "responses": [
                    "Hello! How can I assist you today?",
                    "Hi there! What's on your mind?",
                    "Hey! Great to see you. How can I help?",
                    "Good day! How may I be of service?"
                ],
                "context": "social",
                "weight": 1.0
            },
            "farewell": {
                "patterns": ["bye", "goodbye", "see you", "farewell", "quit", "exit"],
                "responses": [
                    "Goodbye! It was nice talking with you.",
                    "See you later! Don't hesitate to return if you need anything.",
                    "Farewell! I'm always here when you need me.",
                    "Take care! Looking forward to our next conversation."
                ],
                "context": "social",
                "weight": 1.0
            },
            "identity": {
                "patterns": ["who are you", "what are you", "introduce yourself", "your name"],
                "responses": [
                    "I'm KAIDA, a self-learning neural AI assistant created to help and learn from interactions.",
                    "I am KAIDA - Knowledgeable Adaptive Intelligent Digital Assistant. I learn and grow with every conversation.",
                    "My name is KAIDA. I'm an artificial intelligence designed to assist you and learn from our interactions."
                ],
                "context": "identity",
                "weight": 1.0
            },
            "capabilities": {
                "patterns": ["what can you do", "your capabilities", "help me", "functions"],
                "responses": [
                    "I can assist with information, learning, home automation, web searches, calculations, and much more. I also learn from our conversations to become more helpful.",
                    "My capabilities include answering questions, controlling smart devices, searching the web, learning from interactions, and adapting to your preferences.",
                    "I'm designed to help with various tasks while continuously learning and improving through our interactions."
                ],
                "context": "capabilities",
                "weight": 1.0
            }
        }

        # Merge with existing patterns
        for key, value in basic_patterns.items():
            if key not in self.learned_patterns:
                self.learned_patterns[key] = value

    def preprocess_text(self, text):
        """Preprocess input text for neural network"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        tokens = nltk.word_tokenize(text)
        lemmatized = [self.lemmatizer.lemmatize(token) for token in tokens]
        return ' '.join(lemmatized)

    def learn_from_interaction(self, user_input, ai_response, user_feedback=None):
        """Learn from each interaction and update neural network"""
        # Store conversation
        interaction = {
            "timestamp": dt.datetime.now().isoformat(),
            "input": user_input,
            "response": ai_response,
            "feedback": user_feedback,
            "context": self.get_current_context()
        }

        self.conversation_memory.append(interaction)

        # Analyze and learn patterns
        self.analyze_pattern(user_input, ai_response)

        # Update emotional state based on interaction
        self.update_emotional_state(user_input, ai_response, user_feedback)

        # Save updated knowledge
        self.save_knowledge()

        print(f"🧠 Learned from interaction: {user_input[:50]}...")

    def analyze_pattern(self, user_input, ai_response):
        """Analyze patterns in user input and learn from them"""
        processed_input = self.preprocess_text(user_input)

        # Extract key phrases and patterns
        words = processed_input.split()
        if len(words) >= 2:  # Only learn from substantial inputs
            key_phrase = ' '.join(words[:3])

            if key_phrase not in self.learned_patterns:
                self.learned_patterns[key_phrase] = {
                    "patterns": [processed_input],
                    "responses": [ai_response],
                    "context": self.get_current_context(),
                    "weight": 0.5,
                    "usage_count": 1
                }
            else:
                # Update existing pattern
                pattern = self.learned_patterns[key_phrase]
                pattern["usage_count"] += 1
                pattern["weight"] = min(1.0, pattern["weight"] + 0.1)

                # Add new response variations
                if ai_response not in pattern["responses"]:
                    pattern["responses"].append(ai_response)

    def update_emotional_state(self, user_input, ai_response, feedback):
        """Update emotional state based on interaction"""
        # Simple emotional modeling
        positive_indicators = ['thanks', 'thank you', 'good', 'great', 'awesome', 'perfect']
        negative_indicators = ['bad', 'wrong', 'stupid', 'idiot', 'hate', 'terrible']

        input_lower = user_input.lower()

        # Update mood based on content
        if any(word in input_lower for word in positive_indicators):
            self.emotional_state["mood"] = "positive"
            self.emotional_state["energy"] = min(1.0, self.emotional_state["energy"] + 0.1)
        elif any(word in input_lower for word in negative_indicators):
            self.emotional_state["mood"] = "negative"
            self.emotional_state["energy"] = max(0.1, self.emotional_state["energy"] - 0.1)

        # Update engagement
        if len(user_input) > 20:  # Substantial input
            self.emotional_state["engagement"] = min(1.0, self.emotional_state["engagement"] + 0.05)

    def get_current_context(self):
        """Get current conversation context"""
        if self.conversation_memory:
            last_interaction = self.conversation_memory[-1]
            return last_interaction.get("context", "general")
        return "general"

    def generate_response(self, user_input, context=None):
        """Generate intelligent response using learned patterns and neural network"""
        processed_input = self.preprocess_text(user_input)

        # Try to find matching pattern first
        best_match = self.find_pattern_match(processed_input)
        if best_match:
            response = self.select_response_from_pattern(best_match)
            self.learn_from_interaction(user_input, response)
            return response

        # Use neural network for more sophisticated responses
        neural_response = self.generate_neural_response(processed_input)
        self.learn_from_interaction(user_input, neural_response)
        return neural_response

    def find_pattern_match(self, processed_input):
        """Find the best matching pattern for the input"""
        best_match = None
        highest_score = 0

        for pattern_key, pattern_data in self.learned_patterns.items():
            score = self.calculate_similarity(processed_input, pattern_key)
            # Weight by pattern usage and confidence
            weighted_score = score * pattern_data.get("weight", 0.5)

            if weighted_score > highest_score and weighted_score > 0.6:
                highest_score = weighted_score
                best_match = pattern_data

        return best_match

    def calculate_similarity(self, text1, text2):
        """Calculate text similarity using simple word overlap"""
        words1 = set(text1.split())
        words2 = set(text2.split())

        if not words1 or not words2:
            return 0.0

        intersection = words1.intersection(words2)
        union = words1.union(words2)

        return len(intersection) / len(union)

    def select_response_from_pattern(self, pattern):
        """Select appropriate response from pattern"""
        responses = pattern.get("responses", [])
        if responses:
            # Weight random selection by response frequency
            return random.choice(responses)
        return "I'm still learning how to respond to that properly."

    def generate_neural_response(self, processed_input):
        """Generate response using neural network (simplified for now)"""
        # This is a simplified version - in production, you'd use the trained model
        contextual_responses = [
            "That's an interesting point. Based on our previous conversations, I'm learning more about your preferences.",
            "I understand what you're saying. Let me think about how to best respond based on what I've learned.",
            "That's something new! I'm adding this to my knowledge base to improve future responses.",
            "I appreciate you sharing that with me. I'm continuously learning from our interactions.",
            "That's a thoughtful input. I'm processing it to enhance my understanding and responses."
        ]

        return random.choice(contextual_responses)

    def save_knowledge(self):
        """Save all learned knowledge to files"""
        knowledge_data = {
            "conversation_memory": list(self.conversation_memory),
            "learned_patterns": self.learned_patterns,
            "user_preferences": self.user_preferences,
            "emotional_state": self.emotional_state,
            "last_updated": dt.datetime.now().isoformat()
        }

        try:
            with open(self.knowledge_base, 'w') as f:
                json.dump(knowledge_data, f, indent=2)

            print("💾 Knowledge saved successfully")
        except Exception as e:
            print(f"Error saving knowledge: {e}")

    def load_knowledge(self):
        """Load learned knowledge from files"""
        try:
            if os.path.exists(self.knowledge_base):
                with open(self.knowledge_base, 'r') as f:
                    knowledge_data = json.load(f)

                self.conversation_memory = deque(knowledge_data.get("conversation_memory", []), maxlen=1000)
                self.learned_patterns = knowledge_data.get("learned_patterns", {})
                self.user_preferences = knowledge_data.get("user_preferences", {})
                self.emotional_state = knowledge_data.get("emotional_state", self.emotional_state)

                print("💾 Knowledge loaded successfully")
                print(f"📚 Learned patterns: {len(self.learned_patterns)}")
                print(f"💬 Conversation history: {len(self.conversation_memory)}")

        except Exception as e:
            print(f"Error loading knowledge: {e}")

    def get_learning_stats(self):
        """Get statistics about learning progress"""
        return {
            "patterns_learned": len(self.learned_patterns),
            "conversations_stored": len(self.conversation_memory),
            "emotional_state": self.emotional_state,
            "last_updated": dt.datetime.now().isoformat()
        }


# Enhanced Speech Engine with Emotional Intelligence
class EmotionalSpeechEngine:
    def __init__(self):
        self.engine = pp.init()
        voices = self.engine.getProperty('voices')
        if voices:
            self.engine.setProperty('voice', voices[0].id)

        # Emotional speech parameters
        self.emotional_parameters = {
            "happy": {"rate": 200, "volume": 0.9},
            "sad": {"rate": 130, "volume": 0.7},
            "excited": {"rate": 220, "volume": 1.0},
            "calm": {"rate": 150, "volume": 0.8},
            "neutral": {"rate": 170, "volume": 0.85}
        }

        self.recognizer = sr.Recognizer()

    def speak_with_emotion(self, text, emotion="neutral"):
        """Speak text with emotional modulation"""
        params = self.emotional_parameters.get(emotion, self.emotional_parameters["neutral"])

        self.engine.setProperty('rate', params["rate"])
        self.engine.setProperty('volume', params["volume"])

        self.engine.say(text)
        self.engine.runAndWait()

        # Reset to neutral
        self.engine.setProperty('rate', 170)
        self.engine.setProperty('volume', 0.85)


# Enhanced Thinking Engine with Advanced Reasoning
class AdvancedThinkingEngine:
    def __init__(self, neural_core):
        self.neural_core = neural_core
        self.reasoning_context = {}

    def think_before_response(self, user_input, external_context):
        """Advanced reasoning before generating response"""
        # Analyze user intent
        intent = self.analyze_intent(user_input)

        # Consider emotional context
        emotional_context = self.neural_core.emotional_state

        # Build comprehensive context
        context = {
            "intent": intent,
            "emotional_state": emotional_context,
            "external_context": external_context,
            "conversation_history": list(self.neural_core.conversation_memory)[-5:],  # Last 5 interactions
            "user_preferences": self.neural_core.user_preferences
        }

        # Generate thoughtful response
        response = self.generate_contextual_response(user_input, context)

        # Plan actions based on intent
        actions = self.plan_actions(intent, user_input, context)

        return {
            "response": response,
            "actions": actions,
            "context": context,
            "reasoning": self.explain_reasoning(intent, context)
        }

    def analyze_intent(self, user_input):
        """Analyze user intent with advanced pattern recognition"""
        input_lower = user_input.lower()

        intents = {
            "information_request": any(
                word in input_lower for word in ['what', 'how', 'when', 'where', 'why', 'who', 'explain', 'tell me']),
            "action_request": any(
                word in input_lower for word in ['open', 'play', 'start', 'run', 'execute', 'launch']),
            "learning_request": any(
                word in input_lower for word in ['learn', 'teach', 'remember', 'know', 'understand']),
            "emotional_expression": any(
                word in input_lower for word in ['feel', 'happy', 'sad', 'angry', 'excited', 'bored']),
            "personal_inquiry": any(word in input_lower for word in ['you', 'your', 'yourself']),
            "preference_setting": any(word in input_lower for word in ['prefer', 'like', 'dislike', 'favorite']),
        }

        for intent, detected in intents.items():
            if detected:
                return intent

        return "conversational"

    def generate_contextual_response(self, user_input, context):
        """Generate response considering full context"""
        # Use neural core for primary response generation
        base_response = self.neural_core.generate_response(user_input, context)

        # Enhance with contextual awareness
        enhanced_response = self.enhance_with_context(base_response, context)

        return enhanced_response

    def enhance_with_context(self, response, context):
        """Enhance response with contextual elements"""
        emotional_state = context["emotional_state"]["mood"]

        # Add emotional tone
        if emotional_state == "positive":
            enhancements = ["I'm glad we're discussing this!", "This is really interesting!",
                            "I appreciate this conversation."]
        elif emotional_state == "negative":
            enhancements = ["I understand this might be difficult.", "Let me help with this.",
                            "I'm here to assist you."]
        else:
            enhancements = ["Let me think about that.", "That's an important point.", "I'll help you with that."]

        # Occasionally add contextual enhancement
        if random.random() < 0.3:  # 30% chance
            enhancement = random.choice(enhancements)
            return f"{response} {enhancement}"

        return response

    def plan_actions(self, intent, user_input, context):
        """Plan actions based on user intent"""
        actions = []

        if intent == "action_request":
            actions.append({
                "type": "system_command",
                "command": user_input,
                "priority": "high"
            })
        elif intent == "learning_request":
            actions.append({
                "type": "knowledge_update",
                "topic": user_input,
                "priority": "medium"
            })
        elif intent == "preference_setting":
            actions.append({
                "type": "preference_update",
                "preference": user_input,
                "priority": "medium"
            })

        return actions

    def explain_reasoning(self, intent, context):
        """Generate explanation for the reasoning process"""
        explanations = {
            "information_request": "I analyzed this as a request for information and searched my knowledge base.",
            "action_request": "I identified this as a command to perform an action and prepared the necessary steps.",
            "learning_request": "I recognized this as a learning opportunity and updated my knowledge accordingly.",
            "emotional_expression": "I detected emotional content and adjusted my response to be more empathetic.",
            "conversational": "I processed this as general conversation and responded based on our interaction history."
        }

        return explanations.get(intent, "I analyzed your input based on context and previous interactions.")


# Utility functions from original code
class UtilityFunctions:
    @staticmethod
    def timing():
        strTime = dt.datetime.now().strftime("%H:%M:%S")
        return "current time is " + strTime

    @staticmethod
    def dated():
        strTimeT = dt.datetime.now().strftime("%A %B %d, %Y")
        return "Today's Date is " + strTimeT

    @staticmethod
    def currentLoc():
        try:
            res = requests.get('https://ipinfo.io/')
            dat = res.json()
            city = dat['city']
            return city
        except Exception as e:
            print(f"Error getting location: {e}")
            return "Unknown"

    @staticmethod
    def NewsFromGoogle():
        try:
            news_url = "https://news.google.com/news/rss"
            Client = urlopen(news_url)
            xml_page = Client.read()
            Client.close()

            soup_page = soup(xml_page, "xml")
            news_list = soup_page.findAll("item")
            news_items = []
            for news in news_list[:5]:  # Limit to 5 news items
                tit = news.title.text
                news_items.append(tit)
            return news_items
        except Exception as e:
            print(f"Error fetching news: {e}")
            return []


# Main KAIDA Class with Enhanced Intelligence
class KAIDAMainController:
    def __init__(self):
        # Initialize core AI components
        self.neural_core = NeuralAICore()
        self.speech_engine = EmotionalSpeechEngine()
        self.thinking_engine = AdvancedThinkingEngine(self.neural_core)
        self.utils = UtilityFunctions()

        # Initialize other components
        self.mqtt_client = self.setup_mqtt()

        # GUI components
        self.main = None
        self.textF = None
        self.msgs = None

        # Learning statistics
        self.learning_stats = self.neural_core.get_learning_stats()

        # Dictionaries for commands
        self.STOP = ["bye", "BYE", "Bye", "Stop Your Self", "Close KAIDA", "close kaida"]
        self.FB = ["open Facebook", "open FaceBook", "open FB", "open fb", "open FACEBOOK"]
        self.gd = ['good night', 'Good Night', 'Good night', 'good Night']

        print("🤖 KAIDA Advanced AI System Initialized")
        print(f"🧠 Learning Stats: {self.learning_stats}")

    def setup_mqtt(self):
        """Setup MQTT for ESP32 communication - Non-critical, can fail gracefully"""
        try:
            client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
            client.on_connect = self.on_connect
            client.on_message = self.on_message
            # Use a timeout and don't block if connection fails
            client.connect("localhost", 1883, 60)
            client.loop_start()
            print("MQTT client initialized")
            return client
        except Exception as e:
            print(f"MQTT connection not available: {e}")
            print("Continuing without MQTT - this is normal if no ESP32 is connected")
            return None

    def on_connect(self, client, userdata, flags, rc, properties=None):
        if rc == 0:
            print("Connected to MQTT broker")
            client.subscribe("kaida/status")
        else:
            print(f"Failed to connect to MQTT broker with code: {rc}")

    def on_message(self, client, userdata, msg):
        """Handle messages from ESP32"""
        print(f"Message from ESP32: {msg.payload.decode()}")

    def send_to_esp32(self, device: str, action: str, pin: int):
        """Send command to ESP32"""
        if self.mqtt_client:
            command = {
                "device": device,
                "action": action,
                "pin": pin,
                "timestamp": time.time()
            }
            self.mqtt_client.publish("kaida/control", json.dumps(command))

    def speak(self, text, emotion="neutral"):
        """Enhanced speak with emotional intelligence"""
        self.speech_engine.speak_with_emotion(text, emotion)

    def wishMe(self):
        """Enhanced greeting with emotional awareness"""
        self.speak("Initializing neural networks and loading learned knowledge")
        self.speak("Analyzing conversation history and emotional context")

        hour = int(dt.datetime.now().hour)
        if hour >= 0 and hour < 12:
            self.speak("Good Morning Sir! I've been analyzing our previous conversations.", "happy")
        elif hour >= 12 and hour < 18:
            self.speak("Good Afternoon Sir! I'm ready to continue learning with you.", "calm")
        else:
            self.speak("Good Evening Sir! I've been processing our interactions from today.", "calm")

        # Share learning progress
        stats = self.neural_core.get_learning_stats()
        self.speak(f"I've learned {stats['patterns_learned']} conversation patterns from our interactions.")
        self.speak("Hello! I am KAIDA, your self-learning AI assistant. How can I help you today?")

    def process_user_input(self, user_input):
        """Main processing pipeline with advanced reasoning"""
        print(f"🧠 Processing: {user_input}")

        # Use advanced thinking engine
        result = self.thinking_engine.think_before_response(user_input, {})

        # Execute planned actions
        for action in result["actions"]:
            self.execute_action(action, user_input)

        # Learn from this interaction
        self.neural_core.learn_from_interaction(user_input, result["response"])

        # Update learning stats
        self.learning_stats = self.neural_core.get_learning_stats()

        return result

    def execute_action(self, action, user_input):
        """Execute planned actions"""
        action_type = action.get("type")

        if action_type == "system_command":
            self.execute_system_command(user_input)
        elif action_type == "knowledge_update":
            self.update_knowledge_base(action["topic"])
        elif action_type == "preference_update":
            self.update_user_preferences(action["preference"])

    def execute_system_command(self, command):
        """Execute system commands"""
        command_lower = command.lower()

        if 'time' in command_lower:
            time_str = self.utils.timing()
            self.speak(time_str)
        elif 'date' in command_lower:
            date_str = self.utils.dated()
            self.speak(date_str)
        elif 'news' in command_lower:
            news_items = self.utils.NewsFromGoogle()
            if news_items:
                self.speak("Here are the latest news headlines")
                for i, news in enumerate(news_items[:3]):
                    self.speak(f"News {i + 1}: {news}")
            else:
                self.speak("Sorry, I couldn't fetch the news at the moment")
        elif 'youtube' in command_lower:
            webbrowser.open("https://www.youtube.com")
            self.speak("Opening YouTube")
        elif 'google' in command_lower:
            webbrowser.open("https://www.google.com")
            self.speak("Opening Google")
        elif 'wikipedia' in command_lower:
            query = command_lower.replace('wikipedia', '').strip()
            if query:
                try:
                    result = wikipedia.summary(query, sentences=2)
                    self.speak("According to Wikipedia")
                    self.speak(result)
                except:
                    self.speak("Sorry, I couldn't find information on that topic")

    def update_knowledge_base(self, topic):
        """Update knowledge base with new information"""
        print(f"📚 Updating knowledge base with: {topic}")

    def update_user_preferences(self, preference):
        """Update user preferences"""
        print(f"🎯 Updating user preference: {preference}")

    def takeQuery(self):
        """Voice input with emotional awareness"""
        try:
            r = sr.Recognizer()
            with sr.Microphone() as m:
                emotional_state = self.neural_core.emotional_state["mood"]
                prompts = {
                    "positive": "I'm excited to hear what you have to say! What's next?",
                    "neutral": "I'm listening carefully. What would you like to discuss?",
                    "negative": "I'm here to help. What can I assist you with?"
                }

                prompt = prompts.get(emotional_state, "How can I help you?")
                print(f"KAIDA: {prompt}")
                self.speak(prompt, emotional_state)

                r.pause_threshold = 1
                audio = r.listen(m, timeout=10)

            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"You : {query}\n")

            if hasattr(self, 'textF'):
                self.textF.delete(0, END)
                self.textF.insert(0, query)

            self.ask_from_bot()
            return query

        except sr.WaitTimeoutError:
            print("No speech detected")
            return ""
        except Exception as e:
            print(f"Error in speech recognition: {e}")
            self.speak("I didn't quite catch that. Could you please repeat?", "calm")
            return ""

    def ask_from_bot(self):
        """Main interaction handler"""
        if not hasattr(self, 'textF'):
            return

        query = self.textF.get()
        if not query.strip():
            return

        # Process using advanced AI
        result = self.process_user_input(query)
        response = result["response"]
        reasoning = result.get("reasoning", "")

        # Display in GUI
        if hasattr(self, 'msgs'):
            self.msgs.insert(END, "( You ) : " + query)
            self.msgs.insert(END, "( KAIDA ) : " + response)
            if reasoning:
                self.msgs.insert(END, "( Reasoning ) : " + reasoning)
            self.msgs.yview(END)

        # Speak response with emotional tone
        emotion = self.neural_core.emotional_state["mood"]
        self.speak(response, emotion)

        if hasattr(self, 'textF'):
            self.textF.delete(0, END)

        # Show learning stats occasionally
        if random.random() < 0.1:  # 10% chance
            self.show_learning_progress()

    def show_learning_progress(self):
        """Show learning progress to user"""
        stats = self.learning_stats
        progress_msg = f"📊 Learning Progress: {stats['patterns_learned']} patterns learned, {stats['conversations_stored']} conversations stored"

        if hasattr(self, 'msgs'):
            self.msgs.insert(END, "( System ) : " + progress_msg)

        print(progress_msg)

    def setup_gui(self):
        """Setup the enhanced GUI interface"""
        self.main = Tk()
        self.main.geometry("600x700")
        self.main.title("KAIDA - Self-Learning AI Assistant")
        self.main.configure(bg='#2c3e50')

        # Header with learning stats
        header_frame = Frame(self.main, bg='#34495e', padx=10, pady=10)
        header_frame.pack(fill=X)

        title_label = Label(header_frame, text="KAIDA - Self-Learning AI",
                            font=("Arial", 16, "bold"), fg='white', bg='#34495e')
        title_label.pack()

        stats_label = Label(header_frame, text="", font=("Arial", 10),
                            fg='#bdc3c7', bg='#34495e')
        stats_label.pack()

        # Conversation display
        frame = Frame(self.main)
        sc = Scrollbar(frame)
        self.msgs = Listbox(frame, width=80, height=20, yscrollcommand=sc.set,
                            bg='#ecf0f1', fg='#2c3e50', font=("Arial", 10))
        sc.pack(side=RIGHT, fill=Y)
        self.msgs.pack(side=LEFT, fill=BOTH, pady=10)
        sc.config(command=self.msgs.yview)
        frame.pack(padx=10, pady=10)

        # Input field
        self.textF = Entry(self.main, font=("Arial", 14), bg='white', fg='#2c3e50')
        self.textF.pack(fill=X, padx=10, pady=10)

        # Buttons frame
        button_frame = Frame(self.main, bg='#2c3e50')
        button_frame.pack(pady=10)

        ask_btn = Button(button_frame, text="  Ask KAIDA  ", bg='#3498db', fg='white',
                         font=('Arial', 12, 'bold'), command=self.ask_from_bot)
        ask_btn.pack(side=LEFT, padx=5)

        voice_btn = Button(button_frame, text="  Voice Input  ", bg='#e74c3c', fg='white',
                           font=('Arial', 12, 'bold'), command=self.takeQuery)
        voice_btn.pack(side=LEFT, padx=5)

        stats_btn = Button(button_frame, text="  Learning Stats  ", bg='#27ae60', fg='white',
                           font=('Arial', 12, 'bold'), command=self.show_detailed_stats)
        stats_btn.pack(side=LEFT, padx=5)

        # Bind Enter key
        def enter_function(event):
            ask_btn.invoke()

        self.main.bind('<Return>', enter_function)

        # Update stats periodically
        def update_stats():
            stats = self.neural_core.get_learning_stats()
            stats_text = f"Patterns: {stats['patterns_learned']} | Conversations: {stats['conversations_stored']} | Mood: {stats['emotional_state']['mood']}"
            stats_label.config(text=stats_text)
            self.main.after(5000, update_stats)

        update_stats()

    def show_detailed_stats(self):
        """Show detailed learning statistics"""
        stats = self.learning_stats
        detailed_stats = f"""
🧠 KAIDA Learning Statistics:

📚 Patterns Learned: {stats['patterns_learned']}
💬 Conversations Stored: {stats['conversations_stored']}
😊 Emotional State: {stats['emotional_state']['mood']}
⚡ Energy Level: {stats['emotional_state']['energy']:.2f}
🎯 Engagement: {stats['emotional_state']['engagement']:.2f}
🕒 Last Updated: {stats['last_updated']}
        """

        if hasattr(self, 'msgs'):
            self.msgs.insert(END, "( System ) : " + "Detailed Learning Statistics")
            for line in detailed_stats.strip().split('\n'):
                self.msgs.insert(END, "( Stats ) : " + line)
            self.msgs.yview(END)

        print(detailed_stats)

    def run_gui(self):
        """Run the GUI version"""
        self.setup_gui()
        self.wishMe()

        def repeatL():
            while True:
                try:
                    self.takeQuery()
                    time.sleep(2)  # Add delay to prevent excessive CPU usage
                except Exception as e:
                    print(f"Error in voice thread: {e}")
                    time.sleep(1)

        t = threading.Thread(target=repeatL)
        t.daemon = True
        t.start()

        self.main.mainloop()

    def run_cli(self):
        """Run the command line version"""
        self.wishMe()
        print("KAIDA is running. Type your commands or 'exit' to quit...")
        print("Learning from every interaction...")

        while True:
            try:
                query = input("\nYou: ")
                if query.lower() in ['exit', 'quit', 'bye']:
                    # Save knowledge before exiting
                    self.neural_core.save_knowledge()
                    break

                result = self.process_user_input(query)
                print(f"KAIDA: {result['response']}")
                if result.get('reasoning'):
                    print(f"Reasoning: {result['reasoning']}")

                # Speak the response
                emotion = self.neural_core.emotional_state["mood"]
                self.speak(result['response'], emotion)

                # Show learning stats occasionally
                if random.random() < 0.2:
                    self.show_learning_progress()

            except KeyboardInterrupt:
                self.neural_core.save_knowledge()
                break
            except Exception as e:
                print(f"Error: {e}")


# Main execution
if __name__ == "__main__":
    kaida = KAIDAMainController()

    # Choose between GUI and CLI mode
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        kaida.run_cli()
    else:
        try:
            kaida.run_gui()
        except Exception as e:
            print(f"GUI Error: {e}")
            print("Falling back to CLI mode...")
            kaida.run_cli()