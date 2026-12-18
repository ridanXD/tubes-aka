
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

from algorithms.strategy import InsertionSortStrategy, MergeSortStrategy, SortingContext
from utils.data_cases import CONDITIONS, prepare_data
from utils.dataset import load_dataset
from utils.benchmark import measure_time


class AutoSortApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoSort - Tubes AKA")
        self.root.geometry("1000x650")
        self.root.minsize(800, 500)

        self.cars = load_dataset()
        self.sorting_context = SortingContext(InsertionSortStrategy())

        self.create_widgets()
        self.reset_data()

    def create_widgets(self):
        title = ttk.Label(
            self.root,
            text="Pengurutan Harga Mobil Bekas",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=(20, 5))

        subtitle = ttk.Label(
            self.root,
            text="Analisis Kompleksitas Algoritma"
        )
        subtitle.pack(pady=(0, 15))

        controls = ttk.LabelFrame(
            self.root,
            text="Konfigurasi Pengujian",
            padding=15
        )
        controls.pack(fill="x", padx=20, pady=10)

        ttk.Label(
            controls, text="Jumlah data:"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.size_var = tk.StringVar(value="1000")

        ttk.Combobox(
            controls,
            textvariable=self.size_var,
            values=["100", "200", "400",
                    "600", "800", "1000"],
            state="readonly",
            width=12
        ).grid(row=0, column=1, padx=5)

        ttk.Label(
            controls, text="Kondisi data:"
        ).grid(row=0, column=2, padx=5)

        self.case_var = tk.StringVar(value="Acak")

        ttk.Combobox(
            controls,
            textvariable=self.case_var,
            values=CONDITIONS,
            state="readonly",
            width=15
        ).grid(row=0, column=3, padx=5)

        ttk.Label(
            controls, text="Urutan:"
        ).grid(row=1, column=0, padx=5, pady=10)

        self.order_var = tk.StringVar(value="Ascending")

        ttk.Combobox(
            controls,
            textvariable=self.order_var,
            values=["Ascending", "Descending"],
            state="readonly",
            width=12
        ).grid(row=1, column=1, padx=5)

        buttons = ttk.Frame(self.root)
        buttons.pack(pady=10)

        ttk.Button(
            buttons,
            text="Insertion Sort",
            command=self.run_insertion_sort
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons,
            text="Merge Sort",
            command=self.run_merge_sort
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons,
            text="Grafik Perbandingan",
            command=self.show_comparison_chart
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons,
            text="Reset Data",
            command=self.reset_data
        ).pack(side="left", padx=5)

        self.result_var = tk.StringVar(
            value="Running Time: - ms"
        )

        ttk.Label(
            self.root,
            textvariable=self.result_var,
            font=("Arial", 13, "bold")
        ).pack(pady=10)

        table_frame = ttk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        columns = (
            "name", "year", "price",
            "fuel", "transmission"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "name": "Nama Mobil",
            "year": "Tahun",
            "price": "Harga Jual (INR)",
            "fuel": "Bahan Bakar",
            "transmission": "Transmisi"
        }

        widths = {
            "name": 280,
            "year": 80,
            "price": 150,
            "fuel": 120,
            "transmission": 120
        }

        for column in columns:
            self.table.heading(
                column, text=headings[column]
            )
            self.table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        self.table.pack(fill="both", expand=True)

        self.status_var = tk.StringVar()

        ttk.Label(
            self.root,
            textvariable=self.status_var
        ).pack(pady=10)

    def prepare_data(self):
        n = int(self.size_var.get())
        return prepare_data(
            self.cars, n, self.case_var.get(),
            ascending=self.order_var.get() == "Ascending", seed=42
        )

    def show_data(self, data):
        for item in self.table.get_children():
            self.table.delete(item)

        for car in data:
            self.table.insert(
                "",
                "end",
                values=(
                    car["name"],
                    car["year"],
                    f'{car["selling_price"]:,}',
                    car["fuel"],
                    car["transmission"]
                )
            )

    def reset_data(self):
        data = self.prepare_data()
        self.show_data(data)

        self.result_var.set("Running Time: - ms")

        self.status_var.set(
            f"Total dataset: {len(self.cars)} | "
            f"Data ditampilkan: {len(data)} | "
            "Data awal pengujian"
        )

    def run_insertion_sort(self):
        self.run_sort(InsertionSortStrategy(), "Insertion Sort")

    def run_merge_sort(self):
        self.run_sort(MergeSortStrategy(), "Merge Sort")

    def run_sort(self, strategy, name):
        try:
            data = self.prepare_data()

            ascending = (
                self.order_var.get() == "Ascending"
            )

            self.sorting_context.set_strategy(strategy)
            result, elapsed = measure_time(self.sorting_context.sort, data, ascending)
            expected = sorted(data, key=lambda car: car["selling_price"],
                              reverse=not ascending)
            if result != expected:
                raise ValueError("Hasil pengurutan tidak sesuai referensi")

            self.show_data(result)

            self.result_var.set(
                f"{name}: {elapsed:.4f} ms"
            )

            self.status_var.set(
                f"Jumlah data: {len(result)} | "
                f"Kondisi: {self.case_var.get()} | "
                f"Urutan: {self.order_var.get()} | "
                "Pengurutan selesai"
            )

        except Exception as error:
            messagebox.showerror(
                "Error", str(error)
            )

    def show_comparison_chart(self):
        chart = Path(__file__).resolve().parent / "grafik_perbandingan.png"
        if not chart.is_file():
            messagebox.showinfo("Grafik belum tersedia",
                                "Jalankan python benchmark_comparison.py terlebih dahulu.")
            return
        from PIL import Image, ImageTk
        window = tk.Toplevel(self.root)
        window.title("Grafik Perbandingan")
        image = Image.open(chart)
        image.thumbnail((1100, 700))
        photo = ImageTk.PhotoImage(image)
        label = ttk.Label(window, image=photo)
        label.image = photo
        label.pack(padx=10, pady=10)
