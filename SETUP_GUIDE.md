# Setup Guide for Screen Recorder

## Prerequisites

Before running the Screen Recorder application, you need to install Python on your Windows system.

## Step 1: Install Python

1. **Download Python**
   - Go to [https://python.org/downloads/](https://python.org/downloads/)
   - Download Python 3.8 or higher (recommended: Python 3.11)

2. **Install Python**
   - Run the downloaded installer
   - **IMPORTANT**: Check "Add Python to PATH" during installation
   - Choose "Install Now" or customize installation as needed

3. **Verify Installation**
   - Open Command Prompt (cmd)
   - Type: `python --version`
   - You should see something like: `Python 3.11.x`

## Step 2: Install Application Dependencies

### Option A: Automatic Installation (Recommended)
1. Double-click `install_and_run.bat`
2. The script will automatically install dependencies and run the application

### Option B: Manual Installation
1. Open Command Prompt in the application folder
2. Run: `python -m pip install -r requirements.txt`
3. Run: `python main.py`

## Step 3: Run the Application

After installation, you can run the application by:
- Double-clicking `install_and_run.bat`, or
- Running `python main.py` in Command Prompt

## Troubleshooting

### Python Not Found Error
If you get "Python was not found" error:
1. Reinstall Python and make sure to check "Add Python to PATH"
2. Restart your computer after installation
3. Try using `py` instead of `python` command

### Permission Errors
If you get permission errors:
1. Run Command Prompt as Administrator
2. Try the installation commands again

### Package Installation Fails
If pip installation fails:
1. Update pip: `python -m pip install --upgrade pip`
2. Try installing packages individually:
   ```
   python -m pip install opencv-python
   python -m pip install pyautogui
   python -m pip install numpy
   python -m pip install Pillow
   ```

### Antivirus Warnings
Some antivirus software may flag screen capture applications:
1. Add the application folder to your antivirus exclusions
2. The application is safe - it only captures your own screen

## System Requirements

- **Operating System**: Windows 10 or Windows 11
- **Python**: Version 3.7 or higher
- **RAM**: At least 4GB (8GB recommended for longer recordings)
- **Storage**: Sufficient space for video files
- **Permissions**: Ability to capture screen content

## First Run

1. Start the application
2. Configure your preferred settings (buffer duration, FPS)
3. Click "Start Recording" to begin monitoring
4. Click "Stop & Save" when you want to save the last N minutes
5. Choose where to save your video file

## Performance Notes

- Start with default settings (10 minutes buffer, 10 FPS)
- Adjust based on your system performance and needs
- Higher FPS = better quality but more CPU/memory usage
- Longer buffer = more memory usage

## Getting Help

If you encounter issues:
1. Check this setup guide
2. Review the main README.md file
3. Ensure your system meets the requirements
4. Try running with lower settings (shorter buffer, lower FPS)
