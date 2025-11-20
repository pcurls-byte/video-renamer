"""
Voice Listener Module
Handles speech recognition for capturing filename inputs
"""
import speech_recognition as sr
import config


class VoiceListener:
    def __init__(self):
        """Initialize the voice listener"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        # Adjust for ambient noise on initialization
        print("Calibrating microphone for ambient noise (1 second)...")
        print("Please wait...", end=" ", flush=True)
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Done!")
        print("✅ Microphone ready!")

    def listen(self):
        """
        Listen for voice input and return the transcribed text
        Returns None if listening fails or times out
        """
        print("\n🎤 Listening... Speak now!")
        print("(Say something like: 'B Roll dot Paris dot hanging out')")

        try:
            with self.microphone as source:
                # Listen for audio
                audio = self.recognizer.listen(
                    source,
                    timeout=config.VOICE_SETTINGS['timeout'],
                    phrase_time_limit=config.VOICE_SETTINGS['phrase_time_limit']
                )

            print("Processing speech...")

            # Use Google Speech Recognition (works well and is free)
            # Alternative: Use recognize_sphinx() for offline recognition
            try:
                text = self.recognizer.recognize_google(
                    audio,
                    language=config.VOICE_SETTINGS['language']
                )
                print(f"You said: {text}")
                return text

            except sr.UnknownValueError:
                print("Could not understand audio. Please try again.")
                return None
            except sr.RequestError as e:
                print(f"Could not request results; {e}")
                return None

        except sr.WaitTimeoutError:
            print("No speech detected within timeout period.")
            return None
        except Exception as e:
            print(f"Error during listening: {e}")
            return None

    def test_microphone(self):
        """Test if microphone is working properly"""
        print("\nTesting microphone...")
        print("Say something to test...")

        try:
            with self.microphone as source:
                audio = self.recognizer.listen(source, timeout=5)
                text = self.recognizer.recognize_google(audio)
                print(f"Microphone test successful! You said: {text}")
                return True
        except Exception as e:
            print(f"Microphone test failed: {e}")
            return False
