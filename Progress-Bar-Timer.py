import time
import sys

def countdown_timer(total_seconds):
    print("\n" + "="*40)
    print("      FOCUS TIMER RUNNING...      ")
    print("="*40 + "\n")
    
    for remaining in range(total_seconds, -1, -1):
        # Calculate percentage completed
        percentage = ((total_seconds - remaining) / total_seconds) * 100
        
        # Create visual progress bar (20 blocks wide)
        bar_length = 20
        filled_length = int(bar_length * (total_seconds - remaining) // total_seconds)
        bar = '█' * filled_length + '░' * (bar_length - filled_length)
        
        # Calculate minutes and seconds
        mins, secs = divmod(remaining, 60)
        time_format = f"{mins:02d}:{secs:02d}"
        
        # \r pushes the cursor to the start of the line to refresh seamlessly
        sys.stdout.write(f"\rTime Left: {time_format} | Progress: [{bar}] {percentage:.0f}%")
        sys.stdout.flush()
        time.sleep(1)
        
    print("\n\n[!] TIME IS UP! Take a break.")

# Test it for 30 seconds (You can change it to any seconds)
countdown_timer(30)
