import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from home import HomePage
from algorithm_info import AlgorithmInfoPage
from simulation import SimulationPage

class DiskSchedulingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Disk Scheduling Simulator")
        self.root.geometry("1200x800")
        self.style = ttk.Style(theme="superhero")
        
        # Initialize variables
        self.algorithms = {}
        self.current_algorithm = ""
        self.animation_running = False
        self.simulation_speed = 500
        self.disk_size = 200
        self.current_frame = None
        
        # Create main container
        self.container = ttk.Frame(root)
        self.container.pack(fill=tk.BOTH, expand=True)
        
        # Initialize all frames
        self.frames = {}
        for F in (HomePage, AlgorithmInfoPage, SimulationPage):
            frame = F(self.container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        # Show home page initially
        self.show_frame(HomePage)
        
    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()
        self.current_frame = frame
        
        # Special setup for simulation page
        if cont == SimulationPage:
            frame.setup_visualization() 