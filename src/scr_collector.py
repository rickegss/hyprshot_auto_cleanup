#!/usr/bin/env python3

import time
import subprocess
from pathlib import Path

def clean_garbage(target, limit):
    cleanup_path = Path(target).expanduser()
    limit_stamp = limit * 24 * 60 * 60 # 24h * 60min * 60s
    current_time = time.time()
    img_extensions = {".img", ".jpg", ".png", ".jpeg"}
    delete_count = 0
    
    print(f"Cleaning up {cleanup_path}... ")
    
    for item in cleanup_path.iterdir():
        if item.is_file() and ("hyprshot" in item.stem.lower()) and (item.suffix.lower() in img_extensions):
            last_modified = item.stat().st_mtime
            file_age = current_time - last_modified
    
            if file_age >= limit_stamp:
                try:
                    item.unlink()
                    print(f"{item} deleted.")
                    delete_count += 1
                except Exception as e:
                    print(f"Error to delete {item}: {e}")
            
    if delete_count > 0:
        send_notification(delete_count, limit)

def send_notification(x_deleted, limit):
    title = "Screenshots Cleanup!"
    msg = f"{x_deleted} old screenshots from the last {limit} days deleted."
    
    subprocess.run([
        "notify-send",
        "-i", "org.gnome.Nautilus",
        "-u", "normal",
        "-t", "0",
        title,
        msg
    ])

if __name__ == "__main__":
    clean_garbage("~/Imagens", 7)