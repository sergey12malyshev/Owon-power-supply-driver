#!/usr/bin/env python3

''''
Example of using the driver SCPI driver for SPE3051 Owon Power supply 
'''

from owon_ps import OwonPowerSupply

import time
import serial

owon = OwonPowerSupply('COM7')

owon.on_remote_mode()  # not necessary

print("Start test....")

print(f"ID:{owon.get_identity()}")
owon.output_off()

time.sleep(0.1)

owon.set_voltage(12.5)
owon.set_current(1.0)

owon.set_voltage_limit(30.0)
owon.set_current_limit(5.0)
time.sleep(0.5)

owon.output_on()

print(f"{owon.get_outputState()}")
print(f"{owon.get_voltage()}")
print(f"{owon.get_current()}")
print(f"{owon.get_voltage_limit()}")
print(f"{owon.get_current_limit()}")
print(f"{owon.get_power()}")
print(f"{owon.get_all_parametrs()}")

owon.on_local_mode()  # not necessary

owon.disconnect

print("End test....")
