# Real-World Robot Analysis: SunFounder PiDog

August 5, 2026 · [PDF](Robot_Analysis_PiDog.pdf) · [Word](Robot_Analysis_PiDog.docx)

An analysis of the robot I'd go on to build all semester:
- **Sensors:** ultrasonic (2–400 cm, 40 kHz), nose camera (color and face detection), 6-DOF SH3001 IMU, dual touch, sound direction.
- **Actuators:** 12 metal-gear servos (8 legs, 3 head, 1 tail), a speaker, an 11-channel RGB light board.
- **Autonomy level:** semi-autonomous; it reacts in a closed loop but needs commands and supervision.
- **Safety concerns:** servo stall from bad assembly or skipping calibration, and single-direction sensing that can't detect a table edge. Mitigations: calibrate first, and run it on the floor or supervised.

---
[← Back to portfolio home](../../README.md)
