import tkinter as tk
from tkinter import messagebox
import csv
import os
import random
from datetime import datetime
from core import Sensor, Actuator

# System Initialization
system_active = True

boiler_temp = Sensor("Boiler", "°C")
cooling_pump = Actuator("Cooling Pump")
alarm_siren = Actuator("Alarm Siren")
water_level = Sensor("Water Level", "%")
fill_pump = Actuator("Fill Pump")

# Failure Scenario Data
temp_causes = [
    "Cooling Pump Motor Burnout",
    "Sensor Short Circuit",
    "Pipe Clogging (Sediment buildup)",
    "Lack of Lubrication in Main Bearings"
]

water_causes = [
    "Inlet Valve Stuck Open (Mechanical Failure)",
    "High-Level Sensor Fouling (Debris interference)",
    "Drainage Filter Clogged",
    "Ultrasonic Sensor Error (Foam on surface)"
]

# Data Logging Logic
def log_data():
    file_path = "factory_log.csv"
    file_exists = os.path.isfile(file_path)
    
    with open(file_path, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Timestamp", "Temp", "Pump", "Alarm", "Water_Lvl", "Fill_Pump"])
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        writer.writerow([
            timestamp, f"{boiler_temp.value}°C", cooling_pump.active, 
            alarm_siren.active, f"{water_level.value}%", fill_pump.active
        ])

# Safety Shutdown Logic
def emergency_stop():
    global system_active
    system_active = False
    
    temp_slider.set(0)
    level_slider.set(0)
    boiler_temp.value = 0
    water_level.value = 0
    
    cooling_pump.set_state(False)
    alarm_siren.set_state(False)
    fill_pump.set_state(False)
    
    status_label.config(text="SYSTEM HALTED", bg="red", fg="white")
    level_status.config(text="STOPPED", fg="red")
    led_canvas.itemconfig(led_circle, fill="black")
    
    print("🚨 [CRITICAL] EMERGENCY STOP ACTIVATED!")

# Temperature Hysteresis Control
def update_system(val):
    if not system_active: return
    
    temp = int(val)
    boiler_temp.value = temp
    temp_label.config(text=f"{temp} °C")
    
    if temp >= 110:
        emergency_stop()
        messagebox.showerror("CRITICAL ERROR", "System Overheat! Emergency Shutdown Initiated.")
        return

    if temp >= 95:
        cooling_pump.set_state(True)
        alarm_siren.set_state(True)
        status_label.config(text="DANGER: COOLING ON", fg="red", bg="white")
        led_canvas.itemconfig(led_circle, fill="red")
    elif temp <= 80:
        cooling_pump.set_state(False)
        alarm_siren.set_state(False)
        status_label.config(text="NORMAL OPERATION", fg="green", bg="white")
        led_canvas.itemconfig(led_circle, fill="green")
    
    log_data()

# Water Level Hysteresis Control
def update_level(val):
    if not system_active: return
    
    level = int(val)
    water_level.value = level
    level_display.config(text=f"Level: {level}%")
    
    if level <= 20:
        fill_pump.set_state(True)
        level_status.config(text="LOW LEVEL - FILLING", fg="red")
    elif level >= 90:
        fill_pump.set_state(False)
        level_status.config(text="TANK FULL", fg="blue")
    
    log_data()

# Process Simulation Loop
def auto_simulate():
    if not system_active: return
    
    curr_temp = boiler_temp.value
    new_temp = curr_temp - 2 if cooling_pump.active else curr_temp + 1
    new_temp = max(60, min(120, new_temp))
    temp_slider.set(new_temp)
    update_system(new_temp)

    curr_lvl = water_level.value
    new_lvl = curr_lvl + 4 if fill_pump.active else curr_lvl - 1
    new_lvl = max(0, min(100, new_lvl))
    level_slider.set(new_lvl)
    update_level(new_lvl)

    root.after(1000, auto_simulate)

def reset_system():
    global system_active
    if not system_active:
        system_active = True
        status_label.config(text="RESTARTING...", bg="white", fg="blue")
        auto_simulate()

# Fault Injection Triggers
def trigger_overheat():
    if not system_active: return
    cause = random.choice(temp_causes)
    temp_slider.set(115) 
    update_system(115)
    messagebox.showwarning("⚠️ CRITICAL OVERHEAT", f"CAUSE: {cause}\n\nAutomated Shutdown Triggered.")

def trigger_overflow():
    if not system_active: return
    cause = random.choice(water_causes)
    level_slider.set(100) 
    update_level(100)
    emergency_stop() 
    messagebox.showwarning("⚠️ TANK OVERFLOW", f"CAUSE: {cause}\n\nInlet Valves Locked Manually.")

# HMI Layout Configuration
root = tk.Tk()
root.title("InduSense Predict - Industrial HMI v3.5")
root.geometry("480x920") 

tk.Label(root, text="BOILER TEMPERATURE", font=("Arial", 12, "bold")).pack(pady=10)
temp_label = tk.Label(root, text="0 °C", font=("Arial", 35, "bold"), fg="blue")
temp_label.pack()

led_canvas = tk.Canvas(root, width=40, height=40)
led_circle = led_canvas.create_oval(5, 5, 35, 35, fill="green")
led_canvas.pack()

status_label = tk.Label(root, text="INITIALIZING", font=("Arial", 10, "bold"))
status_label.pack()

temp_slider = tk.Scale(root, from_=0, to_=120, orient="horizontal", length=350, command=update_system)
temp_slider.pack(pady=10)

tk.Frame(root, height=2, bd=1, relief="sunken").pack(fill="x", pady=20)

tk.Label(root, text="WATER STORAGE LEVEL", font=("Arial", 12, "bold")).pack()
level_display = tk.Label(root, text="Level: 0%", font=("Arial", 35, "bold"), fg="darkblue")
level_display.pack()

level_status = tk.Label(root, text="IDLE", font=("Arial", 10, "bold"))
level_status.pack()

level_slider = tk.Scale(root, from_=0, to_=100, orient="horizontal", length=350, command=update_level)
level_slider.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="EMERGENCY STOP", bg="red", fg="white", font=("Arial", 11, "bold"), 
          width=18, height=2, command=emergency_stop).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="RESET SYSTEM", bg="green", fg="white", font=("Arial", 11, "bold"), 
          width=18, height=2, command=reset_system).grid(row=0, column=1, padx=5)

fault_panel = tk.LabelFrame(root, text=" 🛠️ Simulation Scenarios (Fault Injection) ", padx=10, pady=10)
fault_panel.pack(pady=20)

tk.Button(fault_panel, text="🔥 Force Overheat", bg="#b35900", fg="white", 
          font=("Arial", 10, "bold"), width=18, command=trigger_overheat).grid(row=0, column=0, padx=5)

tk.Button(fault_panel, text="🌊 Force Overflow", bg="#005c99", fg="white", 
          font=("Arial", 10, "bold"), width=18, command=trigger_overflow).grid(row=0, column=1, padx=5)

auto_simulate()
root.mainloop()