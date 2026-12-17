import io
import unittest
from contextlib import redirect_stdout

from main import main


class MainTest(unittest.TestCase):
    def test_main_prints_greeting(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main()

        self.assertEqual(output.getvalue(), "Hello from Cloudera AI!\n")


if __name__ == "__main__":
    unittest.main()
