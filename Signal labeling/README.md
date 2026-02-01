 ECG ANALYSIS SYSTEM
1. Project Overview

This project implements an advanced Electrocardiogram (ECG) Analysis System designed to detect cardiac arrhythmias with high precision. Unlike traditional single-lead detectors, this system utilizes a Dual-Lead Fusion approach based on the Pan-Tompkins algorithm to significantly reduce false alarms caused by motion artifacts and noise.

The core of this project is a robust Desktop Application (v10.0) built with Tkinter, supporting real-time hardware monitoring (via Arduino/AD8232), complex offline analysis, and secure database storage.

Key Features

Dual-Lead Sensor Fusion: Combines energy integrals from two orthogonal leads (e.g., MLII and V1) to validate true heartbeats, achieving ~100% Positive Predictivity on noisy datasets.

Adaptive Preprocessing: Automatically resamples input signals from various frequencies (360Hz, 500Hz, etc.) to a standardized 250Hz for consistent processing.

White-box Classification: Uses explainable rule-based logic to detect Arrhythmia (AFib), Tachycardia, Bradycardia, and potential Myocardial Ischemia.

Secure Storage: Implements JSON serialization with Zlib compression for efficient and secure data storage (SQLite).

2. Project Structure

The project is organized as follows:

[Class]_[Group]_[TopicName]/
│
├── docs/                           # Documentation & Reports
│   ├── Report.pdf                  # Full Technical Report
│   └── Slides.pptx                 # Presentation Slides
│
├── src/                            # Source Code
│   ├── main_desktop_v10.py         # Desktop App Entry Point (Tkinter)
│   ├── modules/                    # Core Logic Modules
│   │   ├── ecg_processor.py        # DSP Algorithms (Pan-Tompkins, Filters)
│   │   └── database.py             # SQLite Management Class
│   └── assets/                     # UI Assets (Icons, Images)
│
├── data/                           # Test Datasets
│   ├── mit_bih_samples/            # CSV samples from MIT-BIH Database
│   └── ecg_database.sqlite         # Sample Database with history
│
├── requirements.txt                # Python Dependencies
└── README.md                       # Project Documentation

3. Prerequisites

Ensure your system meets the following requirements before running the software:

Operating System: Windows 10/11, macOS, or Linux (Ubuntu 20.04+).

Python Version: Python 3.8 or higher.

Hardware (Optional): Arduino with AD8232 sensor (for Real-time Hardware Mode).
4. Installation Guide

Follow these steps to set up the development environment:

Step 1: Extract the Package
Unzip the deliverables into a directory on your local machine.

Step 2: Install Dependencies
Open your terminal or command prompt, navigate to the project root directory, and run:

pip install -r requirements.txt



> Note: The requirements.txt includes: numpy, pandas, scipy, matplotlib, and pyserial.

5. How to Run

Follow these instructions to launch the application:

Navigate to the project root directory in your terminal/command prompt.

Run the following command:

python main.py



Usage Modes:

File Analysis (Offline): Go to the "Analysis" tab, click "Load CSV", select a file from the data/ folder (e.g., 219.csv), and view the detection results.

Real-time Simulation: Go to the "Real-time" tab and click "Start Simulation" to see the detection algorithm running with simulated data.

Hardware Monitor: Connect your Arduino via USB, ensure the correct COM port is detected, and click "Start Hardware" in the Real-time tab.

6. Testing Data & Benchmarks

The data/ folder contains specific records from the MIT-BIH Arrhythmia Database used to validate the system:

Record 100.csv: Normal Sinus Rhythm (Baseline test).

Record 219.csv: Atrial Fibrillation with high noise (Stress test for Dual-Lead Fusion).

Record 213.csv: PVCs and arrhythmia (Morphology test).

Performance Note: The system achieves a sensitivity of 96.5% and a positive predictivity of 98.2% across these datasets.

7. Troubleshooting

Error: ModuleNotFoundError: Ensure you have installed all requirements using pip install -r requirements.txt.

Serial Port Error: If running in Hardware Mode, ensure the Arduino is connected and not being used by another program (like the Arduino IDE Serial Monitor). If no hardware is available, please switch to "Simulation Mode" in the GUI.

Tkinter Errors: On Linux, you might need to install Tkinter separately (e.g., sudo apt-get install python3-tk).