import os
import matplotlib.animation as animation
import matplotlib.pyplot as plt
import pandas as pd
import time
# Lists to hold only the data we have actively "read" so far
times_history = []
depths_history = []
def animate(i):
        try:
            df = pd.read_csv("Depth Data.csv") # Reads the CSV file inside the loop to get updated data
            if i < len(df): # Reads values per-second
                current_row = df.iloc[i]
                times_history.append(current_row["Point"]) # Appends recent value to both arrays/lists
                depths_history.append(current_row["Depth (m)"])
            display_times = times_history[-30:] # Only keep the last 30 read elements to keep the canvas clean
            display_depths = pd.to_numeric(depths_history[-30:],errors="coerce") # Converts Strings to Numbers so as to not give error
            plt.cla() # Clears the previous frame to prevent overlapping
            plt.plot(display_times,display_depths,marker="o",color="blue")
            # Re-applies labels because plt.cla() removes them
            plt.legend(loc = 'upper left')
            plt.xlabel("Point")
            plt.ylabel("Depth (m)")
            plt.grid(True)
            # Rotates time labels so they don't overlap
            plt.tight_layout()
        except Exception as e: # There to show errors, if any
              print(f"Error in reading CSV : {e}")
ani = animation.FuncAnimation(plt.gcf(), animate, interval=1000,cache_frame_data=False) # Calls the animate function every second
plt.show() # Displays the interactive live plot