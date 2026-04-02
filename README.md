# Mac Reminders

Lightweight Python scripts that run as macOS LaunchAgents to help you build healthy habits.

## Scripts

### Calendar Reminder (`calendar_reminder.py`)

Plays a sound at exact clock times (every :00 and :30) to remind you to track your time in Google Calendar.

- **Sound:** Funk.aiff
- **Interval:** 30 minutes
- **Auto-start:** Enabled (runs on MacBook boot)

### Battery Reminder (`battery_reminder.py`)

Monitors battery level and plays a sound at key thresholds to maintain healthy battery range (30–80%).

- **35% (discharging):** Plays Hero.aiff — reminder to plug in
- **80% (charging):** Plays Glass.aiff — reminder to unplug
- **Polling:** Every 60 seconds
- **Auto-start:** Enabled (runs on MacBook boot)

---

## Setup (New Users)

1. Clone the repo to your home directory:
   ```bash
   git clone https://github.com/hoihoihoiho/mac-reminders.git ~/mac-reminders
   ```

2. Update the plist files with your username. Replace `tonypham` with your macOS username in both files:
   ```bash
   cd ~/mac-reminders
   sed -i '' "s/tonypham/$USER/g" com.calendar.reminder.plist
   sed -i '' "s/tonypham/$USER/g" com.battery.reminder.plist
   ```

3. Copy the plist files to your LaunchAgents directory:
   ```bash
   cp com.calendar.reminder.plist ~/Library/LaunchAgents/
   cp com.battery.reminder.plist ~/Library/LaunchAgents/
   ```

4. Load the services:
   ```bash
   launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist
   launchctl load ~/Library/LaunchAgents/com.battery.reminder.plist
   ```

5. Verify they're running:
   ```bash
   launchctl list | grep reminder
   ```

Log files are created automatically by macOS when the services start.

---

## Available System Sounds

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

---

## Customizing Calendar Reminder

### Change the Sound

1. Edit `calendar_reminder.py` and change:
   ```python
   SOUND_FILE = "/System/Library/Sounds/Funk.aiff"
   ```
2. Restart the service (see below)

### Change the Interval

1. Edit `calendar_reminder.py` and change:
   ```python
   INTERVAL_MINUTES = 30
   ```
   Common values: `15` (every 15 min), `30` (default), `60` (hourly)
2. Restart the service (see below)

---

## Customizing Battery Reminder

### Change the Thresholds

Edit `battery_reminder.py` and change:
```python
LOW_THRESHOLD = 35
HIGH_THRESHOLD = 80
```

### Change the Sounds

Edit `battery_reminder.py` and change:
```python
SOUND_LOW = "/System/Library/Sounds/Basso.aiff"
SOUND_HIGH = "/System/Library/Sounds/Glass.aiff"
```

Restart the service after making changes (see below).

---

## Useful Commands

### Check if scripts are running

```bash
ps aux | grep calendar_reminder.py | grep -v grep
ps aux | grep battery_reminder.py | grep -v grep
```

### View logs

```bash
cat ~/mac-reminders/reminder.log
cat ~/mac-reminders/battery.log
```

### Stop a service

```bash
launchctl unload ~/Library/LaunchAgents/com.calendar.reminder.plist
launchctl unload ~/Library/LaunchAgents/com.battery.reminder.plist
```

### Start a service

```bash
launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist
launchctl load ~/Library/LaunchAgents/com.battery.reminder.plist
```

### Restart a service after changes

```bash
launchctl unload ~/Library/LaunchAgents/com.calendar.reminder.plist
launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist
```

### Disable permanently

```bash
launchctl unload ~/Library/LaunchAgents/com.calendar.reminder.plist
rm ~/Library/LaunchAgents/com.calendar.reminder.plist
```

---

## File Locations

| File | Path |
|---|---|
| Calendar script | `~/mac-reminders/calendar_reminder.py` |
| Battery script | `~/mac-reminders/battery_reminder.py` |
| Calendar LaunchAgent | `~/Library/LaunchAgents/com.calendar.reminder.plist` |
| Battery LaunchAgent | `~/Library/LaunchAgents/com.battery.reminder.plist` |
| Calendar log | `~/mac-reminders/reminder.log` |
| Battery log | `~/mac-reminders/battery.log` |

---

## Troubleshooting

**No sound playing?**
- Check if the script is running (see commands above)
- Check error logs: `cat ~/mac-reminders/reminder_error.log` or `cat ~/mac-reminders/battery_error.log`
- Check system volume is not muted

**Want to test immediately?**
- Calendar: `python3 ~/mac-reminders/calendar_reminder.py`
- Battery: `python3 ~/mac-reminders/battery_reminder.py`

**Script not auto-starting on boot?**
- Verify LaunchAgent is loaded: `launchctl list | grep reminder`
- Re-load: `launchctl load ~/Library/LaunchAgents/com.calendar.reminder.plist`
