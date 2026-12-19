# AI Countengify

A Python desktop application for monitoring vehicle occupancy in real time using OpenCV Haar cascade face detection. When the detected passenger count exceeds a vehicle's limit, the system captures a snapshot, sends an email alert with the image attached, and triggers a local audio/visual popup.

## Features
- **Vehicle Selection UI:** Tkinter-based interface supporting three vehicle modes with configurable passenger limits:
  - **Car / Taxi** (limit: 5)
  - **Van** (limit: 10)
  - **Bus** (limit: 20)
- **Live Occupancy Detection:** Uses OpenCV (`haarcascade_frontalface_default.xml`) on webcam input to count passengers in real time.
- **Automated Email Alerts:** Sends an email when operations start and an overload warning with `overloaded.jpg` attached when capacity is exceeded.
- **Local Alert Popup:** Displays a warning window with the captured image and plays `alert.mp3`.

## Project Structure
- `app.py` — Entry point UI for entering the vehicle number and launching monitoring.
- `monitor.py` — Vehicle selection UI, OpenCV camera loop, and Gmail SMTP email logic.
- `alert.py` — Overload warning popup window and audio alert playback.
- `haarcascade_frontalface_default.xml` — Pretrained OpenCV Haar cascade model for face detection (sourced externally, not authored by this project).
- `*.png`, `alert.mp3` — UI images and alert sound asset.

## Requirements
- Python 3.x
- A working webcam
- A Gmail account with a **16-character App Password** (for SMTP alerts)

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

## Configuration
Before running, open `monitor.py` and fill in your SMTP details in `video1()`, `video2()`, and `video3()`:

```python
email_sender = '' #Type email address of the sender 
email_password = '' #Type the password 
email_receiver = '' #Type email address of receiver
```
> Note: Your regular account password won't work here, for example: for Gmail, you need to type in the 16 character password

## How to Run
Run the application from the repository root so relative asset paths resolve properly:

```bash
python3 app.py
```

1. Enter the vehicle number and click **Submit** (this creates/updates `file.txt` locally).
2. Select the vehicle type (**Car**, **Van**, or **Bus**).
3. Press **Esc** to close the camera feed manually.

## Notes & Credits
- `haarcascade_frontalface_default.xml` is an external Haar cascade file from the web/OpenCV ecosystem rather than original project code.
- Detection uses frontal-face Haar cascades, so accuracy depends on lighting and camera angle.

