🎞️ GIF Display Linux & Windows

Display animated GIFs in multiple independent windows.

GIF Display is a lightweight desktop application written in Python and PyQt6. It allows you to open animated GIF files in separate windows, launch multiple instances of the same animation, and display several GIFs simultaneously.

Designed for Linux and Windows.

---

✨ Features

- 🖼️ Add multiple GIF files.
- 🚀 Open animations in separate windows.
- 🔁 Launch the same GIF multiple times.
- 🎬 Display multiple animations simultaneously.
- 🪟 Move and resize GIF windows independently.
- 🔍 Preserve GIF aspect ratio when resizing.
- 🌫️ Transparent window backgrounds.
- ⚡ Smooth GIF animation playback.
- 💾 Save the GIF file list between sessions.
- 🐧 Linux support.
- 🪟 Windows support.

---

🖥️ Screenshots

Screenshots of the application will be added here.

---

🛠️ Technologies

Technology| Purpose
Python 3| Main programming language
PyQt6| Graphical user interface
QMovie| GIF animation playback
PyInstaller| Creating Windows executable files
Pillow| Optional image processing

---

📋 Requirements

- Python 3
- pip
- PyQt6

Additional dependencies are listed in "requirements.txt".

---

🐧 Installation on Linux

1. Install Python and required tools

On Ubuntu, open a terminal:

sudo apt update
sudo apt install python3 python3-pip python3-venv

2. Clone the repository

git clone https://github.com/YOUR_USERNAME/gif-display-linuks.git

Replace "YOUR_USERNAME" with your GitHub username.

3. Enter the project directory

cd gif-display-linuks

4. Create a virtual environment

python3 -m venv .venv
source .venv/bin/activate

5. Install dependencies

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

6. Run the application

python gif_display.py

---

🪟 Installation on Windows

1. Install Python

Download Python from:

https://www.python.org/downloads/windows/

During installation, enable:

Add Python to PATH

2. Clone the repository

Open PowerShell:

git clone https://github.com/YOUR_USERNAME/gif-display-linuks.git

3. Enter the project directory

cd gif-display-linuks

4. Create a virtual environment

py -m venv .venv

5. Activate the environment

.venv\Scripts\Activate.ps1

6. Install dependencies

py -m pip install --upgrade pip
py -m pip install -r requirements.txt

7. Run the application

py gif_display_windows.py

---

📦 Dependencies

All Python dependencies are listed in:

"requirements.txt"

Install them using:

python -m pip install -r requirements.txt

Current dependencies:

- PyQt6 – graphical interface and GIF playback.
- PyInstaller – creating standalone executable files.
- Pillow – optional image processing.

---

🎮 How to Use

1. Launch the application.
2. Click Add GIF to select GIF files.
3. Select a GIF from the list.
4. Click RUN GIF to open an animation window.
5. Click RUN GIF again to open another independent window.
6. Repeat to display multiple animations simultaneously.

Multiple GIF Windows

You can:

- Open different GIF files in separate windows.
- Open the same GIF multiple times.
- Display several animations simultaneously.
- Move and resize each window independently.

Closing one GIF window does not close the other animation windows.

---

🏗️ Creating a Windows Executable

You can package the Windows application into a standalone ".exe" file using PyInstaller.

Run these commands in Windows PowerShell.

1. Install PyInstaller

py -m pip install pyinstaller

2. Build the executable

py -m PyInstaller --onefile --windowed --name GIF-Display-Windows gif_display_windows.py

3. Find the executable

The generated file will be located in:

dist/GIF-Display-Windows.exe

Build the executable on Windows to produce a Windows application.

---

📁 Project Structure

gif-display-linuks/
│
├── gif_display.py
├── gif_display_windows.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── build/
└── dist/

---

🚧 Future Improvements

Planned features and possible improvements:

- [ ] Individual pause and resume controls.
- [ ] GIF playback speed control.
- [ ] Remember window positions and sizes.
- [ ] Save individual GIF settings.
- [ ] More window customization options.
- [ ] Improved GIF management.
- [ ] Linux executable packaging.
- [ ] Windows installer.

---

🤝 Contributing

Suggestions and bug reports are welcome.

Please open an issue to report bugs or suggest improvements.

Contributions and public distribution of modified versions must comply with the project's custom license.

---

📄 License

This project is distributed under the GIF Display Custom License 1.0.

Permitted use

- Personal and non-commercial use.
- Running the application on Linux and Windows.
- Private modification of the source code.
- Creating personal backups.

Restrictions

Without prior written permission from the copyright owner, you may not:

- Sell the original software or modified versions.
- Publicly distribute modified versions.
- Publish modified versions as your own project.
- Incorporate the software into a paid product.
- Use the software commercially.

The original copyright owner retains the rights to the original software.

Third-party libraries and dependencies remain subject to their own licenses.

For complete terms, see the "LICENSE" (LICENSE) file.

For commercial licensing or distribution permissions, contact the copyright owner.

---

👨‍💻 Author

Matejowicz

Creator and developer of GIF Display Linux & Windows.

Made with 🐍 Python and ❤️ PyQt6.

---

⭐ If you find this project interesting, consider giving the repository a star!
