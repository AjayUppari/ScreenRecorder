# Screen Recorder - Project Overview

## What This Application Does

This is a Windows desktop application that acts like a **CC (Closed Circuit) camera** for your computer screen. It continuously monitors and records your entire screen in the background, but only keeps the last configurable amount of time (default: 10 minutes) in memory.

### Key Features

✅ **Continuous Screen Monitoring**: Records your screen 24/7 while running
✅ **Circular Buffer**: Only stores the last N minutes (configurable)
✅ **On-Demand Save**: Click "Stop & Save" to export the last N minutes
✅ **Memory Efficient**: Automatically discards old frames to prevent memory overflow
✅ **Configurable Settings**: Adjust buffer duration and recording quality
✅ **User-Friendly GUI**: Simple interface with real-time status updates

## How It Works

1. **Continuous Recording**: The app captures screenshots at regular intervals (configurable FPS)
2. **Circular Buffer**: Frames are stored in a queue with automatic old-frame removal
3. **Memory Management**: Only keeps frames for the specified duration (e.g., 10 minutes)
4. **On-Demand Export**: When you click "Stop & Save", it exports all buffered frames as an MP4 video

## Use Cases

- **Security Monitoring**: Keep track of what happens on your screen
- **Activity Logging**: Record the last few minutes of work for review
- **Bug Reproduction**: Capture unexpected software behavior
- **Training/Documentation**: Save screen activity for tutorials
- **Incident Response**: Have a record of recent screen activity when issues occur

## Technical Architecture

### Core Components

1. **main.py** - Main application with GUI and recording logic
2. **config.json** - Configuration settings (buffer duration, FPS, etc.)
3. **Circular Buffer** - Efficient memory management using Python deque
4. **Multi-threading** - Separate threads for UI and screen capture
5. **Video Encoding** - OpenCV for MP4 video creation

### Technology Stack

- **GUI**: Tkinter (built into Python)
- **Screen Capture**: PyAutoGUI
- **Video Processing**: OpenCV (cv2)
- **Image Processing**: NumPy, Pillow
- **Data Structures**: Collections.deque for circular buffer
- **Threading**: Python threading for concurrent operations

### Memory Management

The application uses a **circular buffer** approach:
- Frames are stored in a `deque` (double-ended queue)
- When buffer reaches maximum size, oldest frames are automatically removed
- Memory usage is predictable and bounded
- No disk storage during recording (only in RAM)

## File Structure

```
screen-recorder/
├── main.py                 # Main application code
├── config.json            # Configuration settings
├── requirements.txt       # Python dependencies
├── install_and_run.bat    # Automated setup script
├── run.bat                # Quick launch script
├── README.md              # User documentation
├── SETUP_GUIDE.md         # Installation instructions
└── PROJECT_OVERVIEW.md    # This file
```

## Configuration Options

### Buffer Duration
- **Default**: 10 minutes
- **Range**: 1-60 minutes (or more)
- **Impact**: Longer duration = more memory usage

### FPS (Frames Per Second)
- **Default**: 10 FPS
- **Range**: 1-30 FPS recommended
- **Impact**: Higher FPS = better quality but more CPU/memory usage

### Output Format
- **Default**: MP4
- **Codec**: mp4v (compatible with most players)

## Performance Characteristics

### Memory Usage Example (1920x1080 screen)
- **10 FPS, 10 minutes**: ~2-3 GB RAM
- **5 FPS, 10 minutes**: ~1-1.5 GB RAM
- **10 FPS, 5 minutes**: ~1-1.5 GB RAM

### CPU Usage
- **Low**: Minimal CPU usage during recording
- **Spike**: Brief CPU usage during video export
- **Optimized**: Efficient frame capture with minimal system impact

## Security & Privacy

- **Local Only**: All recording stays on your computer
- **No Network**: No data transmitted anywhere
- **User Control**: You control when to start/stop and what to save
- **Temporary Storage**: Frames only in RAM until you choose to save

## Limitations

1. **Memory Dependent**: Longer buffers require more RAM
2. **Windows Only**: Designed specifically for Windows
3. **Single Monitor**: Captures primary display only
4. **No Audio**: Video only, no audio recording
5. **Python Required**: Needs Python runtime environment

## Future Enhancement Ideas

- Multi-monitor support
- Audio recording capability
- Automatic saving at intervals
- Compression options for smaller file sizes
- Hotkey support for quick save
- System tray integration
- Scheduled recording windows

## Installation Requirements

- Windows 10/11
- Python 3.7+
- 4GB+ RAM (8GB recommended)
- Sufficient disk space for video files
- Screen capture permissions

## Getting Started

1. **First Time**: Run `install_and_run.bat`
2. **Subsequent Uses**: Run `run.bat` or `python main.py`
3. **Configure**: Adjust settings in the GUI
4. **Record**: Click "Start Recording"
5. **Save**: Click "Stop & Save" when needed

This application provides a simple yet powerful solution for continuous screen monitoring with efficient memory management and user-friendly operation.
