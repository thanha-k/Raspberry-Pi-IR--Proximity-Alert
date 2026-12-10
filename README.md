# Raspberry Pi IR Proximity Alert System

## Project Overview

The Raspberry Pi IR Proximity Alert System is a safety-oriented project that detects nearby objects using an Infrared (IR) sensor and generates voice warnings through a Bluetooth speaker.

The system is developed using a Raspberry Pi 5 and Python. When the IR sensor detects an object, the Raspberry Pi generates a female voice alert using Text-to-Speech (TTS) and plays the warning through a Bluetooth speaker.

The system provides an audio warning to alert people when an object comes too close.

## Project Demonstration

The system generates the following voice warning:

**"Alert! Danger! Object is too near."**

## Components Used

- Raspberry Pi 5
- IR Proximity Sensor
- Bluetooth Speaker
- Jumper Wires
- Power Supply
- Python

## Software and Libraries

- Python
- GPIO Zero
- Pico2wave – Text-to-Speech voice generation
- Paplay – Audio playback
- Subprocess – Executing system commands in Python

## Working Principle

1. The IR sensor continuously monitors the surrounding area for nearby objects.
2. The sensor is connected to GPIO 17 of the Raspberry Pi (Physical Pin 11).
3. When an object is detected, the IR sensor sends a LOW signal to the Raspberry Pi.
4. The Python program reads the sensor's digital output.
5. When an object is detected, the system generates a female voice warning using `pico2wave`.
6. The generated audio file is played through the Bluetooth speaker using `paplay`.
7. The system waits for 3 seconds before repeating the alert if an object is still detected.

## Project Image

![Raspberry Pi IR Proximity Alert System](voice_alert_image.jpeg)

## Source Code

The complete Python source code is available in:

`voice_alert_code.py`

## How to Run the Project

1. Connect the IR sensor to the Raspberry Pi.
2. Configure the Bluetooth speaker and make sure it is connected.
3. Ensure Python and the required software dependencies are installed.
4. Run the Python program using:

```bash
python3 voice_alert_code.py
```

5. Bring an object within the detection range of the IR sensor.
6. The system will generate a voice warning through the Bluetooth speaker.

To stop the program, press `Ctrl + C`.

## Applications

- Proximity warning systems
- Obstacle detection
- Safety alert systems
- Assistive warning systems
- Object detection in restricted areas

## Limitations

- The detection range depends on the IR sensor.
- The system requires a working Bluetooth speaker for audio alerts.
- The sensor's detection performance can be affected by the object's surface and surrounding conditions.
- The current implementation uses a fixed 3-second delay between repeated alerts.

## Future Improvements

- Add an LED indicator along with the voice warning.
- Introduce multiple alert levels based on distance.
- Improve the alert system with additional sensors.
- Add a configurable detection range and alert interval.

## Conclusion

This project demonstrates how a Raspberry Pi, an IR sensor and Python-based Text-to-Speech technology can be combined to develop a simple proximity alert system.

It provided practical experience in GPIO interfacing, sensor monitoring, Python programming, audio generation and Bluetooth communication.
