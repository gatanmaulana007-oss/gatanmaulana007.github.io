import tkinter as tk
from tkinter import ttk
import random
import math
import time
from threading import Thread

class MaafRomantis:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("💖 Maaf Sayangku! 💖")
        self.root.geometry("600x500")
        self.root.configure(bg='#2c1810')
        self.root.resizable(False, False)
        
        # Pesan romantis
        self.messages = [
            "Maafkan aku sayangku yang tercinta 😭💕",
            "Tanpamu dunia ini jadi kelabu 🖤",
            "Kamu adalah segala-galanya ❤️",
            "Aku janji jadi lebih baik lagi 🙏✨",
            "Hatiku hancur tanpa senyummu 😢",
            "Kamu ratuku yang paling manis 👑😍"
        ]
        
        self.current_msg = 0
        self.char_index = 0
        self.typing = True
        
        self.setup_ui()
        self.start_animations()
    
    def setup_ui(self):
        # Frame utama
        frame = tk.Frame(self.root, bg='#3d1b13', relief='raised', bd=3)
        frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Judul berdenyut
        self.title = tk.Label(frame, text="🐻 MAF SAYANG! 🐻", 
                             font=('Arial', 24, 'bold'), 
                             bg='#8b4513', fg='#ff69b4')
        self.title.pack(pady=20)
        
        # Text area dengan bubble
        self.text_frame = tk.Frame(frame, bg='#ffe4e1', relief='solid', bd=3)
        self.text_frame.pack(pady=20, padx=30, fill='both', expand=True)
        
        self.message_label = tk.Label(self.text_frame, text="", 
                                     font=('Arial', 16), 
                                     bg='#ffe4e1', fg='#8b0000',
                                     wraplength=500, justify='center')
        self.message_label.pack(expand=True, pady=30)
        
        # Tombol lucu
        btn_frame = tk.Frame(frame, bg='#3d1b13')
        btn_frame.pack(pady=20)
        
        self.btn_maaf = tk.Button(btn_frame, text="💕 MAFIN AKU YA? 💕", 
                                 font=('Arial', 14, 'bold'),
                                 bg='#ff1493', fg='white', 
                                 relief='flat', padx=30, pady=10,
                                 command=self.happy_animation)
        self.btn_maaf.pack()
        
        # Canvas untuk partikel hati
        self.canvas = tk.Canvas(frame, width=600, height=100, bg='#2c1810', highlightthickness=0)
        self.canvas.pack(pady=10)
        self.hearts = []
    
    def type_message(self):
        """Efek ketik pesan"""
        def typing():
            while self.typing:
                msg = self.messages[self.current_msg]
                if self.char_index < len(msg):
                    self.message_label.config(text=msg[:self.char_index+1])
                    self.char_index += 1
                    time.sleep(0.08)
                else:
                    time.sleep(2)
                    self.current_msg = (self.current_msg + 1) % len(self.messages)
                    self.char_index = 0
        
        Thread(target=typing, daemon=True).start()
    
    def heartbeat_title(self):
        """Animasi denyut judul"""
        def pulse():
            while True:
                self.title.config(font=('Arial', 24, 'bold'))
                time.sleep(0.5)
                self.title.config(font=('Arial', 28, 'bold'))
                time.sleep(0.3)
        
        Thread(target=pulse, daemon=True).start()
    
    def floating_hearts(self):
        """Hati melayang"""
        def animate_hearts():
            hearts_emojis = ['💖', '💕', '💗', '💝']
            while True:
                if len(self.hearts) < 8:
                    heart = {
                        'emoji': random.choice(hearts_emojis),
                        'x': random.randint(0, 580),
                        'y': 90,
                        'speed': random.uniform(0.5, 1.5)
                    }
                    self.hearts.append(heart)
                
                # Update posisi
                for heart in self.hearts[:]:
                    heart['y'] -= heart['speed']
                    if heart['y'] < -20:
                        self.hearts.remove(heart)
                
                # Clear & redraw
                self.canvas.delete('all')
                for heart in self.hearts:
                    self.canvas.create_text(heart['x'], heart['y'], 
                                          text=heart['emoji'], font=('Arial', 20), 
                                          tags='heart')
                
                time.sleep(0.05)
        
        Thread(target=animate_hearts, daemon=True).start()
    
    def happy_animation(self):
        """Animasi senang saat dipaafkan"""
        self.btn_maaf.config(state='disabled', text="😍 DIMAFAKKAN! YAY! 😍")
        self.message_label.config(text="💖 TERIMA KASIH SAYANGKU! 💖\nKITA SELAMANYA BERKAT KEMBALI! 💕")
        
        # Hati besar meledak
        for i in range(20):
            heart = {
                'emoji': '💖',
                'x': 300,
                'y': 250,
                'vx': random.uniform(-3, 3),
                'vy': random.uniform(-4, -1)
            }
            self.hearts.append(heart)
    
    def start_animations(self):
        self.type_message()
        self.heartbeat_title()
        self.floating_hearts()
    
    def run(self):
        self.root.mainloop()

# JALANKAN
if __name__ == "__main__":
    app = MaafRomantis()
    app.run()