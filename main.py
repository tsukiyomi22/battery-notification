import os
import sys
import time
from typing import Optional
import notify2

class BatteryNotification:
    """
    A class to handle battery notifications.

    Attributes:
        notification (notify2.Notification): The desktop notification object.
    """

    def __init__(self):
        self.notification = None

    def get_battery_status(self) -> Optional[str]:
        """
        Get the current battery status.

        Returns:
            str: The battery status ('Full', 'Low', or 'Unknown').
        """
        try:
            # Use the os module to check the battery level
            battery_level = int(os.popen('upower -i /org/freedesktop/UPower/devices/battery_BAT0 | awk \'{print $5}\'').read().strip())
            if battery_level == 100:
                return 'Full'
            elif battery_level < 20:
                return 'Low'
            else:
                return 'Unknown'
        except Exception as e:
            print(f"Error getting battery status: {e}")
            return None

    def show_notification(self, title: str, message: str) -> bool:
        """
        Show a desktop notification.

        Args:
            title (str): The title of the notification.
            message (str): The message to display in the notification.

        Returns:
            bool: True if the notification was shown successfully, False otherwise.
        """
        try:
            # Create a new notification
            self.notification = notify2.Notification(title, message)
            # Show the notification
            self.notification.show()
            return True
        except Exception as e:
            print(f"Error showing notification: {e}")
            return False

def main():
    """
    The main function.
    """

    # Create a new BatteryNotification object
    battery_notification = BatteryNotification()

    while True:
        # Get the current battery status
        battery_status = battery_notification.get_battery_status()
        
        if battery_status == 'Low':
            # Show a notification when the battery level is low
            battery_notification.show_notification('Battery Low', 'Your battery level is low. Please charge your device.')
        
        # Wait for 10 seconds before checking again
        time.sleep(10)

if __name__ == "__main__":
    main()