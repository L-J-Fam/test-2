import tkinter as tk

class TimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("计时器")
        self.time = 0
        self.running = False
        
        self.label = tk.Label(root, text="00:00:00", font=("Helvetica", 48))
        self.label.pack(pady=20)
        
        button_frame = tk.Frame(root)
        button_frame.pack()
        
        self.start_button = tk.Button(button_frame, text="开始", command=self.start, width=10)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.pause_button = tk.Button(button_frame, text="暂停", command=self.pause, width=10)
        self.pause_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = tk.Button(button_frame, text="结束", command=self.stop, width=10)
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        self.update_clock()
    
    def update_clock(self):
        if self.running:
            self.time += 1
        mins, secs = divmod(self.time, 60)
        hours, mins = divmod(mins, 60)
        self.label.config(text=f"{hours:02d}:{mins:02d}:{secs:02d}")
        self.root.after(1000, self.update_clock)
    
    def start(self):
        self.running = True
    
    def pause(self):
        self.running = False
    
    def stop(self):
        self.running = False
        self.time = 0

if __name__ == "__main__":
    root = tk.Tk()
    app = TimerApp(root)
    root.mainloop()