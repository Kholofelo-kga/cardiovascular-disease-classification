# Paste into one Colab cell. Copies nothing out of Drive except into a zip that downloads to you.
from google.colab import drive, files
from pathlib import Path
import zipfile
drive.mount("/content/drive")
ROOT = Path("/content/drive/MyDrive/PLOS_ONE_Revision_2026")
KEEP = {".csv", ".json", ".txt", ".md", ".ipynb", ".py", ".xlsx", ".docx"}
OUT = Path("/content/PLOS_results.zip")
n = 0
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(ROOT.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in KEEP:
            continue
        mb = f.stat().st_size / 1e6
        if mb > 24:
            print(f"SKIPPED, too large ({mb:.0f} MB): {f.relative_to(ROOT)}")
            continue
        z.write(f, f.relative_to(ROOT))
        n += 1
        print(f.relative_to(ROOT))
print(f"\n{n} files, {OUT.stat().st_size / 1e6:.1f} MB")
files.download(str(OUT))
