# Robot HAT Hardware Components Documentation

August 19, 2026

The Robot HAT is a small board that snaps onto a Raspberry Pi 5. The Pi can think but can't move anything on its own: its pins are too weak to run motors, it can't read sensors that output voltage, and it has no speaker. The HAT adds a helper chip for motor and servo signals, a motor driver, a speaker, and a battery pack that powers both boards. A Pi 5 needs the newer V5 board, which comes in the PiDog V2 kit.

## Functions
- **Servo control:** the helper chip sends timed pulses, and the pulse length sets each servo's angle.
- **ADC:** turns a sensor's voltage into a number the Pi can read; one hidden channel reports battery level.
- **Digital pins:** time an ultrasonic echo to measure distance.
- **I2C, SPI and UART sockets:** plug-in points for extra sensors.

## Example: PiDog
PiDog uses exactly the 12 servo channels the board offers. The Pi works out each joint's next angle and the HAT sends the pulses. The distance sensor stops it before collisions, the IMU reports tilt and falls, touch triggers a tail wag and a bark, the camera finds faces, and a low battery makes it lie down. *The Raspberry Pi decides, and the board makes it happen.*

## Things to watch out for
1. **Power:** servos draw a lot at once and can shut the Pi off. Use charged batteries. The board gives 5 V at 3 A, but the Pi 5 asks for 5 A, which limits USB devices.
2. **Wiring:** a backward or misplaced servo plug can damage the joint or reverse it. Label the cables and center the servos before attaching the legs.
3. **Setup:** a Pi 5 needs the V5 board, the `robot-hat` library, I2C enabled, the speaker script run once, and a Pi 5 camera cable.

## Works cited
- SunFounder. "Features." [Robot HAT documentation](https://docs.sunfounder.com/projects/robot-hat/en/latest/features.html). Accessed 19 Sept. 2026.
- SunFounder. "Hardware Introduction." [Robot HAT documentation](https://docs.sunfounder.com/projects/robot-hat/en/latest/hardware_introduction.html). Accessed 19 Sept. 2026.
- SunFounder. [GitHub](https://github.com/sunfounder). Accessed 19 Sept. 2026.
- SunFounder. [PiDog documentation](https://docs.sunfounder.com/projects/pidog/en/latest/index.html). Accessed 19 Sept. 2026.

---
[← Back to portfolio home](../../README.md)
