# Hardware Monitor System

My first semi-completed program built with Python and Flask!

## Overview

This program is designed to monitor and display hardware performance in real time such as temperatures,percentages and
even the disk capacity and ram.

## Features

-Cpu temperature monitoring
-Gpu temperature monitoring
-Ram usage monitoring
-Disk usage,capacity monitoring
-Graphical Dashboard

## Libraries and Programming Languages Used
-Python
-Javascript
-Flask
-HTML
-CSS
-JavaScript
-LibreHardwareMonitor
-.NET



## Project Structure

Hardware-monitor-system/
│
├── LHMBridge/
│   └── Class1.cs
│
├── templates/
│   └── dashboard.html
|── .gitignore
├── app.py
├── collector.py
├── desktop.py
├── desktop.runtimeconfig.json
├── InfraMonitor.spec
├── README.md
└── temperaturemonitor.py

## Instalation and Setup

1. Clone the repository
git clone https://github.com/dimitriosgkortsilas07/Hardware-monitor-system.git

2. Navigate to the project directory
cd Hardware-monitor-system

3. Create a virtual environment
python -m venv venv

4. Activate the virtual environment
Windows:
venv\Scripts\activate

5. Install dependencies
python -m pip install -r requirements.txt

6. Note!
If you want the temp of the cpu to be displayed run VSC as administrator because LibreHardwareMonitor cant take this kind of metrics because of Windows

7. Run application
python desktop.py