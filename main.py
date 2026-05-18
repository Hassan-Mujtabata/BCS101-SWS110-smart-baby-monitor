import machine, time
from machine import Pin
import network
from utime import sleep

ssid = input("Enter WiFi SSID: ")
password = input("Enter WiFi Password: ")

print("Attempting to connect to WiFi")
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)

if password:
    sta_if.connect(ssid, password)
else:
    sta_if.connect(ssid)

while not sta_if.isconnected():
    print(".", end="")
    time.sleep(0.1)

print("\nConnected!")

mic = machine.ADC(machine.Pin(35))
red = Pin(15, Pin.OUT)
yellow = Pin(21, Pin.OUT)
green = Pin(5, Pin.OUT)

while True:
    mic_reading = int((2**(16-10))*mic.read())

    if mic_reading <= 131000:
        yellow.off()
        red.off()
        green.on()
        sleep(0.5)
        print("attention not needed")

    elif mic_reading > 131000 and mic_reading < 135000:
        green.off()
        red.off()
        yellow.on()
        sleep(0.5)
        print("attention needed")

    else:
        green.off()
        yellow.off()
        red.on()
        sleep(0.5)
        print("attention needed urgently")

    print(mic_reading)
    time.sleep(1/44100)
