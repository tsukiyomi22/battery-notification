**Battery Notification**
=======================

A simple Python script to notify users of their desktop's battery status.

**Features:**

* Sends desktop notifications for low battery levels
* Supports multiple notification systems (e.g., NotifyOSD, Gnome Notify)
* Customizable notification settings and thresholds

**Installation:**

```bash
pip install -r requirements.txt
```

**Usage Examples:**

1. Run the script:
   ```bash
python battery_notification.py
```
2. Set custom notification settings in `config.json` file.

**Config File (config.json):**
```json
{
    "notification_system": "NotifyOSD",
    "threshold": 20,
    "action": "Low battery detected!"
}
```

**Note:** This script requires a desktop environment with supported notification systems. For more information, see the [configuration documentation](CONFIG.md).

**License:** MIT License

**Author:** Yorsh