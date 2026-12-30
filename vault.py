"""A memory store you control: see, expire, delete and export what an AI may remember."""
import json
from datetime import date
from pathlib import Path

class Vault:
    def __init__(self, path):
        self.path = Path(path)
        self.items = json.loads(self.path.read_text()) if self.path.exists() else []

    def _save(self):
        self.path.write_text(json.dumps(self.items, indent=1))

    def add(self, text, source, expires=None):
        item = {"id": max((i["id"] for i in self.items), default=0) + 1,
                "text": text, "source": source, "expires": expires}
        self.items.append(item)
        self._save()
        return item

    def delete(self, item_id):
        self.items = [i for i in self.items if i["id"] != item_id]
        self._save()

    def context(self, today=None):
        """Only what an AI may see now: items that have not expired."""
        today = today or date.today().isoformat()
        return [i["text"] for i in self.items if not i["expires"] or i["expires"] >= today]
