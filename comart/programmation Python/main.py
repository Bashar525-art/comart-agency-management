import tkinter as tk
from app.controllers.app_controller import AppController


def run():
    root = tk.Tk()
    app = AppController(root)
    app.start()
    root.mainloop()


if __name__ == "__main__":
    run()
