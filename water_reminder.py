#!/usr/bin/env python3
"""
WhatsApp Water Reminder Bot
Sends recurring reminders to drink water via WhatsApp Web
"""

import time
import schedule
import logging
import pywhatkit
import pyautogui


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class WhatsAppReminder:
    def __init__(self, phone_number, message="💧 Don't forget to drink water! Stay hydrated! 💧"):
        """
        Initialize the WhatsApp Reminder Bot
        
        Args:
            phone_number: Phone number with country code (e.g., "+9191234567890" for India)
            message: Message to send (default: water reminder)
        """
        self.phone_number = phone_number
        self.message = message

    def send_message(self):
        """Main method to send message using pywhatkit"""
        if self.use_alternative_method:
            return self.send_message_alternative()
            
        try:
            logger.info("Sending water reminder...")
            # Open WhatsApp Web and type message (but don't close tab)
            pywhatkit.sendwhatmsg_instantly(
                phone_no=self.phone_number,
                message=self.message,
                wait_time=15,      # seconds to wait for the page to load and typing
                tab_close=False    # Keep tab open so we can press Enter
            )
            
            logger.info("Waiting for message to finish typing...")
            # Wait for message to finish typing (pywhatkit types character by character)
            time.sleep(3)
            
            # Focus the browser window by clicking in the center (ensures window is active)
            logger.info("Focusing browser window...")
            screen_width, screen_height = pyautogui.size()
            pyautogui.click(screen_width // 2, screen_height // 2)
            time.sleep(0.5)
            
            # Click on the message input box area to ensure it's focused
            # WhatsApp input box is typically in the lower portion of the screen
            logger.info("Clicking on input box to activate it...")
            pyautogui.click(screen_width // 2, screen_height - 100)
            time.sleep(0.5)
            
            # Press Enter to send the message (try multiple times if needed)
            logger.info("Pressing Enter to send message...")
            for attempt in range(3):
                pyautogui.press('enter')
                time.sleep(0.3)
            
            # Wait a moment for message to send
            time.sleep(2)
            
            pyautogui.hotkey('command', 'w')
            
            logger.info("Message sent successfully.")
            return True
        except Exception as e:
            logger.error(f"Error sending message: {e}")
            logger.info("Falling back to alternative method...")
            return self.send_message_alternative()

    
    def start_scheduler(self):
        """Start the scheduler to send recurring reminders"""
        logger.info("Starting reminder scheduler...")
        
        # Schedule hourly reminders
        schedule.every(1).hours.do(self.send_message)
        
        logger.info("Scheduler started. Reminders will be sent every 1 hour.")
        logger.info("Press Ctrl+C to stop the bot.")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)
        except KeyboardInterrupt:
            logger.info("Stopping bot...")


def main():
    PHONE_NUMBER = "+91xxxxxxxxxx"  # Include + and country code
    MESSAGE = "💧 Don't forget to drink water! Stay hydrated! 💧"
    bot = WhatsAppReminder(PHONE_NUMBER, MESSAGE)
    
    bot.start_scheduler()


if __name__ == "__main__":
    main()
