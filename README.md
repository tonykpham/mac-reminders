# Calendar Reminder

A simple Python script that plays a sound at exact clock times (every :00 and :30) to remind you to track your time in Google Calendar.

## What It Does

- Plays a reminder sound every 30 minutes at exact clock times (9:00, 9:30, 10:00, 10:30, etc.)
- Runs automatically in the background when your MacBook boots
- Helps you build consistent time-tracking habits by creating gentle, non-disruptive reminders
- When you hear the sound, open Google Calendar and log what you've been doing

## Current Settings

- **Sound:** Funk.aiff
- **Interval:** 30 minutes (plays at :00 and :30 of each hour)
- **Auto-start:** Enabled (runs on MacBook boot)

---

## How to Change the Sound

### Step 1: Preview Available Sounds

Run these commands in Terminal to hear different sounds:

**Recommended sounds:**

```bash
afplay /System/Library/Sounds/Funk.aiff
```

```bash
afplay /System/Library/Sounds/Frog.aiff
```

```bash
afplay /System/Library/Sounds/Purr.aiff
```

```bash
afplay /System/Library/Sounds/Morse.aiff
```

```bash
afplay /System/Library/Sounds/Basso.aiff
```

**All available system sounds:**

```bash
afplay /System/Library/Sounds/Basso.aiff
afplay /System/Library/Sounds/Blow.aiff
afplay /System/Library/Sounds/Bottle.aiff
afplay /System/Library/Sounds/Frog.aiff
afplay /System/Library/Sounds/Funk.aiff
afplay /System/Library/Sounds/Glass.aiff
afplay /System/Library/Sounds/Hero.aiff
afplay /System/Library/Sounds/Morse.aiff
afplay /System/Library/Sounds/Ping.aiff
afplay /System/Library/Sounds/Pop.aiff
afplay /System/Library/Sounds/Purr.aiff
afplay /System/Library/Sounds/Sosumi.aiff
afplay /System/Library/Sounds/Submarine.aiff
afplay /System/Library/Sounds/Tink.aiff
```

### Step 2: Edit the Script

1. Open `calendar_reminder.py` in a text editor
2. Find this line near the top:
   ```python
   SOUND_FILE = "/System/Library/Sounds/Funk.aiff"
   ```
3. Change `Funk.aiff` to your preferred sound (e.g., `Morse.aiff`, `Purr.aiff`, etc.)
4. Save the file

### Step 3: Restart the Service

Run these commands in Terminal:

```bash
launchctl unload ~/Library/LaunchAgents/com.calendar.reminder.plist
launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist
```

---

## How to Change the Interval

### Common Intervals

**For 15-minute reminders (plays at :00, :15, :30, :45):**

1. Open `calendar_reminder.py` in a text editor
2. Find this line:
   ```python
   INTERVAL_MINUTES = 30
   ```
3. Change `30` to `15`
4. Save the file

**For 60-minute reminders (plays at :00 only):**

1. Change `INTERVAL_MINUTES = 30` to `INTERVAL_MINUTES = 60`
2. Save the file

**Restart the service after making changes:**

```bash
launchctl unload ~/Library/LaunchAgents/com.calendar.reminder.plist
launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist
```

---

## Useful Commands

### Check if the script is running

```bash
ps aux | grep calendar_reminder.py | grep -v grep
```

### View reminder history

```bash
cat ~/calendar-trigger/reminder.log
```

### Stop the reminder service

```bash
launchctl unload ~/Library/LaunchAgents/com.calendar.reminder.plist
```

### Start the reminder service

```bash
launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist
```

### Disable permanently

```bash
launchctl unload ~/Library/LaunchAgents/com.calendar.reminder.plist
rm ~/Library/LaunchAgents/com.calendar.reminder.plist
```

---

## File Locations

- **Active script:** `/Users/tonymac/calendar-trigger/calendar_reminder.py`
- **LaunchAgent config:** `/Users/tonymac/Library/LaunchAgents/com.calendar.reminder.plist`
- **Output log:** `/Users/tonymac/calendar-trigger/reminder.log`
- **Error log:** `/Users/tonymac/calendar-trigger/reminder_error.log`

---

## Troubleshooting

**No sound playing?**
- Check if the script is running: `ps aux | grep calendar_reminder.py | grep -v grep`
- Check error log: `cat ~/calendar-trigger/reminder_error.log`
- Check system volume is not muted

**Want to test immediately without waiting?**
- Run the script manually: `python3 ~/calendar-trigger/calendar_reminder.py`
- Watch the output to see when the next reminder is scheduled

**Script not auto-starting on boot?**
- Verify LaunchAgent is loaded: `launchctl list | grep calendar.reminder`
- Re-load the LaunchAgent: `launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist`
