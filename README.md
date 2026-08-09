# FNAF JUMPSCARE V 0.1.0

A stealthy, background Python script that runs quietly in the Windows tray/background and has a microscopic chance of triggering a fullscreen, transparent jumpscare animation with audio. Perfect for harmless long-term pranks on a friend's machine or your own setup (I did not write this README lol).

## 🚀 Features

* **True Window Transparency**: Only the GIF animation appears on screen. Your desktop background and open apps remain visible underneath.
* **Smart Screen Stretching**: Automatically detects the host machine's primary monitor resolution and stretches the jumpscare to fit perfectly.
* **Silent Background Operation**: Runs completely hidden in the background without keeping an annoying command prompt terminal open.
* **Ultra-Rare Chance Engine**: Checks every 15 minutes with a strict 1-in-10,000 chance to trigger, making it completely unpredictable.
* **Global Escape Failsafe**: Pressing the `Escape` key anywhere on the PC at any time instantly kills the entire application from memory.

---

## 🛠️ Prerequisites & Setup

### 1. File Preparation
Place your files together in the **exact same folder**. Your directory must look like this:
```text
📂 Jumpscare-Project/
├── 📄 jumpscare.pyw                             # The main script (must end in .pyw)
├── 📄 requirements.txt                          # Dependency list
├── 🖼️ fnaf-foxy-jumpscare1.gif                  # Your transparent GIF asset
└── 🎵 five-nights-at-freddys-2-full-scream-sound.mp3 # Your jumpscare audio asset
```

### 2. Install Dependencies
Open your Command Prompt (`cmd`) or Terminal inside that project folder and run:
```bash
pip install -r requirements.txt
```

---

## 💻 How to Use

### Running it Manually
Simply **double-click** on `jumpscare.pyw`. 
Because it uses the `.pyw` file extension, **nothing will visibly happen** when you run it. It is silently sitting in your computer's RAM, running its 15-minute timers.

### 🛑 How to Turn it Off (Failsafe)
* Press the **`Escape`** key anywhere on the keyboard. 
* Even if the jumpscare isn't showing, the script is always listening globally and will completely close itself instantly.

---

## 🏁 How to Make It Start Automatically with Windows

To ensure the prank survivals a computer reboot, follow these steps to add it to the Windows Startup sequence:

1. **Create a Shortcut**: Right-click your `jumpscare.pyw` file and select **Show more options** -> **Create shortcut**.
2. **Open Startup Folder**: Press `Windows Key + R` to open the Run dialog box. Type `shell:startup` and hit **Enter**.
3. **Move the Shortcut**: Cut (`Ctrl + X`) the shortcut you created in Step 1, and paste (`Ctrl + V`) it directly into the Startup folder that just opened.

The script will now launch silently in the background every single time the computer turns on.

---

## ⚠️ Disclaimer
This script is intended for educational purposes and lightweight, consensual pranks among friends. Do not install this on devices where critical work, presentations, or medical operations are being conducted, as sudden visual/audio interruptions can cause data loss or extreme distress. ( YAP YAP YAP)
