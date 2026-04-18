#!/usr/bin/env python3
"""
Battery Reminder Script
Monitors battery level and plays sounds at key thresholds:
- 35% (discharging): reminder to plug in
- 80% (charging): reminder to unplug
"""

import re
import subprocess
import time
from datetime import datetime

LOW_THRESHOLD = 35
HIGH_THRESHOLD = 80
POLL_INTERVAL_SECONDS = 60

SOUND_LOW = "/System/Library/Sounds/Hero.aiff"
SOUND_HIGH = "/System/Library/Sounds/Glass.aiff"

# Only force volume when muted or below this level; otherwise respect user setting.
# Protects against blasting headphones when the user has deliberately turned volume down.
MIN_AUDIBLE_VOLUME = 15
FORCED_VOLUME = 35


def _get_volume_state():
    """Return (volume:int, muted:bool) or (None, None) on failure."""
    try:
        vol = subprocess.run(
            ["osascript", "-e", "output volume of (get volume settings)"],
            capture_output=True, text=True, check=True
        ).stdout.strip()
        muted = subprocess.run(
            ["osascript", "-e", "output muted of (get volume settings)"],
            capture_output=True, text=True, check=True
        ).stdout.strip()
        return int(vol), muted == "true"
    except (subprocess.CalledProcessError, ValueError):
        return None, None


def _set_volume(volume, muted):
    """Restore volume and mute state."""
    mute_clause = "with output muted" if muted else "without output muted"
    subprocess.run(
        ["osascript", "-e", f"set volume output volume {volume} {mute_clause}"],
        check=False,
    )


def play_sound(sound_file):
    """Play a reminder sound, temporarily overriding mute/low-volume if needed."""
    original_volume, original_muted = _get_volume_state()
    override = (
        original_volume is not None
        and (original_muted or original_volume < MIN_AUDIBLE_VOLUME)
    )

    try:
        if override:
            _set_volume(FORCED_VOLUME, muted=False)
        subprocess.run(["afplay", sound_file], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error playing sound: {e}")
    finally:
        if override:
            _set_volume(original_volume, original_muted)


def get_battery_info():
    """Get battery percentage and charging state from pmset."""
    try:
        result = subprocess.run(
            ["pmset", "-g", "batt"],
            capture_output=True, text=True, check=True
        )
        output = result.stdout

        match = re.search(r"(\d+)%;\s*(charging|discharging|charged)", output)
        if match:
            percentage = int(match.group(1))
            state = match.group(2)
            return percentage, state

        print(f"Could not parse battery info from: {output.strip()}")
        return None, None
    except subprocess.CalledProcessError as e:
        print(f"Error reading battery: {e}")
        return None, None


def main():
    print(f"Battery Reminder started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Low alert: {LOW_THRESHOLD}% (discharging) | High alert: {HIGH_THRESHOLD}% (charging)")
    print(f"Polling every {POLL_INTERVAL_SECONDS} seconds.")
    print("Press Ctrl+C to stop.\n")

    alerted_low = False
    alerted_high = False

    while True:
        percentage, state = get_battery_info()

        if percentage is not None and state is not None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Low battery alert (discharging and at or below threshold)
            if state == "discharging" and percentage <= LOW_THRESHOLD:
                if not alerted_low:
                    print(f"[{timestamp}] Battery at {percentage}% (discharging) — plug in!")
                    play_sound(SOUND_LOW)
                    alerted_low = True
            else:
                alerted_low = False

            # High battery alert (charging and at or above threshold)
            if state == "charging" and percentage >= HIGH_THRESHOLD:
                if not alerted_high:
                    print(f"[{timestamp}] Battery at {percentage}% (charging) — unplug!")
                    play_sound(SOUND_HIGH)
                    alerted_high = True
            else:
                alerted_high = False

        time.sleep(POLL_INTERVAL_SECONDS)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nBattery Reminder stopped.")
