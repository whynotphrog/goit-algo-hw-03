import sys
import shutil
from pathlib import Path


def copy_files(src: Path, dst: Path):
    try:
        for item in src.iterdir():
            if item.is_dir():
                copy_files(item, dst)
            else:
                ext = item.suffix[1:] if item.suffix else "no_ext"
                target_dir = dst / ext
                target_dir.mkdir(parents=True, exist_ok=True)

                shutil.copy2(item, target_dir / item.name)

    except Exception as e:
        print(f"Error: {e}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <source> [destination]")
        return

    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("dist")

    if not src.exists():
        print("Source directory does not exist")
        return

    dst.mkdir(parents=True, exist_ok=True)

    copy_files(src, dst)
    print("Done!")


if __name__ == "__main__":
    main()