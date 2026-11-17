import os
import zipfile

SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
DEST_PATH = os.path.join(SOURCE_DIR, "Anki_EDN_nid.ankiaddon")

EXCLUDES = [
    "__pycache__",
    "meta.json",
    "tests",
    "debug_",
    "manual_",
    "INSTRUCTIONS_DEBUG",
    ".git",
    ".gitignore",
    ".vscode",
    ".idea",
    ".ankiaddon",
    ".log",
    "update_nid_mapping.py"
]

def should_exclude(rel_path):
    parts = rel_path.split(os.sep)
    for part in parts:
        for exclude in EXCLUDES:
            if exclude in part or (exclude.startswith("*") and part.endswith(exclude.replace("*", ""))):
                return True
    return False

def create_addon_package():
    # Actualisation prealable du mapping NID
    try:
        from update_nid_mapping import update_nid_mapping
        print("Actualisation prealable du mapping NID...")
        update_nid_mapping()
    except Exception as e:
        print(f"Note: actualisation du mapping ignoree ou echouee: {e}")

    print(f"\nPackaging addon from: {SOURCE_DIR}")
    print(f"Destination: {DEST_PATH}")
    
    with zipfile.ZipFile(DEST_PATH, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(SOURCE_DIR):
            dirs[:] = [d for d in dirs if not should_exclude(d)]
            for file in files:
                if should_exclude(file):
                    continue
                abs_path = os.path.join(root, file)
                rel_path = os.path.relpath(abs_path, SOURCE_DIR)
                print(f"Adding: {rel_path}")
                zipf.write(abs_path, rel_path)

    print("\nPackage created successfully!")

if __name__ == "__main__":
    try:
        create_addon_package()
    except Exception as e:
        print(f"Error: {e}")
