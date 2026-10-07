import time
import json
import paho.mqtt.client as mqtt
from brain.thinking_engine import ThinkingEngine
from voice.speech_engine import SpeechEngine
import RPi.GPIO as GPIO


class KAIDAMainController:
    def __init__(self):
        self.thinking_engine = ThinkingEngine()
        self.speech_engine = SpeechEngine()
        self.mqtt_client = self.setup_mqtt()

        # Setup GPIO for local control (backup)
        self.setup_gpio()

        print("🤖 KAIDA AI System Initialized")
        self.speech_engine.speak("Hello, I am K A I D A. Your home automation assistant is ready.")

    def setup_mqtt(self):
        """Setup MQTT for ESP32 communication"""
        client = mqtt.Client()
        client.on_connect = self.on_connect
        client.on_message = self.on_message

        try:
            client.connect("localhost", 1883, 60)  # ESP32 will connect to this
            client.loop_start()
            return client
        except:
            print("MQTT connection failed")
            return None

    def setup_gpio(self):
        """Setup GPIO pins"""
        GPIO.setmode(GPIO.BCM)
        # Configure pins as needed for direct control

    def on_connect(self, client, userdata, flags, rc):
        print("Connected to MQTT broker")
        client.subscribe("kaida/status")

    def on_message(self, client, userdata, msg):
        """Handle messages from ESP32"""
        print(f"Message from ESP32: {msg.payload.decode()}")

    def send_to_esp32(self, device: str, action: str, pin: int):
        """Send command to ESP32"""
        command = {
            "device": device,
            "action": action,
            "pin": pin,
            "timestamp": time.time()
        }

        if self.mqtt_client:
            self.mqtt_client.publish("kaida/control", json.dumps(command))
        else:
            # Fallback to direct GPIO control
            self.control_device_direct(pin, action)

    def control_device_direct(self, pin: int, action: str):
        """Direct GPIO control (fallback)"""
        GPIO.setup(pin, GPIO.OUT)
        if action == "ON":
            GPIO.output(pin, GPIO.HIGH)
        else:
            GPIO.output(pin, GPIO.LOW)

    def process_user_input(self, user_input: str):
        """Main processing pipeline"""
        # Thinking phase
        result = self.thinking_engine.think_before_response(user_input, {})

        # Execute actions
        for action in result["actions"]:
            if action["type"] == "device_control":
                self.send_to_esp32(
                    action["device"],
                    action["action"],
                    action["pin"]
                )

        # Speak response
        self.speech_engine.speak(result["response"])

        # Display on console
        print(f"🤖 KAIDA: {result['response']}")
        print(f"🔧 Actions: {result['actions']}")

    def run(self):
        """Main execution loop"""
        self.speech_engine.listen_continuous()

        print("KAIDA is running. Speak your commands...")
        while True:
            command = self.speech_engine.get_command()
            if command:
                self.process_user_input(command)

            time.sleep(0.1)


if __name__ == "__main__":
    kaida = KAIDAMainController()
    kaida.run()