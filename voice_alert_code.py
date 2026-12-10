import subprocess
from time import sleep
from gpiozero import DigitalInputDevice

# Physical Pin 11 corresponds to BCM GPIO 17
ir_sensor = DigitalInputDevice(17)


def trigger_alert():
    print("Alert! Danger! Object is too near.")
    # Generate the female voice audio file using pico2wave
    subprocess.run([
        "pico2wave",
        "-w",
        "/tmp/alert.wav",
        "Alert! Danger! Object is too near.",
    ])
    # Play the generated audio file through the Bluetooth speaker
    subprocess.run(["paplay", "/tmp/alert.wav"])


print("Monitoring area... Press Ctrl+C to stop.")

try:
    while True:
        # Most IR sensors pull the pin LOW (0) when an object is detected
        if ir_sensor.value == 0:
            trigger_alert()
            # Wait 3 seconds before repeating
            sleep(3)
        sleep(0.1)

except KeyboardInterrupt:
    print("Monitoring stopped.")