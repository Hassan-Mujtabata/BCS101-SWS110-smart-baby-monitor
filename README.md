# BCS101-SWS110-smart-baby-monitor
# BCS101-SWS110-smart-baby-monitor

MicroPython application for a smart baby care monitor using an ESP32, developed as a group project for BCS 101 / SWS 110 - Elements of Computing / Programming I.

## Overview

The monitor uses a sound sensor to detect a baby's cry and alerts the caregiver in real time through three LED indicators, each representing a different level of urgency. The device connects to Wi-Fi on startup and runs the detection loop indefinitely.

## How It Works

A microphone connected to the ESP32 continuously reads sound levels. The reading is scaled to 16-bit resolution and compared against defined thresholds to determine the appropriate alert level.

| LED | Threshold | Status |
|---|---|---|
| Green | reading <= 131,000 | No attention needed |
| Yellow | 131,000 < reading < 135,000 | Attention needed |
| Red | reading >= 135,000 | Urgent attention needed |

## Components

- ESP32 Board
- Sound sensor with microphone (pin 35)
- Green LED (pin 5)
- Yellow LED (pin 21)
- Red LED (pin 15)
- Resistors

## Running the Project

Requires MicroPython flashed on the ESP32.

1. Flash MicroPython onto the ESP32
2. Upload `main.py` to the board using Thonny or any MicroPython tool
3. On startup, enter your Wi-Fi SSID and password when prompted
4. The monitor will begin reading sound levels and lighting the appropriate LED

The circuit was designed and tested using the Wokwi simulator before hardware implementation.

## Course

BCS 101 / SWS 110 - Elements of Computing / Programming I

## Group

| ID | Name | Role |
|---|---|---|
| 20220002085 | Hassan Mujtaba | Group Lead |
| 20230003692 | M. Yazan Dalati | Member |
| 20230003374 | Badr Arabi | Member |
