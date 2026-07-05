# SafeVoice: Hands-Free Emergency Distress Detection System

**SafeVoice** is an AI-powered, privacy-conscious emergency assistant designed for situations where a victim is physically unable to operate their phone. Unlike traditional safety apps that require manual SOS button interaction, SafeVoice performs continuous, low-power, on-device detection of user-defined distress phrases to trigger immediate help.

## The Problem
In emergencies like assault, kidnapping, or medical distress, victims often cannot unlock a screen or navigate an app. Most existing safety tools are either manual or fail to support the linguistic diversity required in regions like India.

## Key Features
*   **100% Hands-Free:** Triggers automatically via voice without requiring the user to touch, unlock, or navigate the device.
*   **Multilingual Support:** Supports Indian languages (e.g., "Bachao!", "Amma!") through phonetically spelled trigger phrases.
*   **Automated Response:** 
    *   Sends SMS alerts with live location to multiple trusted contacts.
    *   Places an automated voice call to a primary contact.
    *   Records audio evidence for a set duration after the alert is triggered.
*   **Privacy-First:** Utilizes on-device processing to ensure user privacy while maintaining low-false-positive detection.
*   **Customizable:** Users can define their own secret trigger words and confirmation windows to prevent accidental alerts.

## Tech Stack
*   **Voice Processing:** Vosk (for optional offline Speech-to-Text).
*   **Communication:** Twilio API for SMS and automated voice calls.
*   **Intelligence:** Integration with Grok (xAI) for legacy Luna compatibility.
*   **Location Services:** Live GPS tracking and Google/Brave Maps integration.

## Configuration & Setup
To run SafeVoice, copy the provided configuration template to a `.env` file and fill in your specific credentials.

### Essential Environment Variables:
| Variable | Description |
| :--- | :--- |
| `USER_NAME` | Your name used in emergency alerts. |
| `TRIGGER_PHRASES` | Comma-separated list (e.g., `help,bachao,amma,emergency`). |
| `CONFIRMATION_TIMEOUT` | Seconds to wait (user can say 'cancel' to abort). |
| `PRIMARY_CONTACT_PHONE` | Number for the automated voice call. |
| `TWILIO_ACCOUNT_SID` | Your Twilio Account SID. |
| `OFFLINE_STT` | Set to `true` to use the offline Vosk model. |

## 📁 Project Structure
The repository contains the following core components:
*   `luna_v1-main`: Core logic and legacy Luna configurations.
*   `recordings/`: Directory for saving evidence audio files.
*   `logs/`: Directory for system operation logs.
