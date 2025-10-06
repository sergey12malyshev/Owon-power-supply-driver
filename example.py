#!/usr/bin/env python3

''''
Example of using the driver SCPI driver for SPE3051 Owon Power supply 
'''

from owon_ps import OwonPowerSupply

import time
import serial
import serial.tools.list_ports
import sys

SPE3051_MAX_VOLTAGE = 30.0
SPE3051_MAX_CURRENT = 5.0

COM_PORT = 'COM7'

def check_com_port(port_name):
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if port.device == port_name:
            return True
    return False

def resetAllParametrs():
    owon.set_voltage(0)
    owon.set_current(0)
    owon.set_voltage_limit(1)
    owon.set_current_limit(0.1)
    owon.output_off()
    

if check_com_port(COM_PORT) == False:
    print("ERROR: The specified COM port was not detected!")
    sys.exit(1)

owon = OwonPowerSupply(COM_PORT)

print("Start test....")

owon.on_remote_mode()  # not necessary

print(f"ID:{owon.get_identity()}")
owon.output_off()

time.sleep(0.1)

owon.set_voltage_limit(SPE3051_MAX_VOLTAGE)
owon.set_current_limit(SPE3051_MAX_CURRENT)

owon.set_voltage(12.5)
owon.set_current(1.0)

time.sleep(0.1)

owon.output_on()

time.sleep(0.1)

print(f"{owon.get_outputState()}")
print(f"{owon.get_voltage()}")
print(f"{owon.get_current()}")
print(f"{owon.get_voltage_limit()}")
print(f"{owon.get_current_limit()}")
print(f"{owon.get_power()}")
print(f"{owon.get_all_parametrs()}")

time.sleep(5)

resetAllParametrs()

owon.on_local_mode()  # not necessary

owon.disconnect

print("End test....")

sys.exit(0)
