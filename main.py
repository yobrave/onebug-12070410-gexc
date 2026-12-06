import json
import os
import pathlib


class Carrier:
    limit = 200

    def __init__(self, home, destdir):
        self.home = pathlib.Path(home)
        self.destdir = pathlib.Path(destdir)

    def load(self):
        return (self.home / "entry.txt").read_text(encoding="utf-8")

    def ship(self, text):
        self.destdir.mkdir(parents=True, exist_ok=True)
        dest = self.destdir / "entry.txt"
        dest.write_text(text, encoding="utf-8", newline="\n")
        return dest

    def receipt(self, text, dest):
        body = text.strip()
        good = 1 <= len(body) <= self.limit
        return {"bytes": dest.stat().st_size, "chars": len(body), "valid": good, "delivered": str(dest)}


def main():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    c = Carrier(pathlib.Path(__file__).resolve().parent, env)
    data = c.load()
    where = c.ship(data)
    print(json.dumps(c.receipt(data, where)))


main()
