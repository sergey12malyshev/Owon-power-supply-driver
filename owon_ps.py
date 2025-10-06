#!/usr/bin/env python3
# -*- coding: utf-8 -*-

''''
Owon Power supply SCPI driver
The driver is based on the manual: Single Channel DC Power Supply Programming Manual 
Tested on Owon SPE3051, using USB connect (virtual COM)
https://github.com/sergey12malyshev
'''
__version__ = "0.0.1"
__status__ = "Production"

import serial


class OwonPowerSupply:

    def __init__(self, port='COM7', baudrate=115200, timeout=0.25):
        try:
            self.serial_port = serial.Serial(port, baudrate, timeout=timeout)
            print(f"COM-port {port} open successfully.")
        except serial.SerialException as e:
            print(f"Error opening COM port {port}: {e}")
            self.serial_port = None

    def __del__(self):
        self.serial_port.close()
        print("Port close")

    def disconnect(self):
        self.serial_port.close()

    def send(self, command):
        if self.serial_port and self.serial_port.isOpen():
            try:
                self.serial_port.write(bytes(command, 'utf-8') + b"\n")
                print(f"Send: {command}")
            except serial.SerialException as e:
                print(f"Error sending data: {e}")
            response = self.serial_port.readline().decode('utf-8').strip()
            return response
        else:
            print("Error: COM port is not open or not ideated.")

    def output_on(self):
        return self.send(f"OUTPut ON")

    def output_off(self):
        return self.send(f"OUTPut OFF")

    def get_outputState(self):
        return self.send(f"OUTPut?")

    def get_identity(self):
        return self.send("*IDN?")

    # Resets the oscilloscope to the factory default settings.
    def reset_config(self):
        return self.send(f"*RST")

    def on_local_mode(self):
        return self.send(f"SYST:LOC")

    def on_remote_mode(self):
        return self.send(f"SYST:REM")

    def set_voltage(self, voltage):
        return self.send(f"VOLTage {voltage:.3f}")

    def get_voltage(self):
        return float(self.send("VOLTage?"))
    
    def measure_voltage(self):
       return float(self.send("MEASure:VOLTage?"))

    def set_voltage_limit(self, voltage):
        return self.send(f"VOLTage:LIMit {voltage:.3f}") # min 1V

    def get_voltage_limit(self):
        return float(self.send("VOLTage:LIMit?"))

    def set_current(self, current):
        return self.send(f"CURRent {current:.3f}")

    def get_current(self):
        return float(self.send("CURRent?"))
    
    def measure_current(self):
        return float(self.send("MEASure:CURRent?"))

    def set_current_limit(self, current):
        return self.send(f"CURRent:LIMit {current:.3f}") # min 100 mA

    def get_current_limit(self):
        return float(self.send("CURRent:LIMit?"))

    def get_power(self):
        return float(self.send("MEAS:POW?"))

    def get_all_parametrs(self):
        return self.send("MEASure:ALL:INFO?")
