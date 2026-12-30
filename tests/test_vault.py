import tempfile
import unittest
from pathlib import Path
from vault import Vault

class VaultTest(unittest.TestCase):
    def test_expiry_delete_and_persistence(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "v.json"
            vault = Vault(path)
            vault.add("keep", "me")
            old = vault.add("old", "me", "2000-01-01")
            self.assertEqual(vault.context(), ["keep"])
            vault.delete(old["id"])
            self.assertEqual(len(Vault(path).items), 1)
