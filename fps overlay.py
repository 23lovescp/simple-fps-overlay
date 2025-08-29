import tkinter as tk
import psutil
import time

root = tk.Tk()
root.title("stats overlay")
root.attributes("-topmost", True)
root.geometry("250x100")
root.configure(bg="black")

cpu = tk.Label(root, fg="lime", bg="black", font=("Consolas",12))
ram = tk.Label(root, fg="lime", bg="black", font=("Consolas",12))
net = tk.Label(root, fg="lime", bg="black", font=("Consolas",12))
fps = tk.Label(root, fg="lime", bg="black", font=("Consolas",12))

cpu.pack()
ram.pack()
net.pack()
fps.pack()

last_net = psutil.net_io_counters()
last_time = time.time()

def update():
    global last_net, last_time
    cpu_percent = psutil.cpu_percent()
    ram_percent = psutil.virtual_memory().percent

    now = time.time()
    net_io = psutil.net_io_counters()
    dt = now - last_time
    up_speed = (net_io.bytes_sent - last_net.bytes_sent)/dt
    down_speed = (net_io.bytes_recv - last_net.bytes_recv)/dt
    last_net = net_io
    last_time = now

    cpu.config(text=f"CPU: {cpu_percent}%")
    ram.config(text=f"RAM: {ram_percent}%")
    net.config(text=f"Net: ↑{up_speed/1024:.1f} KB/s ↓{down_speed/1024:.1f} KB/s")
    fps.config(text=f"Overlay FPS: {1/dt:.1f}")

    root.after(500, update)

update()
root.mainloop()
