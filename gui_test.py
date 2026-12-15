
import tkinter as tk
from tkinter import messagebox, filedialog

import kmp
import dna_analysis
import file_handler

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ==========================================
# COLORS AND SETTINGS
# ==========================================

BG_COLOR = "#F0F4F8"
CARD_COLOR = "#FFFFFF"
PRIMARY_COLOR = "#176B87"
DARK_COLOR = "#123047"
ACCENT_COLOR = "#64CCC5"
TEXT_COLOR = "#263238"

latest_report = ""


# ==========================================
# ABOUT PROJECT
# ==========================================

def show_about():

    about_text = (
        "PROJECT NAME\n"
        "DNA Sequence Matcher\n\n"
        "OBJECTIVE\n"
        "Slice and compare long biological data strings "
        "to find specific nucleotide sub-sequences.\n\n"
        "EXPECTED OUTCOME\n"
        "Identification of matching genetic patterns, "
        "demonstrating string manipulation applications "
        "in bioinformatics and healthcare tech.\n\n"
        "TECHNOLOGIES USED\n"
        "- Python\n"
        "- Tkinter\n"
        "- Matplotlib\n"
        "- KMP Pattern Matching Algorithm\n\n"
        "MAIN FEATURES\n"
        "- DNA sequence validation\n"
        "- KMP pattern searching\n"
        "- DNA base counting\n"
        "- GC and AT content analysis\n"
        "- Complementary DNA generation\n"
        "- Reverse complement generation\n"
        "- DNA region extraction\n"
        "- File import and report export\n"
        "- Visual data analysis\n"
        "- DNA pattern highlighting\n"
        "- Sample DNA loading\n\n"
        "PROJECT VERSION\n"
        "Version 1.0"
    )

    messagebox.showinfo(
        "About DNA Sequence Matcher",
        about_text
    )


# ==========================================
# LOAD SAMPLE DNA
# ==========================================

def load_sample_dna():

    dna = file_handler.read_dna_file(
        "data/sample_dna.txt"
    )

    if dna is None:

        messagebox.showerror(
            "File Error",
            "Unable to load sample DNA file."
        )
        return

    if not dna or any(base not in "ATGC" for base in dna):

        messagebox.showerror(
            "Invalid Sample",
            "The sample file is empty or contains invalid DNA bases."
        )
        return

    dna_entry.delete(0, tk.END)
    dna_entry.insert(0, dna)

    messagebox.showinfo(
        "Sample Loaded",
        "Sample DNA sequence loaded successfully!\n\n"
        f"Sequence Length: {len(dna)}"
    )


# ==========================================
# FILE IMPORT
# ==========================================

def browse_file():

    filename = filedialog.askopenfilename(
        title="Select DNA File",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if filename:

        dna = file_handler.read_dna_file(filename)

        if dna is None:

            messagebox.showerror(
                "File Error",
                "Unable to read the selected file."
            )
            return

        dna_entry.delete(0, tk.END)
        dna_entry.insert(0, dna)

        messagebox.showinfo(
            "Success",
            "DNA sequence imported successfully!"
        )


# ==========================================
# UPDATE DASHBOARD
# ==========================================

def update_dashboard(length, gc, matches):

    length_value.config(text=str(length))
    gc_value.config(text=f"{gc:.2f}%")
    matches_value.config(text=str(matches))


# ==========================================
# UPDATE CHARTS
# ==========================================

def update_charts(counts, gc, at):

    bases = ["A", "T", "G", "C"]

    values = [
        counts["A"],
        counts["T"],
        counts["G"],
        counts["C"]
    ]

    chart_axis.clear()

    bars = chart_axis.bar(
        bases,
        values,
        color=[
            "#176B87",
            "#64CCC5",
            "#F4A261",
            "#8E7DBE"
        ],
        width=0.6
    )

    chart_axis.set_title(
        "DNA Base Composition",
        fontsize=13,
        fontweight="bold",
        pad=12
    )

    chart_axis.set_xlabel("DNA Bases")
    chart_axis.set_ylabel("Number of Bases")

    chart_axis.set_ylim(
        0,
        max(values) + 1 if max(values) > 0 else 1
    )

    chart_axis.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    chart_axis.set_axisbelow(True)

    for bar, value in zip(bars, values):

        chart_axis.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            str(value),
            ha="center",
            va="bottom",
            fontweight="bold"
        )

    content_axis.clear()

    content_axis.pie(
        [gc, at],
        labels=["GC Content", "AT Content"],
        autopct="%1.1f%%",
        startangle=90,
        colors=["#176B87", "#64CCC5"],
        wedgeprops={
            "edgecolor": "white",
            "linewidth": 2
        }
    )

    content_axis.set_title(
        "GC vs AT Content",
        fontsize=13,
        fontweight="bold",
        pad=12
    )

    chart_figure.tight_layout(pad=5)
    chart_canvas.draw()


# ==========================================
# RESET CHARTS
# ==========================================

def reset_charts():

    chart_axis.clear()
    content_axis.clear()

    chart_axis.set_title(
        "DNA Base Composition",
        fontsize=13,
        fontweight="bold"
    )

    chart_axis.set_xlabel("DNA Bases")
    chart_axis.set_ylabel("Number of Bases")

    content_axis.set_title(
        "GC vs AT Content",
        fontsize=13,
        fontweight="bold"
    )

    chart_figure.tight_layout(pad=5)
    chart_canvas.draw()


# ==========================================
# HIGHLIGHT DNA MATCHES
# ==========================================

def highlight_matches(pattern, positions):

    if not pattern or not positions:
        return

    label_position = result_text.search(
        "DNA Sequence: ",
        "1.0",
        tk.END
    )

    if not label_position:
        return

    sequence_start = result_text.index(
        f"{label_position}+{len('DNA Sequence: ')}c"
    )

    for position in positions:

        match_start = result_text.index(
            f"{sequence_start}+{position}c"
        )

        match_end = result_text.index(
            f"{match_start}+{len(pattern)}c"
        )

        result_text.tag_add(
            "dna_match",
            match_start,
            match_end
        )

    result_text.tag_configure(
        "dna_match",
        background="#FFE66D",
        foreground="#123047",
        font=("Consolas", 10, "bold")
    )


# ==========================================
# CLEAR ALL / RESET
# ==========================================

def clear_all():

    global latest_report

    confirm = messagebox.askyesno(
        "Confirm Reset",
        "Are you sure you want to clear all inputs and results?"
    )

    if not confirm:
        return

    dna_entry.delete(0, tk.END)
    pattern_entry.delete(0, tk.END)
    start_entry.delete(0, tk.END)
    end_entry.delete(0, tk.END)

    result_text.delete("1.0", tk.END)

    latest_report = ""

    update_dashboard(0, 0, 0)

    reset_charts()

    messagebox.showinfo(
        "Reset Successful",
        "All input fields and analysis results have been cleared."
    )


# ==========================================
# DNA ANALYSIS
# ==========================================

def analyze_dna():

    global latest_report

    dna = dna_entry.get().strip().upper()
    pattern = pattern_entry.get().strip().upper()

    result_text.delete("1.0", tk.END)

    if not dna:

        messagebox.showerror(
            "Input Error",
            "Please enter a DNA sequence."
        )
        return

    valid_bases = "ATGC"

    if any(base not in valid_bases for base in dna):

        messagebox.showerror(
            "Invalid DNA",
            "Please use only A, T, G, and C."
        )
        return

    report = ""

    report += "DNA SEQUENCE ANALYSIS REPORT\n"
    report += "=" * 45 + "\n\n"

    report += "DNA INFORMATION\n"
    report += "-" * 45 + "\n"

    report += f"DNA Sequence: {dna}\n"
    report += f"Sequence Length: {len(dna)}\n\n"

    # KMP SEARCH

    report += "KMP PATTERN SEARCH\n"
    report += "-" * 45 + "\n"

    match_count = 0
    positions = []

    if pattern:

        if any(base not in valid_bases for base in pattern):

            report += "Error: Invalid search pattern.\n\n"

        elif len(pattern) > len(dna):

            report += "Pattern is longer than DNA sequence.\n\n"

        else:

            positions = kmp.kmp_search(dna, pattern)

            match_count = len(positions)

            report += f"Search Pattern: {pattern}\n"
            report += f"Total Occurrences: {match_count}\n"
            report += f"Matching Positions: {positions}\n\n"

    else:

        report += "No search pattern entered.\n\n"

    # BASE COUNTING

    counts = dna_analysis.count_bases(dna)

    report += "DNA BASE COUNTING\n"
    report += "-" * 45 + "\n"

    report += f"Adenine (A): {counts['A']}\n"
    report += f"Thymine (T): {counts['T']}\n"
    report += f"Guanine (G): {counts['G']}\n"
    report += f"Cytosine (C): {counts['C']}\n\n"

    # GC AND AT CONTENT

    gc = dna_analysis.calculate_gc_content(dna)
    at = dna_analysis.calculate_at_content(dna)

    report += "DNA CONTENT ANALYSIS\n"
    report += "-" * 45 + "\n"

    report += f"GC Content: {gc:.2f}%\n"
    report += f"AT Content: {at:.2f}%\n\n"

    # COMPLEMENT

    complement = dna_analysis.generate_complement(dna)

    report += "COMPLEMENTARY DNA\n"
    report += "-" * 45 + "\n"

    report += f"{complement}\n\n"

    # REVERSE COMPLEMENT

    reverse_complement = (
        dna_analysis.generate_reverse_complement(dna)
    )

    report += "REVERSE COMPLEMENT\n"
    report += "-" * 45 + "\n"

    report += f"{reverse_complement}\n\n"

    # REGION EXTRACTION

    start = start_entry.get().strip()
    end = end_entry.get().strip()

    report += "DNA REGION EXTRACTION\n"
    report += "-" * 45 + "\n"

    if start or end:

        try:

            start_index = int(start)
            end_index = int(end)

            if start_index < 0 or end_index < 0:

                report += "Error: Index cannot be negative.\n"

            elif start_index >= end_index:

                report += "Error: Start must be smaller than end.\n"

            elif end_index > len(dna):

                report += "Error: End index exceeds DNA length.\n"

            else:

                region = dna[start_index:end_index]

                report += f"Start Position: {start_index}\n"
                report += f"End Position: {end_index}\n"
                report += f"Extracted Region: {region}\n"

        except ValueError:

            report += "Error: Enter valid integer indexes.\n"

    else:

        report += "No region selected.\n"

    report += "\n" + "=" * 45 + "\n"
    report += "END OF REPORT\n"

    latest_report = report

    result_text.insert(tk.END, report)

    highlight_matches(pattern, positions)

    update_dashboard(
        len(dna),
        gc,
        match_count
    )

    update_charts(
        counts,
        gc,
        at
    )


# ==========================================
# SAVE REPORT
# ==========================================

def save_report():

    if not latest_report:

        messagebox.showwarning(
            "No Report",
            "Please analyze DNA before saving."
        )
        return

    filename = filedialog.asksaveasfilename(
        title="Save DNA Analysis Report",
        initialdir="reports",
        initialfile="dna_analysis_report.txt",
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not filename:
        return

    success = file_handler.save_report(
        filename,
        latest_report
    )

    if success:

        messagebox.showinfo(
            "Success",
            "DNA analysis report saved successfully!"
        )

    else:

        messagebox.showerror(
            "Error",
            "Unable to save the report."
        )


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("DNA Sequence Matcher")

root.geometry("1250x950")
root.minsize(950, 700)
root.configure(bg=BG_COLOR)


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(
    root,
    bg=DARK_COLOR,
    height=85
)

header.pack(fill=tk.X)
header.pack_propagate(False)

tk.Label(
    header,
    text="DNA SEQUENCE MATCHER",
    font=("Arial", 21, "bold"),
    fg="white",
    bg=DARK_COLOR
).pack(pady=(13, 2))

tk.Label(
    header,
    text="DNA Analysis | KMP Search | Sequence Processing",
    font=("Arial", 10),
    fg=ACCENT_COLOR,
    bg=DARK_COLOR
).pack()


# ==========================================
# INPUT CARD
# ==========================================

input_card = tk.Frame(
    root,
    bg=CARD_COLOR,
    padx=20,
    pady=8
)

input_card.pack(
    fill=tk.X,
    padx=25,
    pady=8
)

tk.Label(
    input_card,
    text="DNA INPUT",
    font=("Arial", 12, "bold"),
    fg=PRIMARY_COLOR,
    bg=CARD_COLOR
).pack(anchor="w", pady=(0, 5))

tk.Label(
    input_card,
    text="Enter DNA Sequence",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
).pack(anchor="w")

dna_entry = tk.Entry(
    input_card,
    font=("Arial", 11),
    relief=tk.SOLID,
    bd=1
)

dna_entry.pack(
    fill=tk.X,
    pady=4,
    ipady=4
)

input_button_frame = tk.Frame(
    input_card,
    bg=CARD_COLOR
)

input_button_frame.pack(fill=tk.X)

# NEW LOAD SAMPLE BUTTON

tk.Button(
    input_button_frame,
    text="LOAD SAMPLE DNA",
    command=load_sample_dna,
    bg="#26966F",
    fg="white",
    font=("Arial", 9, "bold"),
    relief=tk.FLAT,
    cursor="hand2"
).pack(side=tk.LEFT, padx=(0, 6), pady=3)

tk.Button(
    input_button_frame,
    text="Browse DNA File",
    command=browse_file,
    bg=PRIMARY_COLOR,
    fg="white",
    font=("Arial", 9, "bold"),
    relief=tk.FLAT,
    cursor="hand2"
).pack(side=tk.LEFT, pady=3)

tk.Label(
    input_button_frame,
    text="Search Pattern:",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
).pack(side=tk.LEFT, padx=(20, 5))

pattern_entry = tk.Entry(
    input_button_frame,
    font=("Arial", 10),
    width=25,
    relief=tk.SOLID,
    bd=1
)

pattern_entry.pack(side=tk.LEFT, ipady=3)


# ==========================================
# REGION EXTRACTION
# ==========================================

region_card = tk.Frame(
    root,
    bg=CARD_COLOR,
    padx=20,
    pady=7
)

region_card.pack(
    fill=tk.X,
    padx=25,
    pady=(0, 8)
)

tk.Label(
    region_card,
    text="DNA REGION EXTRACTION",
    font=("Arial", 11, "bold"),
    fg=PRIMARY_COLOR,
    bg=CARD_COLOR
).pack(anchor="w", pady=(0, 5))

region_frame = tk.Frame(
    region_card,
    bg=CARD_COLOR
)

region_frame.pack(anchor="w")

tk.Label(
    region_frame,
    text="Start:",
    bg=CARD_COLOR,
    fg=TEXT_COLOR
).pack(side=tk.LEFT)

start_entry = tk.Entry(
    region_frame,
    width=12,
    font=("Arial", 10)
)

start_entry.pack(side=tk.LEFT, padx=8)

tk.Label(
    region_frame,
    text="End:",
    bg=CARD_COLOR,
    fg=TEXT_COLOR
).pack(side=tk.LEFT)

end_entry = tk.Entry(
    region_frame,
    width=12,
    font=("Arial", 10)
)

end_entry.pack(side=tk.LEFT, padx=8)


# ==========================================
# ACTION BUTTONS
# ==========================================

button_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

button_frame.pack(pady=4)

tk.Button(
    button_frame,
    text="ANALYZE DNA",
    command=analyze_dna,
    bg=PRIMARY_COLOR,
    fg="white",
    font=("Arial", 10, "bold"),
    width=16,
    relief=tk.FLAT,
    cursor="hand2"
).pack(side=tk.LEFT, padx=5, ipady=6)

tk.Button(
    button_frame,
    text="SAVE REPORT",
    command=save_report,
    bg=ACCENT_COLOR,
    fg=DARK_COLOR,
    font=("Arial", 10, "bold"),
    width=16,
    relief=tk.FLAT,
    cursor="hand2"
).pack(side=tk.LEFT, padx=5, ipady=6)

tk.Button(
    button_frame,
    text="ABOUT PROJECT",
    command=show_about,
    bg=DARK_COLOR,
    fg="white",
    font=("Arial", 10, "bold"),
    width=16,
    relief=tk.FLAT,
    cursor="hand2"
).pack(side=tk.LEFT, padx=5, ipady=6)

tk.Button(
    button_frame,
    text="CLEAR ALL",
    command=clear_all,
    bg="#D9534F",
    fg="white",
    font=("Arial", 10, "bold"),
    width=16,
    relief=tk.FLAT,
    cursor="hand2"
).pack(side=tk.LEFT, padx=5, ipady=6)


# ==========================================
# STATISTICS DASHBOARD
# ==========================================

dashboard = tk.Frame(
    root,
    bg=BG_COLOR
)

dashboard.pack(
    fill=tk.X,
    padx=25,
    pady=7
)


def create_stat_card(parent, title, initial_value, color):

    card = tk.Frame(
        parent,
        bg=CARD_COLOR,
        padx=12,
        pady=8,
        highlightbackground=color,
        highlightthickness=2
    )

    card.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True,
        padx=6
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 9, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack()

    value_label = tk.Label(
        card,
        text=initial_value,
        font=("Arial", 20, "bold"),
        bg=CARD_COLOR,
        fg=color
    )

    value_label.pack(pady=3)

    return value_label


length_value = create_stat_card(
    dashboard,
    "DNA LENGTH",
    "0",
    PRIMARY_COLOR
)

gc_value = create_stat_card(
    dashboard,
    "GC CONTENT",
    "0.00%",
    "#26966F"
)

matches_value = create_stat_card(
    dashboard,
    "PATTERN MATCHES",
    "0",
    "#D17A22"
)


# ==========================================
# RESULTS AND CHART AREA
# ==========================================

content_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

content_frame.pack(
    fill=tk.BOTH,
    expand=True,
    padx=25,
    pady=10
)

content_frame.grid_rowconfigure(0, weight=1)
content_frame.grid_columnconfigure(0, weight=65)
content_frame.grid_columnconfigure(1, weight=35)


# ==========================================
# ANALYSIS RESULTS PANEL
# ==========================================

result_card = tk.Frame(
    content_frame,
    bg=CARD_COLOR,
    padx=12,
    pady=12
)

result_card.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 8)
)

tk.Label(
    result_card,
    text="ANALYSIS RESULTS / REPORT",
    font=("Arial", 13, "bold"),
    fg=PRIMARY_COLOR,
    bg=CARD_COLOR
).pack(anchor="w", pady=(0, 8))

result_frame = tk.Frame(result_card)

result_frame.pack(
    fill=tk.BOTH,
    expand=True
)

result_scrollbar = tk.Scrollbar(
    result_frame,
    orient=tk.VERTICAL
)

result_scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

result_text = tk.Text(
    result_frame,
    font=("Consolas", 10),
    bg="#F8FAFC",
    fg=TEXT_COLOR,
    wrap=tk.WORD,
    relief=tk.FLAT,
    padx=12,
    pady=12,
    yscrollcommand=result_scrollbar.set
)

result_text.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

result_scrollbar.config(
    command=result_text.yview
)


# ==========================================
# DATA VISUAL ANALYSIS PANEL
# ==========================================

chart_card = tk.Frame(
    content_frame,
    bg=CARD_COLOR,
    padx=12,
    pady=12
)

chart_card.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(8, 0)
)

tk.Label(
    chart_card,
    text="DATA VISUAL ANALYSIS",
    font=("Arial", 13, "bold"),
    fg=PRIMARY_COLOR,
    bg=CARD_COLOR
).pack(pady=(0, 8))


# SCROLLABLE CHART CONTAINER

chart_container = tk.Frame(chart_card)

chart_container.pack(
    fill=tk.BOTH,
    expand=True
)

chart_scrollbar = tk.Scrollbar(
    chart_container,
    orient=tk.VERTICAL
)

chart_scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

chart_canvas_widget = tk.Canvas(
    chart_container,
    bg=CARD_COLOR,
    highlightthickness=0,
    yscrollcommand=chart_scrollbar.set
)

chart_canvas_widget.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

chart_scrollbar.config(
    command=chart_canvas_widget.yview
)


# INNER CHART FRAME

chart_inner_frame = tk.Frame(
    chart_canvas_widget,
    bg=CARD_COLOR
)

chart_window = chart_canvas_widget.create_window(
    (0, 0),
    window=chart_inner_frame,
    anchor="nw"
)


def update_chart_scroll_region(event=None):

    chart_canvas_widget.configure(
        scrollregion=chart_canvas_widget.bbox("all")
    )


def resize_chart_width(event):

    chart_canvas_widget.itemconfigure(
        chart_window,
        width=event.width
    )


chart_inner_frame.bind(
    "<Configure>",
    update_chart_scroll_region
)

chart_canvas_widget.bind(
    "<Configure>",
    resize_chart_width
)


# ==========================================
# MATPLOTLIB CHARTS
# ==========================================

chart_figure = Figure(
    figsize=(5, 10),
    dpi=100
)

chart_axis = chart_figure.add_subplot(211)
content_axis = chart_figure.add_subplot(212)

chart_axis.set_title("DNA Base Composition")
content_axis.set_title("GC vs AT Content")

chart_figure.tight_layout(pad=5)

chart_canvas = FigureCanvasTkAgg(
    chart_figure,
    master=chart_inner_frame
)

chart_canvas.draw()

chart_canvas.get_tk_widget().pack(
    fill=tk.BOTH,
    expand=True
)


# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="DNA Sequence Matcher | Python + Tkinter + Matplotlib",
    font=("Arial", 9),
    bg=BG_COLOR,
    fg="#607D8B"
)

footer.pack(pady=(0, 5))


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()
