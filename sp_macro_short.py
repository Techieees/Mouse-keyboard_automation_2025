#!/usr/bin/env python3
# Short recorder/replayer for mouse events (for SharePoint actions)
# Usage:
#   python sp_macro_short.py record
#   python sp_macro_short.py replay <record_file.pkl> --duration 300

import sys, time, pickle
from datetime import datetime
import mouse, keyboard

def make_filename():
    return f"sharepoint_record_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pkl"

def record(out=None, stop_key="esc"):
    out = out or make_filename()
    print("Recording in 3s. Switch to SharePoint window. Press ESC to stop.")
    time.sleep(3)
    events = []
    def hook(e): events.append(e)
    mouse.hook(hook)
    keyboard.wait(stop_key)
    mouse.unhook(hook)
    with open(out, "wb") as f:
        pickle.dump({"created": datetime.now(), "events": events}, f)
    print("Saved:", out)
    return out

def replay(path, duration=300):
    with open(path, "rb") as f:
        data = pickle.load(f)
    events = data.get("events", [])
    if not events:
        print("No events in file.")
        return
    print(f"Replaying for {duration} seconds. Move mouse to top-left corner to abort.")
    start = time.time()
    while time.time() - start < duration:
        mouse.play(events)
        x,y = mouse.get_position()
        if x<=2 and y<=2:
            print("Abort gesture detected.")
            break
    print("Done.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: record | replay <file> [--duration seconds]")
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd=="record":
        record()
    elif cmd=="replay":
        if len(sys.argv) < 3:
            print("Provide record file path.")
            sys.exit(1)
        file = sys.argv[2]
        dur = 300
        if "--duration" in sys.argv:
            try:
                dur = int(sys.argv[sys.argv.index("--duration")+1])
            except:
                pass
        replay(file, duration=dur)
    else:
        print("Unknown command.")
