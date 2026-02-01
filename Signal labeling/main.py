import tkinter as tk
from database.ecg_database import ECGDatabase
from processing.ecg_processor import ECGProcessor
from gui.ecg_gui import ECGGUI


def main():
    db = ECGDatabase()
    processor = ECGProcessor()

    root = tk.Tk()
    app = ECGGUI(root, processor, db)

    def on_close():
        db.close()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)
    root.mainloop()


if __name__ == "__main__":
    main()