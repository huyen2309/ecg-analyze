import tkinter as tk
from tkinter import ttk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from processing.ecg_processor import ECGProcessor
from config import logger


class ECGGUI:
    def __init__(self, root, processor, db):
        self.root = root
        self.processor = processor
        self.db = db

        root.title("ECG Analysis System")
        root.geometry("900x600")

        self.fig = Figure(figsize=(7, 4))
        self.ax = self.fig.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.fig, root)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        btn = ttk.Button(root, text="Demo Plot", command=self.demo_plot)
        btn.pack(pady=10)

    def demo_plot(self):
        t = np.linspace(0, 5, 1000)
        ecg = np.sin(2 * np.pi * 1.2 * t)
        self.ax.clear()
        self.ax.plot(t, ecg)
        self.ax.set_title("ECG Signal")
        self.canvas.draw()
