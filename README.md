# WhatsApp Water Reminder Bot 💧

A Python script that sends recurring WhatsApp messages to remind your fiancé (or anyone) to drink water!

## Features

- 🤖 Automated WhatsApp messages via `pywhatkit` library
- ⏰ Recurring reminders (configurable schedule using `schedule` library)
- 💧 Customizable messages
- 🚀 Simple and lightweight (no Selenium required!)
- 📝 Built-in logging for monitoring
- 🖱️ Automatic message sending using `pyautogui`

## Prerequisites

1. **Python 3.7+** installed on your system
2. **Any web browser** (Chrome, Firefox, Safari, Edge, etc.)
3. **WhatsApp account** logged in on your phone

## Installation

1. **Clone or download this repository**

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   **Note for macOS/Linux users:** The `pyautogui` library may require additional permissions:
   - **macOS**: 
     1. Go to **System Preferences** (or **System Settings** on newer macOS) → **Security & Privacy** → **Privacy** → **Accessibility**
     2. Click the **+** button
     3. Navigate to **Applications** → **Utilities** → **Terminal** and add it
     4. Make sure Terminal is checked/enabled in the list
   - **Linux**: May require `sudo` for keyboard/mouse access or install additional packages (`python3-tk`, `python3-dev`, `python3-tkinter`)

## Configuration

1. **Edit `water_reminder.py`** and update the following in the `main()` function:
   ```python
   PHONE_NUMBER = "+911234567890"  # Include + and country code
   MESSAGE = "💧 Don't forget to drink water! Stay hydrated! 💧"
   ```

   **Phone Number Format:**
   - India: `+91` + number = `"+911234567890"`
   - USA: `+1` + number = `"+15551234567"`
   - UK: `+44` + number = `"+447911234567"`
   - Include the `+` sign and country code, no spaces or dashes

2. **Customize the schedule** in the `start_scheduler()` method:
   - Default: Every 1 hour
   - Change the interval:
     ```python
     schedule.every(2).hours.do(self.send_message)  # Every 2 hours
     schedule.every(30).minutes.do(self.send_message)  # Every 30 minutes
     ```
   - Or use specific times:
     ```python
     schedule.every().day.at("09:00").do(self.send_message)
     schedule.every().day.at("11:00").do(self.send_message)
     schedule.every().day.at("13:00").do(self.send_message)
     schedule.every().day.at("15:00").do(self.send_message)
     schedule.every().day.at("17:00").do(self.send_message)
     schedule.every().day.at("19:00").do(self.send_message)
     ```

## Usage

1. **Activate the virtual environment (if using one):**
   ```bash
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

2. **Run the script:**
   ```bash
   python water_reminder.py
   ```
   
   Or use the helper script (macOS/Linux):
   ```bash
   ./run.sh
   ```

3. **First time setup:**
   - A browser window will open with WhatsApp Web
   - If not already logged in, scan the QR code with your phone
   - The script will automatically type the message and press Enter to send it after 15 seconds

4. **Let it run:**
   - The bot will automatically send reminders according to the schedule
   - Keep the script running (don't close the terminal)
   - Press `Ctrl+C` to stop the bot

## How It Works

The script uses `pywhatkit` library to automate WhatsApp messages:
1. Opens WhatsApp Web in your browser using `pywhatkit.sendwhatmsg_instantly()`
2. Types the message character by character (takes ~3 seconds)
3. Waits 15 seconds for the page to load and typing to complete
4. Uses `pyautogui` to focus the browser window and click the input box
5. Automatically presses Enter to send the message
6. Closes the tab after sending
7. Repeats according to your schedule

## Important Notes

- ⚠️ **Keep your computer on** - The script needs to run continuously
- ⚠️ **Browser must be open** - The script opens a new tab each time, but you need to be logged into WhatsApp Web
- ⚠️ **First run requires login** - Make sure you're logged into WhatsApp Web in your browser
- ⚠️ **Phone number format** - Include `+` sign and country code (e.g., `"+911234567890"`)
- ⚠️ **Don't move your mouse** - The script uses `pyautogui` to click and send, so avoid moving the mouse during execution

## Troubleshooting

### PyAutoGUI not working
- **macOS**: 
  1. Go to **System Preferences** (or **System Settings** on newer macOS) → **Security & Privacy** → **Privacy** → **Accessibility**
  2. Click the **+** button
  3. Navigate to **Applications** → **Utilities** → **Terminal** and add it
  4. Make sure Terminal is checked/enabled in the list
  5. Restart Terminal after granting permissions
- **Linux**: You may need to run with `sudo` or install additional packages (`python3-tk`, `python3-dev`, `python3-tkinter`)
- **Windows**: Usually works out of the box, but may require administrator privileges

### Message not sending
- Make sure you're logged into WhatsApp Web in your browser
- Check that the phone number format is correct (include `+` and country code, e.g., `"+911234567890"`)
- Ensure the browser window has focus when the script runs
- Don't move your mouse or interact with the computer during message sending
- Try increasing the wait time (currently 15 seconds) in the `send_message()` method
- Check the logs for error messages

### Browser not opening
- Make sure you have a default browser set
- Try manually opening WhatsApp Web and logging in first

### Phone number format issues
- Include the `+` sign and country code
- Remove all spaces and dashes
- Include country code (e.g., +91 for India, +1 for USA)
- Example: `+91 12345 67890` → `"+911234567890"`

## Dependencies

The project uses the following Python libraries:
- `schedule` - For scheduling recurring reminders
- `pywhatkit` - For opening WhatsApp Web and typing messages
- `pyautogui` - For automating mouse clicks and keyboard presses
- `logging` - Built-in Python library for logging (no installation needed)

## Alternative: Manual Send Mode

If the automation doesn't work, you can modify the script to wait longer and send manually:

```python
# In send_message(), increase the wait time:
time.sleep(30)  # Give you more time to manually press Enter
```

## License

Free to use for personal projects!

## Disclaimer

This script is for personal use only. Make sure to comply with WhatsApp's Terms of Service. Use responsibly and don't spam!

## Credits

Built using:
- `pywhatkit` - WhatsApp automation library
- `schedule` - Python job scheduling library
- `pyautogui` - Cross-platform GUI automation library
