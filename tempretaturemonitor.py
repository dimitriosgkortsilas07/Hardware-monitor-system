
from pythonnet import load


load("coreclr")
from pathlib import Path
import clr
import os
import sys
import time


dll_dir = Path(
    r"C:\infra-monitor\LHMBridge\bin\Debug\net10.0"
)
runtime_dir = dll_dir / "runtimes" / "win-x64" / "lib" / "net10.0"

sys.path.append(str(dll_dir))
sys.path.append(str(runtime_dir))


clr.AddReference(str(runtime_dir / "LibreHardwareMonitorLib.dll"))
clr.AddReference(str(dll_dir / "System.Management.dll"))

from LibreHardwareMonitor.Hardware import Computer, SensorType

computer = Computer()

computer.IsCpuEnabled = True
computer.IsGpuEnabled = True
computer.IsMotherboardEnabled = True

computer.Open()


def get_temperatures():
    data_temp={
                "cpu_temp":None,
                "cpu_name":None,
                "gpu_temp":None,
                "gpu_name":None,
                "gpu_value":None
            }
        
    
    for hardware in computer.Hardware:
        hardware.Update()

        hardware_type = hardware.HardwareType.ToString()


        if hardware_type == "Cpu":
            data_temp["cpu_name"] = hardware.Name

        elif hardware_type.startswith("Gpu"):
            data_temp["gpu_name"] = hardware.Name

        for sensor in hardware.Sensors:
            if sensor.SensorType == SensorType.Load:
                if str(sensor.Name) == "GPU Core":
                    data_temp["gpu_value"] = float(sensor.Value) if sensor.Value is not None else None

            if sensor.SensorType == SensorType.Temperature:


                if sensor.Value is None:
                    continue

                if hardware_type == "Cpu" and "Tctl/Tdie" in sensor.Name:
                    data_temp["cpu_temp"] = round(float(sensor.Value),2)

                elif hardware_type.startswith("Gpu") and "GPU Core" in sensor.Name:
                    data_temp["gpu_temp"] = float(sensor.Value)

    return data_temp