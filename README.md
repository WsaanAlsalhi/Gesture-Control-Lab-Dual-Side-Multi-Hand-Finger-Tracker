#  Gesture Control Lab – Dual-Side Multi-Hand Finger Tracker

> Real-time **multi-hand finger tracking** using **OpenCV** and **MediaPipe**, capable of counting fingers from **both palm and back sides** of the hand.  
> Supports up to **50 hands**, **Full HD display**, and **fullscreen tracking**.

---

##  Features

-  Tracks **unlimited hands** in real-time  
-  Counts **raised fingers per hand** and **total across all hands**  
-  Detects **hand side (Left / Right)**  
-  Detects **hand orientation (Palm / Back)**  
-  Accurate detection from **both front and back sides of the hand**  
-  Runs in **fullscreen mode** with **HD resolution (1080p)**  
-  Fast and stable performance (60 FPS capable)  
-  Built with **MediaPipe + OpenCV**

---

## How It Works

The system uses MediaPipe’s 21 hand landmarks to detect fingers and classify whether each one is up or down.
It automatically adjusts counting logic when the hand is flipped (back vs. palm).

🔹 Orientation Detection

Uses Z-axis landmark depth to detect palm or back orientation.

Inverts finger-counting logic accordingly.

🔹 Finger Counting Logic

For each finger:

Compares the tip (landmark 8, 12, 16, 20) and lower joints (PIP/DIP) in Y-axis.

Ignores small movements using a confidence threshold.

The thumb is counted based on horizontal distance (X-axis) and hand side (Left / Right).

## Controls
Key	Action
q	Quit the program

## Technologies Used
Library	Purpose
MediaPipe
	Hand landmark detection
OpenCV
	Real-time video capture and rendering
  Python	Programming language

## Future Improvements : 

 Gesture-based controls (e.g., volume, brightness)
 Display FPS and performance stats
 Toggle fullscreen with F key
 Export hand landmarks to CSV / JSON
 Integration with Arduino / Robotics


