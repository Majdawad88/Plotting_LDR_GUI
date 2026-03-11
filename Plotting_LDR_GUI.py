#git clone

import tkinter as tk
import csv
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# 1. Function to read data from your CSV
def read_data(filename):
    times = []
    light_levels = []
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip the header row ("Time", "LightLevel")
        for row in reader:
            if row:  # Ensure the row isn't empty
                times.append(int(row[0]))
                light_levels.append(int(row[1]))
    return times, light_levels

# 2. Set up the main Tkinter window
root = tk.Tk()
root.title("Arduino Light Sensor Data Viewer")
root.geometry("600x450")

try:
    # 3. Get the data
    x_data, y_data = read_data('light_data.csv')
    
    # 4. Create a Matplotlib Figure and Axis
    fig = Figure(figsize=(6, 4), dpi=100)
    ax = fig.add_subplot(111)
    
    # Plot the data
    ax.plot(x_data, y_data, marker='.', color='blue', linestyle='-')
    ax.set_title("Light Level over Time")
    ax.set_xlabel("Time (Data Points)")
    ax.set_ylabel("Light Level")
    ax.grid(True)

    # 5. Embed the plot into the Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

except FileNotFoundError:
    # If the script is run before the CSV is created
    error_label = tk.Label(root, text="Error: 'light_data.csv' not found.\nRun your serial script first!", fg="red")
    error_label.pack(pady=50)

# 6. Start the GUI
root.mainloop()
