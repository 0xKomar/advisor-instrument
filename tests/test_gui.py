"""Real Tk integration tests; run with a display (or Xvfb)."""
import importlib.util
import os
import tkinter as tk
import unittest
from tkinter import ttk

from engine import Session


@unittest.skipUnless(os.environ.get('DISPLAY'), 'GUI tests require DISPLAY')
class GuiTests(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.addCleanup(self.root.destroy)
        self.root.withdraw()

    def app(self):
        self.assertIsNotNone(importlib.util.find_spec('gui'), 'GUI is not implemented')
        from gui import Application
        app = Application(self.root, Session())
        self.root.update()
        return app

    def test_real_clicks_reach_result_and_clear_previous_options(self):
        app = self.app()
        app.option_widgets[0].invoke()
        self.assertFalse(app.submit_button.instate(['disabled']))
        app.submit_button.invoke()
        self.root.update()
        self.assertIn('child prodigy', app.heading.cget('text'))
        self.assertEqual(len(app.option_widgets), 2)
        self.assertTrue(app.submit_button.instate(['disabled']))
        app.option_widgets[0].invoke()
        app.submit_button.invoke()
        self.root.update()
        self.assertEqual(app.heading.cget('text'), 'Violin')
        self.assertEqual(app.option_widgets, [])
        self.assertFalse(app.submit_button.winfo_ismapped())

    def test_initial_question_and_radio_buttons_are_shown(self):
        app = self.app()
        self.assertIn('How old', app.heading.cget('text'))
        self.assertEqual(len(app.option_widgets), 3)
        self.assertTrue(all(isinstance(widget, ttk.Radiobutton) for widget in app.option_widgets))
        self.assertTrue(app.submit_button.instate(['disabled']))


if __name__ == '__main__':
    unittest.main()
