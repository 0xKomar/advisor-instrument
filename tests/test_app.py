import importlib.util
import os
import unittest


@unittest.skipUnless(os.environ.get('DISPLAY'), 'GUI tests require DISPLAY')
class EntryPointTests(unittest.TestCase):
    def test_application_starts_with_a_real_window(self):
        self.assertIsNotNone(importlib.util.find_spec('app'), 'Application entry point is not implemented')
        from app import create_app
        application = create_app()
        self.addCleanup(application.root.destroy)
        application.root.update()
        self.assertEqual(application.root.title(), 'Instrument Advisor')
        self.assertTrue(application.root.winfo_viewable())
        self.assertIn('How old', application.heading.cget('text'))
