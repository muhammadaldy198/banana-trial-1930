import os
import shutil
from pathlib import Path

# Deny contingency: banana-peel dog, raised paw, cat judge
# with gavel. Thumbnail-first, denial readable at a glance,
# and the banana peel is Exhibit A against him.
def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "cartoon.jpg"
    if not src.exists():
        raise FileNotFoundError("cartoon.jpg missing beside main.py")
    if src.stat().st_size > 1024 * 1024:
        raise ValueError("image must stay under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
