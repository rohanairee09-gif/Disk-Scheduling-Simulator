import ttkbootstrap as ttk
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.animation import FuncAnimation
from tkinter import filedialog, messagebox
from graph_utils import save_graph

class AlgorithmInfoPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        # Header with back button
        header = ttk.Frame(self)
        header.pack(fill=tk.X, pady=10)
        
        back_btn = ttk.Button(header, text="\u2190 Back", 
                            command=lambda: controller.show_frame(controller.frames.keys().__iter__().__next__()),
                            bootstyle="light-outline")
        back_btn.pack(side=tk.LEFT, padx=10)
        
        self.title_label = ttk.Label(header, text="", font=('Helvetica', 18))
        self.title_label.pack(side=tk.LEFT, expand=True)
        
        # Content frame
        content_frame = ttk.Frame(self)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left side - Text info
        text_frame = ttk.Frame(content_frame)
        text_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
        
        self.desc_text = tk.Text(text_frame, wrap=tk.WORD, width=60, height=15,
                               font=('Helvetica', 11), padx=10, pady=10)
        self.desc_text.pack(fill=tk.BOTH, expand=True)
        
        # Right side - Visualization
        viz_frame = ttk.Frame(content_frame)
        viz_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10)
        
        self.figure = plt.Figure(figsize=(6, 5), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.figure, master=viz_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Data points label
        self.datapoints_label = ttk.Label(viz_frame, text="", font=('Helvetica', 10, 'italic'), foreground='green')
        self.datapoints_label.pack(pady=2)
        
        # Save Graph Button
        self.save_graph_button = ttk.Button(viz_frame, text="Save Graph", command=self.save_example_graph, bootstyle="primary-outline")
        self.save_graph_button.pack(pady=5)
        
        # Example animation button
        example_btn = ttk.Button(text_frame, text="Show Example Animation",
                               command=self.show_example_animation,
                               bootstyle="info-outline")
        example_btn.pack(pady=10)
        
        # Algorithm data
        self.algorithm_info = {
            "FCFS": {
                "title": "First-Come First-Served (FCFS)",
                "description": """FCFS is the simplest disk scheduling algorithm. It services requests in the order they arrive in the disk queue.\n\nCharacteristics:\n- No reordering of requests\n- Easy to implement\n- Fair to all requests\n- Can result in long seek times\n- Poor performance compared to other algorithms\n\nTime Complexity: O(n)\nSpace Complexity: O(1)""",
                "example": [50, 95, 180, 34, 119, 11, 123, 62, 64]
            },
            "SSTF": {
                "title": "Shortest Seek Time First (SSTF)",
                "description": """SSTF selects the request with the minimum seek time from the current head position.\n\nCharacteristics:\n- Selects closest request next\n- Better performance than FCFS\n- Can cause starvation of some requests\n- Not truly optimal (but often close)\n\nTime Complexity: O(n^2)\nSpace Complexity: O(n)""",
                "example": [50, 62, 64, 34, 11, 95, 119, 123, 180]
            },
            "SCAN": {
                "title": "SCAN (Elevator Algorithm)",
                "description": """The SCAN algorithm moves the disk arm back and forth across the disk, servicing requests as it reaches them.\n\nCharacteristics:\n- Services requests while moving in one direction\n- Reverses direction when reaching disk end\n- Good for heavy loads\n- More fair than SSTF\n- Longer wait times for some requests\n\nTime Complexity: O(n log n)\nSpace Complexity: O(n)""",
                "example": [50, 62, 64, 95, 119, 123, 180, 199, 34, 11]
            },
            "C-SCAN": {
                "title": "Circular SCAN (C-SCAN)",
                "description": """C-SCAN is a variant of SCAN that treats the disk as circular.\n\nCharacteristics:\n- Moves in one direction only\n- When reaching end, returns to start without servicing\n- More uniform wait times than SCAN\n- Better for systems with many requests\n\nTime Complexity: O(n log n)\nSpace Complexity: O(n)""",
                "example": [50, 62, 64, 95, 119, 123, 180, 199, 0, 11, 34]
            },
            "LOOK": {
                "title": "LOOK Algorithm",
                "description": """LOOK is an optimized version of SCAN that only goes as far as the last request in each direction.\n\nCharacteristics:\n- Doesn't go to disk ends unless needed\n- More efficient than SCAN\n- Similar fairness characteristics\n- Better average performance\n\nTime Complexity: O(n log n)\nSpace Complexity: O(n)""",
                "example": [50, 62, 64, 95, 119, 123, 180, 34, 11]
            },
            "C-LOOK": {
                "title": "Circular LOOK (C-LOOK)",
                "description": """C-LOOK is to LOOK what C-SCAN is to SCAN - it moves in one direction only.\n\nCharacteristics:\n- Only services requests in one direction\n- When no more requests ahead, jumps to lowest request\n- More uniform service than LOOK\n- Better for systems with many requests\n\nTime Complexity: O(n log n)\nSpace Complexity: O(n)""",
                "example": [50, 62, 64, 95, 119, 123, 180, 11, 34]
            }
        }
        
        self.current_sequence = []
        self.current_algorithm = None
    
    def set_algorithm(self, algorithm):
        info = self.algorithm_info[algorithm]
        self.title_label.config(text=info["title"])
        
        self.desc_text.config(state=tk.NORMAL)
        self.desc_text.delete(1.0, tk.END)
        self.desc_text.insert(tk.END, info["description"])
        self.desc_text.config(state=tk.DISABLED)
        
        self.current_algorithm = algorithm
        self.plot_example_sequence(info["example"])
    
    def plot_example_sequence(self, sequence):
        self.figure.clf()
        ax = self.figure.add_subplot(111)
        ax.plot(sequence, 'o-', markersize=8)
        ax.set_title(f"Example {self.current_algorithm} Sequence")
        ax.set_xlabel("Step")
        ax.set_ylabel("Track Position")
        ax.grid(True)
        # Annotate each data point
        for i, y in enumerate(sequence):
            ax.annotate(f'{y}', (i, y), textcoords="offset points", xytext=(0,8), ha='center', fontsize=9, color='red')
        self.canvas.draw()
        # Update label and store sequence
        self.current_sequence = sequence
        self.datapoints_label.config(text=f"Data points: {sequence}")
    
    def show_example_animation(self):
        sequence = self.algorithm_info[self.current_algorithm]["example"]
        self.figure.clf()
        ax = self.figure.add_subplot(111)
        line, = ax.plot([], [], 'ro-', markersize=8)
        ax.set_xlim(0, len(sequence)-1)
        ax.set_ylim(0, max(sequence)+20)
        ax.set_title(f"{self.current_algorithm} Head Movement")
        ax.set_xlabel("Step")
        ax.set_ylabel("Track Position")
        ax.grid(True)
        # Annotate all points after animation is done
        def animate(i):
            line.set_data(range(i+1), sequence[:i+1])
            if i == len(sequence)-1:
                for j, y in enumerate(sequence):
                    ax.annotate(f'{y}', (j, y), textcoords="offset points", xytext=(0,8), ha='center', fontsize=9, color='red')
            return line,
        ani = FuncAnimation(self.figure, animate, frames=len(sequence), interval=500, blit=True)
        self.canvas.draw()
        self.current_sequence = sequence
        self.datapoints_label.config(text=f"Data points: {sequence}")
    
    def save_example_graph(self):
        if not self.current_sequence:
            messagebox.showerror("Error", "No graph to save.")
            return
        file_path = filedialog.asksaveasfilename(
            defaultextension='.png',
            filetypes=[('PNG Image', '*.png')],
            title='Save Example Graph'
        )
        if file_path:
            label = f"Data points: {self.current_sequence}"
            save_graph(list(range(len(self.current_sequence))), self.current_sequence, file_path, label=label)
            messagebox.showinfo("Success", f"Graph saved as: {file_path}") 