import tkinter as tk
import random
import time

# --- SETUP GAME ---
class TangkapKucing:
    def __init__(self, root):
        self.root = root
        self.root.title("😺 Game Tangkap Kucing")
        self.root.geometry("400x400")

        self.canvas = tk.Canvas(root, width=400, height=400, bg="lightblue")
        self.canvas.pack()

        self.skor = 0
        self.timer = 30
        self.kucing = None

        self.label_skor = tk.Label(root, text=f"Skor: {self.skor}", font=("Arial", 14))
        self.label_skor.place(x=10, y=10)

        self.label_timer = tk.Label(root, text=f"Waktu: {self.timer}", font=("Arial", 14))
        self.label_timer.place(x=300, y=10)

        self.mulai_game()

    def mulai_game(self):
        self.update_timer()
        self.munculkan_kucing()

    def update_timer(self):
        if self.timer > 0:
            self.timer -= 1
            self.label_timer.config(text=f"Waktu: {self.timer}")
            self.root.after(1000, self.update_timer)
        else:
            self.canvas.delete("all")
            self.canvas.create_text(200, 200, text=f"Game Selesai!\nSkor akhir: {self.skor}", font=("Arial", 18), fill="black")

    def munculkan_kucing(self):
        if self.timer <= 0:
            return
        if self.kucing:
            self.canvas.delete(self.kucing)

        x = random.randint(50, 350)
        y = random.randint(50, 350)

        self.kucing = self.canvas.create_oval(x-25, y-25, x+25, y+25, fill="orange", outline="black", width=2)
        self.canvas.tag_bind(self.kucing, "<Button-1>", self.tangkap_kucing)

        # Kucing pindah tempat tiap 800ms
        self.root.after(800, self.munculkan_kucing)

    def tangkap_kucing(self, event):
        self.skor += 1
        self.label_skor.config(text=f"Skor: {self.skor}")
        self.canvas.delete(self.kucing)

# --- JALANKAN GAME ---
if __name__ == "__main__":
    root = tk.Tk()
    game = TangkapKucing(root)
    root.mainloop()
