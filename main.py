from pathlib import Path
from datetime import datetime

#Paths

downloads = Path.home() / "Downloads"
documents = Path.home() / "Documents"


def move_pdf_and_filter_by_year(_from_, _to_):
    pdf_path = _to_ / "PDF"

    if not pdf_path.exists():
        pdf_path.mkdir()

    for files in _from_.glob("*.pdf"):
        if files.is_file():

            new_pdf_path = pdf_path / files.name

            if not new_pdf_path.exists():
                files.rename(new_pdf_path)

            else:
                print(f"{files.name} exist in {new_pdf_path}")


    for files in pdf_path.iterdir():
        if files.is_file():
            
            time = files.stat().st_mtime
            date = datetime.fromtimestamp(time)
            year = str(date.year)

            dir_year = pdf_path / year
            
            dir_year.mkdir(parents=True, exist_ok=True)

            end_path = dir_year / files.name

            if not end_path.exists():
                files.rename(end_path)


move_pdf_and_filter_by_year(downloads, documents)