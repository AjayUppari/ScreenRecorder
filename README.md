# Screen Recorder - Continuous Monitor

A Windows desktop application that acts like a CC camera, continuously monitoring and recording your screen while maintaining only the last configurable minutes of footage in memory.

## Features

- **Continuous Screen Recording**: Records your entire screen continuously in the background
- **Circular Buffer**: Maintains only the last N minutes of recording (configurable, default 10 minutes)
- **On-Demand Save**: Click "Stop & Save" to save the last N minutes of screen activity
- **Configurable Settings**: Adjust buffer duration and FPS through the GUI
- **Lightweight**: Efficient memory usage with automatic old frame cleanup
- **User-Friendly GUI**: Simple interface with real-time status updates

## Requirements

- Windows 10/11
- Python 3.7 or higher
- Required Python packages (see requirements.txt)

## Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd screen-recorder
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

## Usage

### Basic Operation

1. **Start Recording**: Click "Start Recording" to begin continuous screen monitoring
2. **Monitor Status**: Watch the buffer fill up with frames in real-time
3. **Save Recording**: Click "Stop & Save" to save the last N minutes of screen activity
4. **Choose Location**: Select where to save your MP4 video file

### Configuration

- **Buffer Duration**: Set how many minutes of screen activity to keep in memory (1-60 minutes)
- **FPS (Frames Per Second)**: Adjust recording quality vs. performance (1-30 FPS recommended)
- Settings are automatically saved to `config.json`

### Default Settings

- Buffer Duration: 10 minutes
- FPS: 10 frames per second
- Output Format: MP4
- Quality: Medium

## How It Works

The application uses a **circular buffer** approach:

1. Continuously captures screen screenshots at the specified FPS
2. Stores frames in a deque (double-ended queue) with timestamps
3. Automatically removes old frames when the buffer exceeds the configured duration
4. When "Stop & Save" is clicked, writes all buffered frames to an MP4 video file

## Memory Usage

Memory usage depends on your configuration:
- **Screen Resolution**: Higher resolution = more memory per frame
- **Buffer Duration**: Longer duration = more frames stored
- **FPS**: Higher FPS = more frames per minute

**Example**: For a 1920x1080 screen at 10 FPS for 10 minutes:
- Approximately 6,000 frames
- ~2-3 GB RAM usage (depending on compression)

## File Structure

```
screen-recorder/
├── main.py              # Main application file
├── config.json          # Configuration settings
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Configuration File (config.json)

```json
{
    "buffer_duration_minutes": 10,
    "fps": 10,
    "output_format": "mp4",
    "quality": "medium"
}
```

## Troubleshooting

### Common Issues

1. **High Memory Usage**
   - Reduce buffer duration or FPS
   - Close other memory-intensive applications

2. **Poor Performance**
   - Lower the FPS setting
   - Ensure sufficient RAM is available

3. **Large File Sizes**
   - Reduce FPS or buffer duration
   - Consider using lower screen resolution

4. **Permission Errors**
   - Run as administrator if needed
   - Ensure write permissions to save location

### Performance Tips

- **Optimal FPS**: 5-15 FPS for most use cases
- **Buffer Duration**: 5-15 minutes for balanced performance
- **Screen Resolution**: Lower resolution reduces memory usage
- **Background Apps**: Close unnecessary applications while recording

## Technical Details

- **GUI Framework**: Tkinter (built into Python)
- **Screen Capture**: PyAutoGUI
- **Video Processing**: OpenCV
- **Image Processing**: NumPy, Pillow
- **Threading**: Multi-threaded for smooth UI and recording

## License

This project is open source. Feel free to modify and distribute as needed.

## Support

For issues or questions, please check the troubleshooting section above or create an issue in the repository.
