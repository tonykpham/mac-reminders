#!/usr/bin/env python3
"""
Calendar Reminder Script
Plays a sound at exact clock times (XX:00 and XX:30) to remind you to track time in Google Calendar.
"""

import subprocess
import time
from datetime import datetime, timedelta

SOUND_FILE = "/System/Library/Sounds/Funk.aiff"
INTERVAL_MINUTES = 30

def play_sound():
    """Play the reminder sound."""
    try:
        # Use osascript to play sound - works better from LaunchAgents
        subprocess.run([
            "osascript", "-e",
            f'do shell script "afplay {SOUND_FILE}"'
        ], check=True)
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Reminder played!")
    except subprocess.CalledProcessError as e:
        print(f"Error playing sound: {e}")

def get_next_reminder_time():
    """Calculate the next reminder time based on INTERVAL_MINUTES."""
    now = datetime.now()
    current_minute = now.minute

    # Calculate next interval (e.g., if interval=30: 0,30; if interval=15: 0,15,30,45)
    minutes_past_interval = current_minute % INTERVAL_MINUTES
    if minutes_past_interval == 0 and now.second == 0:
        # We're exactly at an interval mark, wait for next one
        next_minute = current_minute + INTERVAL_MINUTES
    else:
        # Calculate next interval
        next_minute = current_minute + (INTERVAL_MINUTES - minutes_past_interval)

    # Create next reminder time
    next_time = now.replace(second=0, microsecond=0)

    if next_minute >= 60:
        # Next interval is in the next hour
        next_time = next_time.replace(minute=next_minute % 60) + timedelta(hours=next_minute // 60)
    else:
        next_time = next_time.replace(minute=next_minute)

    return next_time

def main():
    print(f"Calendar Reminder started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Reminders will play every {INTERVAL_MINUTES} minute(s).")
    print("Press Ctrl+C to stop.\n")

    while True:
        next_time = get_next_reminder_time()
        now = datetime.now()
        sleep_seconds = (next_time - now).total_seconds()

        print(f"Next reminder at {next_time.strftime('%H:%M:%S')} (sleeping {sleep_seconds:.0f} seconds)...")
        time.sleep(sleep_seconds)

        play_sound()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nCalendar Reminder stopped.")
