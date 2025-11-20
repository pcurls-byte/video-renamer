"""
Hotkey Manager Module
Manages global hotkeys for the application using pynput
"""
from pynput import keyboard
import threading
import time


class HotkeyManager:
    def __init__(self):
        """Initialize the hotkey manager"""
        self.callbacks = {}
        self.listener = None
        self.current_keys = set()
        self.running = False

    def register(self, hotkey_name, callback):
        """
        Register a callback for a hotkey
        hotkey_name: string like 'start', 'listen', 'confirm'
        callback: function to call when hotkey is pressed
        """
        self.callbacks[hotkey_name] = callback
        print(f"Registered hotkey: {hotkey_name}")

    def _on_press(self, key):
        """Handle key press events"""
        try:
            # Add key to current pressed keys
            self.current_keys.add(key)

            # Check if any hotkey combination is matched
            self._check_hotkeys()

        except Exception as e:
            print(f"Error in key press handler: {e}")

    def _on_release(self, key):
        """Handle key release events"""
        try:
            # Remove key from current pressed keys
            if key in self.current_keys:
                self.current_keys.remove(key)
        except Exception as e:
            print(f"Error in key release handler: {e}")

    def _check_hotkeys(self):
        """Check if current key combination matches any registered hotkeys"""
        # Check for Cmd+Shift+R (Start) - check both cases
        if self._is_hotkey_pressed_with_char([keyboard.Key.cmd, keyboard.Key.shift], 'r'):
            if 'start' in self.callbacks:
                threading.Thread(target=self.callbacks['start'], daemon=True).start()

        # Check for Cmd+Shift+L (Listen)
        elif self._is_hotkey_pressed_with_char([keyboard.Key.cmd, keyboard.Key.shift], 'l'):
            if 'listen' in self.callbacks:
                threading.Thread(target=self.callbacks['listen'], daemon=True).start()

        # Check for Cmd+Shift+C (Confirm)
        elif self._is_hotkey_pressed_with_char([keyboard.Key.cmd, keyboard.Key.shift], 'c'):
            if 'confirm' in self.callbacks:
                threading.Thread(target=self.callbacks['confirm'], daemon=True).start()

        # Check for Cmd+Shift+S (Skip)
        elif self._is_hotkey_pressed_with_char([keyboard.Key.cmd, keyboard.Key.shift], 's'):
            if 'skip' in self.callbacks:
                threading.Thread(target=self.callbacks['skip'], daemon=True).start()

        # Check for Cmd+Shift+Esc (Quit)
        elif self._is_hotkey_pressed([keyboard.Key.cmd, keyboard.Key.shift, keyboard.Key.esc]):
            if 'quit' in self.callbacks:
                threading.Thread(target=self.callbacks['quit'], daemon=True).start()

    def _is_hotkey_pressed(self, keys):
        """Check if all keys in the hotkey are currently pressed"""
        for key in keys:
            if key not in self.current_keys:
                return False
        return True

    def _is_hotkey_pressed_with_char(self, modifier_keys, char):
        """Check if modifier keys and a character key are pressed (case-insensitive)"""
        # Check modifier keys
        for key in modifier_keys:
            if key not in self.current_keys:
                return False

        # Check for the character key (both upper and lower case)
        lower_key = keyboard.KeyCode.from_char(char.lower())
        upper_key = keyboard.KeyCode.from_char(char.upper())

        return lower_key in self.current_keys or upper_key in self.current_keys

    def start(self):
        """Start listening for hotkeys"""
        if self.running:
            print("Hotkey manager already running")
            return

        self.running = True
        print("\n🎹 Hotkey manager started!")
        print("Available hotkeys:")
        print("  Cmd+Shift+R - Start/Resume workflow")
        print("  Cmd+Shift+L - Listen for voice input")
        print("  Cmd+Shift+C - Confirm rename and move to next")
        print("  Cmd+Shift+S - Skip current file")
        print("  Cmd+Shift+Esc - Quit application\n")

        # Start the keyboard listener in a separate thread
        self.listener = keyboard.Listener(
            on_press=self._on_press,
            on_release=self._on_release
        )
        self.listener.start()

    def stop(self):
        """Stop listening for hotkeys"""
        if self.listener:
            self.running = False
            self.listener.stop()
            print("Hotkey manager stopped")

    def wait(self):
        """Wait for the listener thread to finish"""
        if self.listener:
            self.listener.join()


# Alternative simpler implementation using pynput's GlobalHotKeys
class SimpleHotkeyManager:
    def __init__(self):
        """Initialize simple hotkey manager using GlobalHotKeys"""
        self.callbacks = {}
        self.listener = None

    def register(self, hotkey_name, callback):
        """Register a callback for a hotkey"""
        self.callbacks[hotkey_name] = callback

    def _run_callback(self, name):
        """Run a callback in a separate thread"""
        callback = self.callbacks.get(name)
        if callback:
            threading.Thread(target=callback, daemon=True).start()

    def start(self):
        """Start listening for hotkeys"""
        from pynput.keyboard import GlobalHotKeys

        # Map hotkey combinations to callback functions (run in threads to prevent blocking)
        hotkey_map = {
            '<cmd>+<shift>+r': lambda: self._run_callback('start'),
            '<cmd>+<shift>+l': lambda: self._run_callback('listen'),
            '<cmd>+<shift>+c': lambda: self._run_callback('confirm'),
            '<cmd>+<shift>+s': lambda: self._run_callback('skip'),
            '<cmd>+<shift>+<esc>': lambda: self._run_callback('quit'),
        }

        print("\n🎹 Hotkey manager started!")
        print("Available hotkeys:")
        print("  Cmd+Shift+R - Start/Resume workflow")
        print("  Cmd+Shift+L - Listen for voice input")
        print("  Cmd+Shift+C - Confirm rename and move to next")
        print("  Cmd+Shift+S - Skip current file")
        print("  Cmd+Shift+Esc - Quit application\n")

        self.listener = GlobalHotKeys(hotkey_map)
        self.listener.start()

    def stop(self):
        """Stop listening for hotkeys"""
        if self.listener:
            self.listener.stop()

    def wait(self):
        """Wait for listener to finish"""
        if self.listener:
            self.listener.join()
