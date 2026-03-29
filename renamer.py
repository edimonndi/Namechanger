import tkinter as tk
from tkinter import filedialog, messagebox
import os
import time

class ImageRenamerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bulk Image Renamer")
        self.root.geometry("400x300")
        
        # Variables
        self.selected_files = []
        
        # UI Elements
        self.label_instruction = tk.Label(root, text="Step 1: Select Images", font=("Arial", 12))
        self.label_instruction.pack(pady=10)
        
        self.btn_select = tk.Button(root, text="Select Images", command=self.select_images)
        self.btn_select.pack(pady=5)
        
        self.label_count = tk.Label(root, text="No files selected", fg="gray")
        self.label_count.pack(pady=5)
        
        self.label_name = tk.Label(root, text="Step 2: Enter Base Name", font=("Arial", 12))
        self.label_name.pack(pady=10)
        
        self.entry_name = tk.Entry(root, font=("Arial", 12))
        self.entry_name.pack(pady=5)
        
        self.btn_rename = tk.Button(root, text="Rename All", command=self.rename_files, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.btn_rename.pack(pady=20)
        
        self.status_label = tk.Label(root, text="", fg="blue")

        self.footer_label = tk.Label(root, text="Created by @windmotion", fg="gray", font=("Arial", 8))
        self.footer_label.pack(side=tk.BOTTOM, pady=(0, 8))

        self.status_label.pack(side=tk.BOTTOM, pady=10)

    def select_images(self):
        filetypes = (
            ('Image files', '*.jpg *.jpeg *.png *.gif *.bmp *.tiff *.webp'),
            ('All files', '*.*')
        )
        filenames = filedialog.askopenfilenames(
            title='Open images',
            initialdir='/',
            filetypes=filetypes
        )
        if filenames:
            self.selected_files = list(filenames)
            count = len(self.selected_files)
            self.label_count.config(text=f"{count} files selected")
            self.status_label.config(text="Files loaded.")
        
    def rename_files(self):
        if not self.selected_files:
            messagebox.showwarning("Warning", "Please select images first.")
            return
            
        base_name = self.entry_name.get().strip()
        if not base_name:
            messagebox.showwarning("Warning", "Please enter a base name.")
            return

        try:
            count_renamed = self.perform_rename(self.selected_files, base_name)
            
            self.selected_files = [] # Clear selection after rename logic
            self.label_count.config(text="No files selected")
            self.entry_name.delete(0, tk.END)
            messagebox.showinfo("Success", f"Successfully renamed {count_renamed} files!")
            self.status_label.config(text="Done!")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_label.config(text="Error occurred.")

    @staticmethod
    def perform_rename(file_list, base_name):
        # Sort files by creation/modification time (oldest first)
        # using getctime for Windows creation time logic
        sorted_files = sorted(file_list, key=lambda f: os.path.getctime(f))
        
        count_renamed = 0
        
        for index, file_path in enumerate(sorted_files, start=1):
            directory = os.path.dirname(file_path)
            extension = os.path.splitext(file_path)[1]
            
            new_filename = f"{base_name}_{index}{extension}"
            new_path = os.path.join(directory, new_filename)
            
            if new_path != file_path:
                os.rename(file_path, new_path)
                count_renamed += 1
                
        return count_renamed

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageRenamerApp(root)
    root.mainloop()
