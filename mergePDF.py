import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pypdf import PdfWriter
import os

class PDFMergerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cranmer Frontsheet Merger - Merge Multiple PDFs into One")
                
        self.files = []
        
        tk.Label(root, text="Glue PDFs Together", font=("Arial", 16)).pack(pady=10)
        
        tk.Button(root, text="Add PDF Files", command=self.add_files).pack(pady=5)
        tk.Button(root, text="Add Folder", command=self.add_folder).pack(pady=5)
        
        self.listbox = tk.Listbox(root, selectmode=tk.EXTENDED, height=10)
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Remove Selected", command=self.remove_selected).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Clear All", command=self.clear_all).pack(side=tk.LEFT, padx=5)
        
        tk.Label(root, text="Output Filename:").pack()
        self.output_name = tk.Entry(root, width=50)
        self.output_name.insert(0, "merged_document.pdf")
        self.output_name.pack(pady=5)
        
        tk.Button(root, text="Merge PDFs", bg="green", fg="white", font=("Arial", 12), command=self.merge).pack(pady=10)
    
    def add_files(self):
        files = filedialog.askopenfilenames(filetypes=[("PDF Files", "*.pdf")])
        for f in files:
            if f not in self.files:
                self.files.append(f)
                self.listbox.insert(tk.END, os.path.basename(f))
    
    def add_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            for file in os.listdir(folder):
                if file.lower().endswith(".pdf"):
                    full_path = os.path.join(folder, file)
                    if full_path not in self.files:
                        self.files.append(full_path)
                        self.listbox.insert(tk.END, file)
    
    def remove_selected(self):
        selected = self.listbox.curselection()
        for idx in reversed(selected):
            self.files.pop(idx)
            self.listbox.delete(idx)
    
    def clear_all(self):
        self.files.clear()
        self.listbox.delete(0, tk.END)
    
    def merge(self):
        if not self.files:
            messagebox.showwarning("No files", "Add at least one PDF")
            return
        
        output_name = self.output_name.get().strip()
        if not output_name.endswith(".pdf"):
            output_name += ".pdf"
        
        save_path = filedialog.asksaveasfilename(defaultextension=".pdf", initialfile=output_name)
        if not save_path:
            return
        
        try:
            merger = PdfWriter()
            for pdf in self.files:
                merger.append(pdf)
            
            with open(save_path, "wb") as f:
                merger.write(f)
            merger.close()
            
            messagebox.showinfo("Success", f"Merged PDF saved:\n{save_path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMergerApp(root)
    root.mainloop()