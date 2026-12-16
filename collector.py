import psutil
from pythonnet import load
import os
import subprocess
from datetime import datetime
def get_metrics():
    disk=psutil.disk_usage("C:\\")
    memory=psutil.virtual_memory()
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory":psutil.virtual_memory(),
        "disk":psutil.disk_usage("C:\\"),
        'totalmemory':round(memory.total/(1024**3),2),
        "memorypercentage":memory.percent,
        "diskpercentage":disk.percent,
        "usedmemory":round(memory.used/(1024**3),2),
        "total":round(disk.total/(1024**3),2),
        "used":round(disk.used/(1024**3),2),
        "free":round(disk.free/(1024**3),2),
        "percent":disk.percent

    }
def get_colors(value):
    if value<15:
        xroma="#0000FF"
    elif value<40:
        xroma="#00FF00"
    elif value<70:
        xroma="#FFA500"
    elif value>90:
        xroma="#FF0000"
    return xroma
def get_health():
    if psutil.cpu_percent(interval=1)>90 and psutil.virtual_memory().percent>90 :
        return "System Overloading:Cause Ram and Cpu Usage Too High"
    elif psutil.disk_usage("/").percent>90:
        return "System Disk Capacity Critically Low:Cause Uknown"
    elif psutil.cpu_percent(interval=1)>98:
        return "System Overloading:Cpu Usage Really High"
    else:
        return "Everything is Okay :)"
def get_date():
    return datetime.now().strftime("%d-%m-%Y %H:%M")

if __name__ == "__main__":
    print(get_metrics())