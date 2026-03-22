import io
import unittest
from contextlib import redirect_stdout

from main import TextEditor


class TextEditorTestCase(unittest.TestCase):
    def _silent_call(self, fn, *args):
        # Suppress console output from display() for clean test runs.
        with redirect_stdout(io.StringIO()):
            fn(*args)

    # Normal cases
    def test_normal_add_characters_builds_text(self):
        editor = TextEditor()

        self._silent_call(editor.add_text, "a")
        self._silent_call(editor.add_text, "b")
        self._silent_call(editor.add_text, "c")

        self.assertEqual(editor.current_text(), "abc")

    def test_normal_delete_removes_last_character(self):
        editor = TextEditor()

        self._silent_call(editor.add_text, "x")
        self._silent_call(editor.add_text, "y")
        self._silent_call(editor.delete_text)

        self.assertEqual(editor.current_text(), "x")

    def test_normal_undo_reverts_last_add(self):
        editor = TextEditor()

        self._silent_call(editor.add_text, "m")
        self._silent_call(editor.add_text, "n")
        self._silent_call(editor.undo)

        self.assertEqual(editor.current_text(), "m")

    # Edge cases
    def test_edge_delete_on_empty_text_keeps_empty(self):
        editor = TextEditor()

        self._silent_call(editor.delete_text)

        self.assertEqual(editor.current_text(), "")

    def test_edge_undo_on_empty_history_keeps_empty(self):
        editor = TextEditor()

        self._silent_call(editor.undo)

        self.assertEqual(editor.current_text(), "")

    def test_edge_undo_after_delete_restores_character(self):
        editor = TextEditor()

        self._silent_call(editor.add_text, "z")
        self._silent_call(editor.delete_text)
        self._silent_call(editor.undo)

        self.assertEqual(editor.current_text(), "z")


if __name__ == "__main__":
    unittest.main()