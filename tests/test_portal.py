import tempfile
import unittest
import subprocess
import sys
from portal import scaffold
class PortalTests(unittest.TestCase):
    def test_scaffold_and_generated_tests(self):
        with tempfile.TemporaryDirectory() as root:
            path=scaffold('demo-service',root)
            self.assertTrue((path/'Dockerfile').exists())
            subprocess.run([sys.executable,'-m','unittest','discover','-v'],cwd=path,check=True)
            with self.assertRaises(FileExistsError): scaffold('demo-service',root)
    def test_path_escape(self):
        with self.assertRaises(ValueError): scaffold('../escape','.')
