import threading
import tkinter as tk
from tkinter import ttk, messagebox
from .core import system_info, public_ip, disk_usage, read_speed, block_ip

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Linux Helper Tool')
        self.geometry('760x520')
        self.minsize(720, 480)
        self._build()

    def _build(self):
        title = ttk.Label(self, text='Linux Helper Tool', font=('Arial', 20, 'bold'))
        title.pack(pady=12)
        frame = ttk.Frame(self)
        frame.pack(fill='x', padx=12)
        ttk.Button(frame, text='System info', command=self.show_info).pack(side='left', padx=4)
        ttk.Button(frame, text='Public IP', command=self.show_ip).pack(side='left', padx=4)
        ttk.Button(frame, text='Disk usage', command=self.show_disk).pack(side='left', padx=4)
        ttk.Button(frame, text='Read speed test', command=self.show_speed).pack(side='left', padx=4)
        block = ttk.Frame(self)
        block.pack(fill='x', padx=12, pady=8)
        ttk.Label(block, text='Block IP:').pack(side='left')
        self.ip_entry = ttk.Entry(block, width=20)
        self.ip_entry.pack(side='left', padx=6)
        ttk.Button(block, text='Block via iptables', command=self.do_block).pack(side='left')
        self.out = tk.Text(self, wrap='word', font=('Monospace', 11))
        self.out.pack(fill='both', expand=True, padx=12, pady=12)
        self.write('Ready. Press a button.\n')

    def write(self, text):
        self.out.delete('1.0', 'end')
        self.out.insert('end', text)

    def run_bg(self, fn):
        self.write('Working...')
        def worker():
            try:
                result = fn()
            except Exception as e:
                result = f'Error: {e}'
            self.after(0, lambda: self.write(str(result)))
        threading.Thread(target=worker, daemon=True).start()

    def show_info(self):
        self.run_bg(lambda: '\n'.join(f'{k}: {v}' for k, v in system_info().items()))
    def show_ip(self):
        self.run_bg(public_ip)
    def show_disk(self):
        self.run_bg(lambda: '\n'.join(f'{k}: {v}' for k, v in disk_usage('/').items()))
    def show_speed(self):
        self.run_bg(lambda: f'Read speed: {read_speed(64)} MB/s')
    def do_block(self):
        ip = self.ip_entry.get().strip()
        if not ip:
            messagebox.showwarning('No IP', 'Enter IP address first')
            return
        self.run_bg(lambda: block_ip(ip))

def main():
    App().mainloop()
if __name__ == '__main__': main()
