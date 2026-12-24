from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "cls-ar-gift_final.zip"
FILES = (
    ".gitignore",
    ".nojekyll",
    "CODEX_CONTINUARE.md",
    "INAINTE_DE_PUBLICARE.txt",
    "RAPORT_TESTARE.md",
    "README.md",
    "index.html",
    "targets.mind",
    "poster_A3_final.pdf",
    "poster_A3_final.png",
    "poster_A3_preview.png",
    "requirements.txt",
    "create_archive.py",
    "create_poster.py",
    "create_qr.py",
    "verify_local.py",
    "verify_live.py",
    "assets/ADR_23_AR.mp4",
    "assets/qr_final.png",
    "assets/processed/masina_decupata.png",
    "assets/source/fotografie_originala_masina.webp",
    "assets/source/poster_referinta.png",
    "assets/source/poster_A3_final_user.png",
    "assets/source/referinta_cu_rama.webp",
)


with ZipFile(OUTPUT, "w", ZIP_DEFLATED, compresslevel=8) as archive:
    for relative in FILES:
        source = ROOT / relative
        if not source.is_file():
            raise FileNotFoundError(source)
        archive.write(source, relative)

print(f"Created {OUTPUT} with {len(FILES)} files")
