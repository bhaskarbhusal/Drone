"""
DJI Tello Drone Control Script
--------------------------------
Controls a real DJI Tello drone over Wi-Fi using the `djitellopy` library.

SETUP:
1. Connect your computer to the Tello's Wi-Fi network (e.g. "TELLO-XXXXXX")
2. Install the required library:
       pip install djitellopy
3. Run this script:
       python tello_drone_control.py

SAFETY:
- Fly in a large, open, indoor space or outdoors away from people/obstacles.
- Keep the drone in sight at all times.
- Make sure the battery is above 20% before takeoff.
"""

from djitellopy import Tello
import time


def connect_drone() -> Tello:
    """Connect to the Tello and print status info."""
    drone = Tello()
    drone.connect()
    print(f"Battery: {drone.get_battery()}%")
    print(f"Temperature: {drone.get_temperature()}°C")

    if drone.get_battery() < 20:
        raise RuntimeError("Battery too low for safe flight. Please recharge.")

    return drone


def basic_flight_pattern(drone: Tello):
    """Take off, fly a simple square pattern, then land."""
    print("Taking off...")
    drone.takeoff()
    time.sleep(2)

    # Rise to a safe cruising height
    drone.move_up(50)      # move up 50 cm
    time.sleep(1)

    # Fly in a square (each side 60 cm)
    for _ in range(4):
        drone.move_forward(60)
        time.sleep(1)
        drone.rotate_clockwise(90)
        time.sleep(1)

    print("Landing...")
    drone.land()


def emergency_stop(drone: Tello):
    """Immediately cuts motors — use only in emergencies."""
    drone.emergency()


def main():
    drone = connect_drone()
    try:
        basic_flight_pattern(drone)
    except Exception as e:
        print(f"Error during flight: {e}")
        print("Attempting emergency landing...")
        drone.land()
    finally:
        drone.end()  # Close the connection


if __name__ == "__main__":
    main()
