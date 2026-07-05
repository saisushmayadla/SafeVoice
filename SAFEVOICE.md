# 🛡️ SafeVoice — Hands-Free Distress Detection System

SafeVoice is a privacy-conscious, hands-free personal safety emergency assistant converted from Luna v1. It runs locally, monitors microphone audio continuously for distress phrases, and executes an automated safety pipeline when triggered.

## 🚀 How to Run

1. **Activate the virtual environment**:
   ```bash
   source .venv/bin/activate
   ```
   *(We have pre-configured a Python 3.12 compatible virtual environment in `.venv`)*

2. **Configure your credentials**:
   Open the `.env` file in the project root and fill in your details:
   - `USER_NAME`: Your name (used in alert messages)
   - `TRIGGER_PHRASES`: Comma-separated list of trigger words (e.g. `help,bachao,amma,emergency`)
   - `PRIMARY_CONTACT_NAME` / `PRIMARY_CONTACT_PHONE`: Primary trusted contact (receives SMS + Voice call)
   - `EMERGENCY_CONTACTS`: Additional contacts for SMS alerts (comma-separated format: `Name:+phone`)
   - `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM_PHONE`: Twilio credentials for routing alerts

3. **Start the Control Interface**:
   ```bash
   .venv/bin/python main.py
   ```

---

## 🛠️ Features & CLI Menu

SafeVoice boots with a **Configuration Health Check** that auto-checks Twilio parameters, microphone permissions, evidence recorder backends, and location access:

- **`[1] Start SafeVoice monitoring`**: Enters the continuous hands-free listening loop.
- **`[2] Show current configuration`**: Displays current settings with sensitive tokens safely masked.
- **`[3] Test alert message`**: Simulates the SMS template format using your current configuration without sending actual SMS.
- **`[4] Show incident history`**: Lists the last 10 local alerts recorded in `memory/history.jsonl`.
- **`[Q] Quit`**: Safely exit.

---

## 🔒 Under the Hood: Key Improvements Over Luna v1

1. **No PyAudio Compile Dependency**: We replaced the compiled `pyaudio` microphone recorder with a platform-independent pure Python `sounddevice` engine. This avoids Linux compilation errors entirely.
2. **On-Device Confirmation Countdown**: If a trigger phrase is detected, the console prompts:
   ```
   [SafeVoice] 🚨 DISTRESS DETECTED: "help"
   [SafeVoice] Alert sending in 10s... Say "cancel" or "false alarm" to abort.
   ```
   Saying `"cancel"`, `"stop"`, `"false alarm"`, or `"abort"` terminates the alert sequence instantly.
3. **Sequential Fault-Tolerant Pipeline**: If confirmed, the engine spawns coordinates sequentially (one module error, e.g., Twilio network issue, will not block others from executing):
   - **📍 LocationService**: Polls active GPS coordinates / IP-based location and converts them to a Google Maps URL.
   - **🎙️ AudioRecorder**: Spawns a background thread recording up to 60 seconds (customizable) of ambient audio evidence to `recordings/`.
   - **🗣️ VoiceInterface**: Speaks announcements aloud ("Emergency alert activated...").
   - **📱 AlertDispatcher**: Shoots emergency SMS alerts to all configured numbers.
   - **📞 CallTrigger**: Initiates an automated Voice call to the primary contact using Twilio's text-to-speech engine to read the maps link.
   - **🛰️ LocationTracker**: Continues polling and sending SMS coordinates every 30 seconds until resolved.
