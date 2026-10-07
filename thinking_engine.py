import json
import time
import requests
import logging
from typing import Dict, List, Any
import re


class ThinkingEngine:
    def __init__(self):
        self.knowledge_base = self.load_knowledge_base()
        self.thinking_log = []

    def load_knowledge_base(self) -> Dict:
        """Load device knowledge and user preferences"""
        try:
            with open('knowledge/base.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {
                "devices": {},
                "user_preferences": {},
                "conversation_history": [],
                "learned_patterns": {}
            }

    def save_knowledge_base(self):
        """Save updated knowledge"""
        with open('knowledge/base.json', 'w') as f:
            json.dump(self.knowledge_base, f, indent=2)

    def think_before_response(self, user_input: str, context: Dict) -> Dict:
        """Main thinking process"""
        print("🤔 KAIDA is thinking...")

        # Analyze intent
        intent = self.analyze_intent(user_input)

        # Retrieve relevant knowledge
        relevant_knowledge = self.retrieve_knowledge(user_input, intent)

        # Plan response and actions
        action_plan = self.plan_actions(user_input, intent, context)

        # Generate thoughtful response
        response = self.generate_response(user_input, intent, action_plan, context)

        # Learn from interaction
        self.learn_from_interaction(user_input, response, action_plan)

        thinking_process = {
            "user_input": user_input,
            "intent": intent,
            "relevant_knowledge": relevant_knowledge,
            "action_plan": action_plan,
            "generated_response": response,
            "timestamp": time.time()
        }

        self.thinking_log.append(thinking_process)
        return {
            "response": response,
            "actions": action_plan,
            "thinking_process": thinking_process
        }

    def analyze_intent(self, text: str) -> str:
        """Analyze user intent"""
        text_lower = text.lower()

        # Home automation intents
        if any(word in text_lower for word in ['turn on', 'switch on', 'activate']):
            return "activate_device"
        elif any(word in text_lower for word in ['turn off', 'switch off', 'deactivate']):
            return "deactivate_device"
        elif any(word in text_lower for word in ['status', 'check', 'is on']):
            return "check_status"
        elif any(word in text_lower for word in ['learn', 'remember', 'prefer']):
            return "learn_preference"
        elif any(word in text_lower for word in ['what', 'how', 'why', 'explain']):
            return "information_request"
        else:
            return "conversation"

    def plan_actions(self, user_input: str, intent: str, context: Dict) -> List[Dict]:
        """Plan specific actions based on intent"""
        actions = []

        if intent in ["activate_device", "deactivate_device"]:
            device = self.extract_device(user_input)
            action = "ON" if intent == "activate_device" else "OFF"

            if device:
                actions.append({
                    "type": "device_control",
                    "device": device,
                    "action": action,
                    "pin": self.get_device_pin(device)
                })

        return actions

    def extract_device(self, text: str) -> str:
        """Extract device name from text"""
        device_keywords = {
            "light": ["light", "lamp", "bulb"],
            "fan": ["fan", "air cooler"],
            "ac": ["ac", "air conditioner", "air conditioning"],
            "tv": ["tv", "television"],
            "pump": ["pump", "water pump"]
        }

        text_lower = text.lower()
        for device, keywords in device_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                return device
        return "unknown"

    def get_device_pin(self, device: str) -> int:
        """Map devices to GPIO pins"""
        pin_mapping = {
            "light": 2,
            "fan": 3,
            "ac": 4,
            "tv": 5
        }
        return pin_mapping.get(device, 2)

    def generate_response(self, user_input: str, intent: str, action_plan: List, context: Dict) -> str:
        """Generate natural language response"""
        if intent == "activate_device":
            device = self.extract_device(user_input)
            return f"Okay, I'm turning on the {device} for you."
        elif intent == "deactivate_device":
            device = self.extract_device(user_input)
            return f"Sure, turning off the {device} now."
        elif intent == "check_status":
            return "Let me check the current status of your devices."
        else:
            return "I understand your request and I'm processing it accordingly."

    def learn_from_interaction(self, user_input: str, response: str, action_plan: List):
        """Learn from user interactions"""
        # Simple learning mechanism
        if "prefer" in user_input.lower() or "like" in user_input.lower():
            self.knowledge_base["user_preferences"][str(time.time())] = {
                "input": user_input,
                "response": response,
                "timestamp": time.time()
            }
            self.save_knowledge_base()