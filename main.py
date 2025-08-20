import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import time
import cv2
import numpy as np
import pyautogui
from collections import deque
import json
import os
from datetime import datetime, timedelta
import queue
import gc
import psutil
import ctypes
from ctypes import wintypes
import win32gui
import win32con
import win32api

class ScreenRecorderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Screen Recorder - Continuous Monitor")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        
        # Load configuration
        self.config = self.load_config()
        
        # Recording state
        self.is_recording = False
        self.recording_thread = None
        self.frame_buffer = deque()
        self.frame_queue = queue.Queue()
        
        # Recording duration tracking
        self.recording_start_time = None
        self.target_recording_duration = None  # In seconds
        
        # Performance optimization variables
        self.gc_counter = 0
        self.memory_check_counter = 0
        self.last_memory_usage = 0
        
        # Video settings - allow user-defined values
        self.fps = self.config.get('fps', 5)
        self.buffer_duration = self.config.get('buffer_duration_minutes', 5)
        self.max_frames = self.fps * 60 * self.buffer_duration
        
        # Get screen dimensions and optimize for performance
        self.screen_width, self.screen_height = pyautogui.size()
        # Reduce resolution for better performance
        self.capture_scale = 0.75  # Capture at 75% resolution
        self.scaled_width = int(self.screen_width * self.capture_scale)
        self.scaled_height = int(self.screen_height * self.capture_scale)
        
        # Cursor capture settings
        self.show_cursor = self.config.get('show_cursor', True)
        self.cursor_size = 16  # Default cursor size
        
        self.setup_ui()
        
    def load_config(self):
        """Load configuration from config.json"""
        config_file = 'config.json'
        default_config = {
            'buffer_duration_minutes': 10,
            'fps': 10,
            'output_format': 'mp4',
            'quality': 'medium'
        }
        
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r') as f:
                    config = json.load(f)
                    # Merge with defaults for missing keys
                    for key, value in default_config.items():
                        if key not in config:
                            config[key] = value
                    return config
            except:
                return default_config
        else:
            # Create default config file
            with open(config_file, 'w') as f:
                json.dump(default_config, f, indent=4)
            return default_config
    
    def save_config(self):
        """Save current configuration"""
        with open('config.json', 'w') as f:
            json.dump(self.config, f, indent=4)
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Screen Recorder", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Status
        self.status_label = ttk.Label(main_frame, text="Status: Stopped", font=("Arial", 10))
        self.status_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))
        
        # Buffer info
        self.buffer_label = ttk.Label(main_frame, text=f"Buffer: 0/{self.max_frames} frames", font=("Arial", 9))
        self.buffer_label.grid(row=2, column=0, columnspan=2, pady=(0, 5))
        
        # Memory usage info
        self.memory_label = ttk.Label(main_frame, text="Memory: 0 MB", font=("Arial", 9))
        self.memory_label.grid(row=3, column=0, columnspan=2, pady=(0, 15))
        
        # Control buttons
        self.start_button = ttk.Button(main_frame, text="Start Recording", command=self.start_recording)
        self.start_button.grid(row=4, column=0, padx=(0, 5), pady=5, sticky=tk.W+tk.E)
        
        self.stop_button = ttk.Button(main_frame, text="Stop & Save", command=self.stop_recording, state=tk.DISABLED)
        self.stop_button.grid(row=4, column=1, padx=(5, 0), pady=5, sticky=tk.W+tk.E)
        
        # Configuration frame
        config_frame = ttk.LabelFrame(main_frame, text="Configuration", padding="10")
        config_frame.grid(row=5, column=0, columnspan=2, pady=(20, 0), sticky=(tk.W, tk.E))
        
        # Buffer duration
        ttk.Label(config_frame, text="Buffer Duration (minutes):").grid(row=0, column=0, sticky=tk.W)
        self.duration_var = tk.StringVar(value=str(self.config['buffer_duration_minutes']))
        duration_entry = ttk.Entry(config_frame, textvariable=self.duration_var, width=10)
        duration_entry.grid(row=0, column=1, padx=(10, 0))
        
        # FPS
        ttk.Label(config_frame, text="FPS:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.fps_var = tk.StringVar(value=str(self.config['fps']))
        fps_entry = ttk.Entry(config_frame, textvariable=self.fps_var, width=10)
        fps_entry.grid(row=1, column=1, padx=(10, 0), pady=(5, 0))
        
        # Recording Duration
        ttk.Label(config_frame, text="Recording Duration (minutes):").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        self.recording_duration_var = tk.StringVar(value="5")
        recording_duration_entry = ttk.Entry(config_frame, textvariable=self.recording_duration_var, width=10)
        recording_duration_entry.grid(row=2, column=1, padx=(10, 0), pady=(5, 0))
        
        # Cursor visibility checkbox
        self.cursor_var = tk.BooleanVar(value=self.show_cursor)
        cursor_checkbox = ttk.Checkbutton(config_frame, text="Show Cursor", variable=self.cursor_var)
        cursor_checkbox.grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(5, 0))
        
        # Apply config button
        apply_button = ttk.Button(config_frame, text="Apply Settings", command=self.apply_settings)
        apply_button.grid(row=4, column=0, columnspan=2, pady=(10, 0))
        
        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        config_frame.columnconfigure(0, weight=1)
        config_frame.columnconfigure(1, weight=1)
        
        # Start UI update thread
        self.update_ui()
    
    def apply_settings(self):
        """Apply configuration changes"""
        try:
            new_duration = int(self.duration_var.get())
            new_fps = int(self.fps_var.get())
            new_show_cursor = self.cursor_var.get()
            
            if new_duration <= 0 or new_fps <= 0:
                raise ValueError("Values must be positive")
            
            if self.is_recording:
                messagebox.showwarning("Warning", "Cannot change settings while recording. Stop recording first.")
                return
            
            self.config['buffer_duration_minutes'] = new_duration
            self.config['fps'] = new_fps
            self.config['show_cursor'] = new_show_cursor
            self.fps = new_fps
            self.buffer_duration = new_duration
            self.max_frames = self.fps * 60 * self.buffer_duration
            self.show_cursor = new_show_cursor
            
            self.save_config()
            messagebox.showinfo("Success", "Settings applied successfully!")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid positive integers for duration and FPS.")
    
    def start_recording(self):
        """Start the screen recording"""
        if not self.is_recording:
            try:
                # Get and validate recording duration for buffer size
                recording_duration_minutes = float(self.recording_duration_var.get())
                if recording_duration_minutes <= 0:
                    raise ValueError("Recording duration must be positive")
                
                # Set the circular buffer size based on recording duration
                self.target_recording_duration = recording_duration_minutes * 60  # Convert to seconds
                self.max_recording_frames = int(self.fps * self.target_recording_duration)
                self.recording_start_time = time.time()
                
                self.is_recording = True
                self.frame_buffer.clear()
                
                # Update UI
                self.start_button.config(state=tk.DISABLED)
                self.stop_button.config(state=tk.NORMAL)
                self.status_label.config(text=f"Status: Recording continuously... (Buffer: {recording_duration_minutes:.1f} min)")
                
                # Start recording thread
                self.recording_thread = threading.Thread(target=self.record_screen, daemon=True)
                self.recording_thread.start()
                
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid positive number for recording duration.")
    
    def stop_recording(self):
        """Stop recording and save the buffer"""
        if self.is_recording:
            self.is_recording = False
            
            # Update UI
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.status_label.config(text="Status: Saving...")
            
            # Save the recording
            threading.Thread(target=self.save_recording, daemon=True).start()
    
    def auto_stop_recording(self):
        """Auto-stop recording when duration is reached"""
        if not self.is_recording:  # Already stopped by duration check
            # Update UI
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.status_label.config(text="Status: Recording completed! Saving...")
            
            # Show notification that recording completed automatically
            messagebox.showinfo("Recording Complete", 
                f"Recording duration of {self.target_recording_duration/60:.1f} minutes reached.\n"
                "Automatically saving the recording...")
            
            # Save the recording
            threading.Thread(target=self.save_recording, daemon=True).start()
    
    def get_cursor_position(self):
        """Get current cursor position using Windows API"""
        try:
            cursor_pos = win32gui.GetCursorPos()
            return cursor_pos
        except Exception as e:
            print(f"Error getting cursor position: {e}")
            return None
    
    def draw_cursor_on_frame(self, frame, cursor_pos, scale_factor=1.0):
        """Draw cursor on the frame at the given position"""
        if not cursor_pos or not self.show_cursor:
            return frame
        
        try:
            # Scale cursor position according to frame scaling
            scaled_x = int(cursor_pos[0] * scale_factor)
            scaled_y = int(cursor_pos[1] * scale_factor)
            
            # Ensure cursor position is within frame bounds
            frame_height, frame_width = frame.shape[:2]
            if 0 <= scaled_x < frame_width and 0 <= scaled_y < frame_height:
                # Draw cursor as a circle (simple representation)
                cursor_radius = max(3, int(self.cursor_size * scale_factor / 4))
                
                # Draw outer circle (black border)
                cv2.circle(frame, (scaled_x, scaled_y), cursor_radius + 1, (0, 0, 0), -1)
                # Draw inner circle (white fill)
                cv2.circle(frame, (scaled_x, scaled_y), cursor_radius, (255, 255, 255), -1)
                # Draw center dot (black)
                cv2.circle(frame, (scaled_x, scaled_y), 1, (0, 0, 0), -1)
                
        except Exception as e:
            print(f"Error drawing cursor: {e}")
        
        return frame
    
    def record_screen(self):
        """Main recording loop with performance optimizations and cursor capture - continuous recording with circular buffer"""
        frame_interval = 1.0 / self.fps
        last_capture_time = time.time()
        
        while self.is_recording:
            current_time = time.time()
            
            if current_time - last_capture_time >= frame_interval:
                try:
                    # Get cursor position before capturing screen
                    cursor_pos = self.get_cursor_position()
                    
                    # Capture screen at reduced resolution
                    screenshot = pyautogui.screenshot()
                    
                    # Resize for performance
                    screenshot = screenshot.resize((self.scaled_width, self.scaled_height))
                    frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
                    
                    # Add cursor overlay to the scaled frame
                    if cursor_pos:
                        frame = self.draw_cursor_on_frame(frame, cursor_pos, self.capture_scale)
                    
                    # Compress frame to reduce memory usage
                    encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), 70]
                    _, compressed_frame = cv2.imencode('.jpg', frame, encode_param)
                    
                    # Add compressed frame to buffer with cursor info
                    frame_data = {
                        'frame': compressed_frame,
                        'timestamp': current_time,
                        'cursor_pos': cursor_pos,
                        'original_size': (self.screen_width, self.screen_height)
                    }
                    
                    self.frame_buffer.append(frame_data)
                    
                    # Maintain circular buffer based on user-specified recording duration
                    # Keep only the last X minutes of frames (where X is the recording duration)
                    if hasattr(self, 'max_recording_frames') and len(self.frame_buffer) > self.max_recording_frames:
                        old_frame = self.frame_buffer.popleft()
                        del old_frame  # Explicit cleanup
                    
                    last_capture_time = current_time
                    
                    # Periodic garbage collection and memory monitoring
                    self.gc_counter += 1
                    if self.gc_counter >= 50:  # Every 50 frames
                        gc.collect()
                        self.gc_counter = 0
                        
                    # Memory usage check every 100 frames
                    self.memory_check_counter += 1
                    if self.memory_check_counter >= 100:
                        self.check_memory_usage()
                        self.memory_check_counter = 0
                    
                except Exception as e:
                    print(f"Error capturing frame: {e}")
            
            time.sleep(0.05)  # Increased sleep for better performance
    
    def check_memory_usage(self):
        """Monitor memory usage and take action if needed"""
        try:
            process = psutil.Process()
            memory_mb = process.memory_info().rss / 1024 / 1024
            
            # Only remove frames if memory usage is critically high AND buffer is over the target size
            if memory_mb > 2000:  # Increased threshold to 2GB
                if len(self.frame_buffer) > self.max_frames:
                    # Only remove excess frames beyond the target buffer size
                    excess_frames = len(self.frame_buffer) - self.max_frames
                    frames_to_remove = min(excess_frames, len(self.frame_buffer) // 10)  # Remove max 10% at a time
                    for _ in range(frames_to_remove):
                        if self.frame_buffer and len(self.frame_buffer) > self.max_frames:
                            old_frame = self.frame_buffer.popleft()
                            del old_frame
                    gc.collect()
                    print(f"Memory cleanup: Removed {frames_to_remove} excess frames. Current memory: {memory_mb:.1f}MB")
            
            self.last_memory_usage = memory_mb
            
        except Exception as e:
            print(f"Memory check error: {e}")
    
    def save_recording(self):
        """Save the current buffer to a video file with optimized decompression"""
        if not self.frame_buffer:
            messagebox.showwarning("Warning", "No frames to save!")
            self.status_label.config(text="Status: Stopped")
            return
        
        try:
            # Ask user for save location
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            default_filename = f"screen_recording_{timestamp}.mp4"
            
            file_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")],
                initialfile=default_filename
            )
            
            if not file_path:
                self.status_label.config(text="Status: Stopped")
                return
            
            # Setup video writer with original screen dimensions
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(file_path, fourcc, self.fps, (self.screen_width, self.screen_height))
            
            if not out.isOpened():
                raise Exception("Could not open video writer")
            
            # Write frames with decompression and scaling
            frames_written = 0
            total_frames = len(self.frame_buffer)
            
            for i, frame_data in enumerate(self.frame_buffer):
                try:
                    # Update status periodically
                    if i % 10 == 0:
                        progress = (i / total_frames) * 100
                        self.status_label.config(text=f"Status: Saving... {progress:.0f}%")
                        self.root.update_idletasks()
                    
                    # Decompress frame
                    compressed_frame = frame_data['frame']
                    decompressed_frame = cv2.imdecode(compressed_frame, cv2.IMREAD_COLOR)
                    
                    # Scale back to original resolution
                    if decompressed_frame is not None:
                        scaled_frame = cv2.resize(decompressed_frame, (self.screen_width, self.screen_height))
                        out.write(scaled_frame)
                        frames_written += 1
                    
                except Exception as frame_error:
                    print(f"Error processing frame {i}: {frame_error}")
                    continue
            
            out.release()
            
            if frames_written == 0:
                raise Exception("No frames were successfully written to the video file")
            
            duration_seconds = frames_written / self.fps
            duration_minutes = duration_seconds / 60
            
            # Get file size
            file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
            
            messagebox.showinfo("Success", 
                f"Recording saved successfully!\n"
                f"File: {os.path.basename(file_path)}\n"
                f"Duration: {duration_minutes:.1f} minutes\n"
                f"Frames: {frames_written}\n"
                f"File Size: {file_size_mb:.1f} MB")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save recording: {str(e)}")
        
        finally:
            self.status_label.config(text="Status: Stopped")
            # Force garbage collection after saving
            gc.collect()
    
    def update_ui(self):
        """Update UI elements periodically"""
        if self.is_recording:
            buffer_size = len(self.frame_buffer)
            
            # Show continuous recording status with circular buffer info
            if hasattr(self, 'max_recording_frames') and self.target_recording_duration:
                elapsed_time = time.time() - self.recording_start_time
                
                # Format elapsed time
                elapsed_minutes = int(elapsed_time // 60)
                elapsed_seconds = int(elapsed_time % 60)
                
                # Calculate buffer duration (how much video is currently stored)
                buffer_duration_seconds = buffer_size / self.fps if self.fps > 0 else 0
                buffer_duration_minutes = buffer_duration_seconds / 60
                target_duration_minutes = self.target_recording_duration / 60
                
                # Update status to show continuous recording
                self.status_label.config(text=f"Status: Recording continuously... (Running: {elapsed_minutes}:{elapsed_seconds:02d})")
                
                # Update buffer info to show circular buffer status
                if buffer_size >= self.max_recording_frames:
                    # Buffer is full - showing last X minutes
                    self.buffer_label.config(text=f"Buffer: {buffer_size} frames (Last {target_duration_minutes:.1f} min stored)")
                else:
                    # Buffer is still filling up
                    self.buffer_label.config(text=f"Buffer: {buffer_size}/{self.max_recording_frames} frames ({buffer_duration_minutes:.1f}/{target_duration_minutes:.1f} min)")
            else:
                # Fallback display
                self.buffer_label.config(text=f"Buffer: {buffer_size} frames")
        
        # Update memory usage display
        try:
            process = psutil.Process()
            memory_mb = process.memory_info().rss / 1024 / 1024
            self.memory_label.config(text=f"Memory: {memory_mb:.1f} MB")
        except:
            self.memory_label.config(text="Memory: N/A")
        
        # Schedule next update
        self.root.after(1000, self.update_ui)
    
    def on_closing(self):
        """Handle application closing"""
        if self.is_recording:
            if messagebox.askokcancel("Quit", "Recording is in progress. Do you want to stop and quit?"):
                self.is_recording = False
                time.sleep(0.5)  # Give time for recording thread to stop
                self.root.destroy()
        else:
            self.root.destroy()

def main():
    root = tk.Tk()
    app = ScreenRecorderApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
