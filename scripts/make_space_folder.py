"""Copy exactly the files a Hugging Face Space needs into a new folder.

    python scripts/make_space_folder.py [FOLDER]      (default: dist/space)

Only the files listed below are ever copied, so nothing else in the project (private
documents, the virtual environment, Git history, notes) can end up in the upload.
"""
import shutil
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]

# Path in the Space -> path in this project.
FILES = {
    "README.md": "space/README.md",
    "requirements.txt": "space/requirements.txt",
    "app.py": "app.py",
    "policy.py": "policy.py",
    "rag.py": "rag.py",
    "search.py": "search.py",
    "static/index.html": "static/index.html",
    "data/policy.pdf": "data/policy.pdf",
    "data/NOTICE-policy.md": "data/NOTICE-policy.md",
}


def build_space_folder(dest: Path, project: Path = PROJECT) -> list[str]:
    """Create `dest` holding the files above; return their paths in the Space, sorted."""
    dest = Path(dest)
    missing = [source for source in FILES.values() if not (project / source).is_file()]
    if missing:
        raise ValueError(f"Missing file(s) in {project}: {', '.join(missing)}")
    if dest.exists() and any(dest.iterdir()):
        raise ValueError(f"{dest} is not empty. Use a new or empty folder, so no old files are uploaded.")
    for target, source in FILES.items():
        (dest / target).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(project / source, dest / target)
    return sorted(FILES)


if __name__ == "__main__":
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else PROJECT / "dist" / "space"
    try:
        written = build_space_folder(destination)
    except (ValueError, OSError) as error:
        sys.exit(f"Error: {error}")
    print(f"Wrote {len(written)} files to {destination}:")
    for name in written:
        print(f"  {name}")
