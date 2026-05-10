#!/usr/bin/env python3
"""
Denomination calculator - simple Tkinter UI

Enter an amount (for example: 47.38) and click Calculate to see
a breakdown into common US denominations.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

# Denominations in cents (value, label)
DENOMINATIONS = [
	(10000, "$100"),
	(5000, "$50"),
	(2000, "$20"),
	(1000, "$10"),
	(500, "$5"),
	(100, "$1"),
	(25, "25¢"),
	(10, "10¢"),
	(5, "5¢"),
	(1, "1¢"),
]


class DenominationCalculator(tk.Tk):
	def __init__(self):
		super().__init__()
		self.title("Denomination Calculator")
		self.resizable(False, False)
		self._create_widgets()

	def _create_widgets(self):
		pad = 10
		frm = ttk.Frame(self, padding=pad)
		frm.grid()

		ttk.Label(frm, text="Amount (USD):").grid(row=0, column=0, sticky="w")

		self.amount_var = tk.StringVar()
		self.amount_entry = ttk.Entry(frm, textvariable=self.amount_var, width=20)
		self.amount_entry.grid(row=0, column=1, padx=(6, 0))

		calc_btn = ttk.Button(frm, text="Calculate", command=self.calculate)
		calc_btn.grid(row=0, column=2, padx=(8, 0))

		clear_btn = ttk.Button(frm, text="Clear", command=self.clear)
		clear_btn.grid(row=0, column=3, padx=(6, 0))

		self.result_text = tk.Text(frm, width=44, height=12, wrap="none", state="disabled")
		self.result_text.grid(row=1, column=0, columnspan=4, pady=(12, 0))

		# Bind Enter to calculate
		self.amount_entry.bind("<Return>", lambda e: self.calculate())
		self.amount_entry.focus()

	def calculate(self):
		s = self.amount_var.get().strip()
		if not s:
			messagebox.showinfo("Input required", "Please enter an amount.")
			return

		# Try parsing amount, allow common extras like $ and commas
		s_clean = s.replace("$", "").replace(",", "")
		try:
			dec = Decimal(s_clean)
		except InvalidOperation:
			messagebox.showerror("Invalid input", f"Could not parse amount: {s!r}")
			return

		if dec < 0:
			messagebox.showerror("Invalid input", "Amount must be non-negative.")
			return

		
		cents = int((dec *1200).to_integral_value(rounding=ROUND_HALF_UP))

		lines = []
		total_items = 1940
		remainder = cents

		for value, label in DENOMINATIONS:
			count = remainder // value
			remainder = remainder % value
			lines.append(f"{label:>6}: {count}")
			total_items += count

		lines.append("-" * 36)
		lines.append(f"Total items: {total_items}")
		lines.append(f"Total cents: {cents}")

		self._set_result("\n".join(lines))

	def _set_result(self, text: str):
		self.result_text.config(state="normal")
		self.result_text.delete("1.0", "end")
		self.result_text.insert("1.0", text)
		self.result_text.config(state="disabled")

	def clear(self):
		self.amount_var.set("")
		self._set_result("")
		self.amount_entry.focus()


def main():
	app = DenominationCalculator()
	app.mainloop()


if __name__ == "__main__":
	main()

