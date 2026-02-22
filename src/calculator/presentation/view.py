import tkinter as tk
from calculator.presentation.controller import CalculatorController


class CalculatorView:
    def __init__(self) -> None:
        self.controller = CalculatorController()
        self.root = tk.Tk()
        self.root.title("Calculator")

        self.entry1 = tk.Entry(self.root)
        self.entry1.grid(row=0, column=0)

        self.entry2 = tk.Entry(self.root)
        self.entry2.grid(row=0, column=1)

        self.result_label = tk.Label(self.root, text="Result:")
        self.result_label.grid(row=1, column=0, columnspan=2)

        self._create_buttons()

    def _create_buttons(self) -> None:
        for i, op in enumerate(["+", "-", "*", "/"]):
            self._create_button(op, i)

    def _create_button(self, op: str, index: int) -> None:
        button = tk.Button(
            self.root,
            text=op,
            command=lambda: self._calculate(op),
        )
        button.grid(row=2 + index // 2, column=index % 2)

    def _calculate(self, op: str) -> None:
        try:
            a = float(self.entry1.get())
            b = float(self.entry2.get())
            result = self.controller.handle(op, a, b)
            self.result_label.config(text=f"Result: {result}")
        except Exception as e:
            self.result_label.config(text=str(e))

    def run(self) -> None:
        self.root.mainloop()
