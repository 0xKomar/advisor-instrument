"""Start the expert system's graphical interface."""
import tkinter as tk

from engine import Session
from gui import Application


def create_app():
    session = Session()
    root = tk.Tk()
    try:
        return Application(root, session)
    except Exception:
        root.destroy()
        raise


if __name__ == '__main__':
    create_app().root.mainloop()
