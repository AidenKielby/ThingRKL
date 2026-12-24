import requests
from pynput import keyboard

def on_press(key):
    try:
        print(f"Alphanumeric key pressed: {key.char}")
        requests.post("http://localhost:5000/rec", json={"text": key.char})
    except AttributeError:
        print(f"Special key pressed: {key}")

def on_release(key):
    # Stop the listener when Escape is pressed
    if key == keyboard.Key.esc:
        return False

# Start listening in the background
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

