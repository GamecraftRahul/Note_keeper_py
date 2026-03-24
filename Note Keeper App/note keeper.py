import tkinter as tk
from tkinter import messagebox
import mysql.connector

# ---------------- DATABASE CONNECTION ----------------
def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="RAHUL123",
            database="notekeeperdb"
        )
        return conn
    except:
        messagebox.showerror("Error", "Unable to connect to MySQL database.")
        return None

# ---------------- MAIN APPLICATION ----------------
class NoteKeeper:
    def __init__(self, root):
        self.root = root
        self.root.title("Note Keeper")
        self.root.geometry("650x500")
        self.root.configure(bg="#e8f0fe")

        # Title Label
        tk.Label(root, text="NOTE KEEPER",
                 font=("Arial", 20, "bold"),
                 bg="#e8f0fe",
                 fg="#1a73e8").pack(pady=10)

        # Frame for Note Inputs
        box_frame = tk.Frame(root, bg="#ffffff", bd=2, relief="ridge")
        box_frame.pack(pady=10)

        # Title Entry
        tk.Label(box_frame, text="Title:", font=("Arial", 12), bg="#ffffff").grid(row=0, column=0, padx=10, pady=5)
        self.title_entry = tk.Entry(box_frame, width=40, font=("Arial", 12))
        self.title_entry.grid(row=0, column=1, padx=10, pady=5)

        # Content Text Box
        tk.Label(box_frame, text="Content:", font=("Arial", 12), bg="#ffffff").grid(row=1, column=0, padx=10, pady=5)
        self.content_box = tk.Text(box_frame, width=45, height=10, font=("Arial", 11))
        self.content_box.grid(row=1, column=1, padx=10, pady=5)

        # Buttons
        btn_frame = tk.Frame(root, bg="#e8f0fe")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Save Note", command=self.save_note,
                  bg="#1a73e8", fg="white",
                  font=("Arial", 12), width=15).grid(row=0, column=0, padx=10)

        tk.Button(btn_frame, text="Load Notes", command=self.load_notes,
                  bg="#34a853", fg="white",
                  font=("Arial", 12), width=15).grid(row=0, column=1, padx=10)

        # Notes List
        self.notes_list = tk.Listbox(root, width=50, height=10, font=("Arial", 11))
        self.notes_list.pack(pady=10)
        self.notes_list.bind("<<ListboxSelect>>", self.show_note)

    # ---------------- SAVE NOTE ----------------
    def save_note(self):
        title = self.title_entry.get().strip()
        content = self.content_box.get("1.0", tk.END).strip()

        if title == "":
            messagebox.showwarning("Warning", "Please enter a title.")
            return

        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO notes (title, content) VALUES (%s, %s)",
                (title, content)
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Note saved successfully!")
            self.load_notes()

    # ---------------- LOAD NOTES ----------------
    def load_notes(self):
        self.notes_list.delete(0, tk.END)
        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, title FROM notes")
            for row in cursor.fetchall():
                self.notes_list.insert(tk.END, f"{row[0]} - {row[1]}")
            conn.close()

    # ---------------- DISPLAY SELECTED NOTE ----------------
    def show_note(self, event):
        try:
            selected = self.notes_list.get(self.notes_list.curselection())
            note_id = selected.split(" - ")[0]
        except:
            return

        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT title, content FROM notes WHERE id=%s", (note_id,))
            note = cursor.fetchone()
            conn.close()

            if note:
                self.title_entry.delete(0, tk.END)
                self.title_entry.insert(0, note[0])

                self.content_box.delete("1.0", tk.END)
                self.content_box.insert(tk.END, note[1])


# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = NoteKeeper(root)
    root.mainloop()
