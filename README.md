GIF Display Linux & Windows

GIF Display is a Python application for displaying animated GIF files in separate, independent windows.

The application allows users to open multiple GIF animations at the same time. Every GIF is displayed in its own window, and the same GIF file can be opened repeatedly.

The project is designed for Linux and Windows.

Features

- Display animated GIF files in separate windows.
- Open multiple GIF windows simultaneously.
- Open the same GIF file multiple times.
- Start GIF animations manually using the RUN GIF button.
- Each click on RUN GIF opens another independent window.
- Close GIF windows independently.
- Resize GIF windows manually.
- Maintain separate animation windows.
- Simple graphical interface built with PyQt6.

Supported Operating Systems

- Linux (including Ubuntu)
- Windows 10
- Windows 11

Technologies

- Python
- PyQt6
- QMovie
- PyInstaller (for building Windows executables)
- Pillow (optional dependency for potential future image-processing features)

Requirements

- Python 3.10 or newer
- PyQt6
- PyInstaller (optional, required only to build a Windows executable)
- Pillow (optional)

Project Structure

gif-display-linuks/
│
├── gif_display.py
├── gif_display_windows.py
├── requirements.txt
├── README.md
├── LICENSE
│
└── gif_config_windows.json

The Windows configuration file is created by the application when needed.

Installation

Linux

1. Install Python 3 and pip.
2. Open a terminal in the project directory.
3. Install the dependencies:

python3 -m pip install -r requirements.txt

4. Run the application:

python3 gif_display.py

Windows

1. Install Python.
2. Open Command Prompt or PowerShell in the project directory.
3. Install the dependencies:

py -m pip install -r requirements.txt

4. Run the application:

py gif_display_windows.py

Building a Windows Executable

The Windows version can be packaged into a standalone executable using PyInstaller.

Run this command in the project directory:

py -m PyInstaller --onefile --windowed --name GIF-Display-Windows gif_display_windows.py

After the build process finishes, the executable should be available in the "dist" directory.

How to Use

1. Start the application.
2. Add GIF files to the application list.
3. Select the GIF you want to display.
4. Click RUN GIF.
5. Click RUN GIF again to open another window with the same GIF or select a different GIF.
6. Resize each window manually if needed.
7. Close individual windows whenever you want.

Independent GIF Windows

Each GIF animation runs in its own window.

Opening another GIF does not replace an already opened window.

You can display several animations simultaneously and control their windows independently.

The application uses manual launching: clicking RUN GIF opens one new GIF window.

Configuration

The Windows version uses a configuration file named:

gif_config_windows.json

This file stores the GIF file list used by the application.

License

This project is distributed under the GIF Display Custom License 1.0.

The license allows:

- Private use.
- Non-commercial use.
- Private modifications for personal purposes.

Without written permission from the author, the following activities are prohibited:

- Selling the original application.
- Selling modified versions.
- Publicly distributing modified versions.
- Publishing modified versions as your own work.
- Removing or changing the original author attribution.

The original author must be credited.

See the "LICENSE" file for the complete license terms.

Author

Matejowicz

Creator and developer of GIF Display Linux & Windows.

Made with Python and PyQt6.

---

Project: GIF Display Linux & Windows

Version: 1.0
