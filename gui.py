"""Generic Tk widgets: no musical knowledge or dialogue branching."""
import tkinter as tk
from tkinter import ttk


class Application:
    def __init__(self, root, session):
        self.root = root
        self.session = session
        root.title('Instrument Advisor')
        root.minsize(600, 360)
        self.frame = ttk.Frame(root, padding=24)
        self.frame.pack(fill='both', expand=True)
        self.heading = ttk.Label(self.frame, wraplength=560, font=('', 16, 'bold'))
        self.heading.pack(anchor='w', pady=(0, 20))
        self.options_frame = ttk.Frame(self.frame)
        self.options_frame.pack(fill='both', expand=True)
        self.error = ttk.Label(self.frame, foreground='#9b1c1c', wraplength=560)
        self.error.pack(anchor='w', pady=(12, 0))
        self.submit_button = ttk.Button(self.frame, text='Confirm', state='disabled',
                                        command=self._submit)
        self.submit_button.pack(anchor='e', pady=(16, 0))
        self._render()

    def _render(self):
        for child in self.options_frame.winfo_children():
            child.destroy()
        self.option_widgets = []
        self.error.configure(text='')
        result = self.session.result
        if result is not None:
            self.heading.configure(text=result.text)
            self.submit_button.pack_forget()
            return
        self.selection = tk.StringVar(master=self.root, value='')
        self.selection.trace_add('write', self._selection_changed)
        self.submit_button.state(['disabled'])
        question = self.session.question
        if question is None:
            raise RuntimeError('Inference ended without a question or result.')
        self.heading.configure(text=question.text)
        for option in question.options:
            widget = ttk.Radiobutton(self.options_frame, text=option.label,
                                     variable=self.selection, value=str(option.value))
            widget.pack(anchor='w', pady=6)
            self.option_widgets.append(widget)

    def _selection_changed(self, *_):
        selected = self.selection.get()
        allowed = {str(option.value) for option in self.session.question.options}
        self.submit_button.state(['!disabled'] if selected in allowed else ['disabled'])

    def _submit(self):
        question = self.session.question
        if question is None:
            return
        values = tuple(option.value for option in question.options
                       if str(option.value) == self.selection.get())
        try:
            self.session.answer(values)
        except ValueError as error:
            self.error.configure(text=str(error))
            return
        self._render()
