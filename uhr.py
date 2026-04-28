import tkinter as tk
import time

class LinuxUhr:
    def __init__(self, root):
        self.root = root
        self.root.title("Linux Fullscreen Timer")
        
        # Hintergrund schwarz, Schrift grün (Retro-Look)
        self.root.configure(bg='#c5c5c5')
        
        # Fullscreen-Modus aktivieren
        self.root.attributes("-fullscreen", True)
        
        # Beenden mit der ESC-Taste
        self.root.bind("<Escape>", lambda e: self.root.destroy())

        # Das Label für die Anzeige
        self.label = tk.Label(root, text="", font=("Ubuntu Sans Mono", 150), fg="#4a4a4a", bg="#c5c5c5")
        self.label.pack(expand=True)

        self.update_zeit()

    def update_zeit(self):
        # Aktuelle Uhrzeit holen
        jetzt = time.strftime("%H:%M:%S")
        self.label.config(text=jetzt)
        # Die Funktion alle 1000ms (1 Sekunde) neu aufrufen
        self.root.after(1000, self.update_zeit)

if __name__ == "__main__":
    root = tk.Tk()
    app = LinuxUhr(root)
    root.mainloop()
