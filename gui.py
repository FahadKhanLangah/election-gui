import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv

data = []  


def load_csv():
    global data
    filepath = filedialog.askopenfilename(
        title="Select Election CSV",
        filetypes=[("CSV Files", "*.csv")]
    )

    if not filepath:
        return

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data = list(reader)

        if not data:
            messagebox.showerror("Error", "CSV file is empty!")
            return

        # Fill dropdown with candidate names
        candidates = [row["candidate"] for row in data]
        candidate_dropdown["values"] = candidates

        messagebox.showinfo("Success", "CSV loaded successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to load CSV:\n{e}")


def show_result():
    if not data:
        messagebox.showwarning("Warning", "Please load a CSV file first!")
        return

    selected = candidate_dropdown.get()

    if not selected:
        messagebox.showwarning("Warning", "Please select a candidate!")
        return

    # Find candidate info
    cand = next((row for row in data if row["candidate"] == selected), None)

    if not cand:
        messagebox.showerror("Error", "Candidate not found in CSV!")
        return

    # Calculate total votes
    total_votes = sum(int(row["votes"]) for row in data)
    cand_votes = int(cand["votes"])
    percentage = (cand_votes / total_votes) * 100

    # Show result
    result_label.config(
        text=f"Candidate: {cand['candidate']}\n"
             f"Party: {cand['party']}\n"
             f"Votes: {cand_votes}\n"
             f"Percentage: {percentage:.2f}%"
    )


def show_winner():
    if not data:
        messagebox.showwarning("Warning", "Load a CSV first!")
        return

    # Find the candidate with the maximum votes
    winner = max(data, key=lambda x: int(x["votes"]))

    result_label.config(
        text=f"WINNER:\n{winner['candidate']} ({winner['party']})\nVotes: {winner['votes']}"
    )


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Election Result Viewer")
root.geometry("450x400")

# Load CSV Button
load_btn = tk.Button(root, text="Load Election CSV", command=load_csv)
load_btn.pack(pady=10)

# Candidate selection
ttk.Label(root, text="Select Candidate:").pack()

candidate_dropdown = ttk.Combobox(root, state="readonly")
candidate_dropdown.pack(pady=5)

# Show result button
result_btn = tk.Button(root, text="Show Result", command=show_result)
result_btn.pack(pady=10)

# Winner button
winner_btn = tk.Button(root, text="Show Winner", command=show_winner)
winner_btn.pack(pady=5)

# Result display
result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=20)

root.mainloop()
