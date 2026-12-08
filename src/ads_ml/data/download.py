import subprocess
from pathlib import Path

folder = Path("data/raw")
dataset = "austinreese/craigslist-carstrucks-data"
csv_path = folder / "vehicles.csv"


def download_data():
    if not folder.exists():
        folder.mkdir(parents=True)
    if not csv_path.exists():
        subprocess.run(
            [
                "kaggle",
                "datasets",
                "download",
                "-d",
                dataset,
                "-p",
                str(folder),
                "--unzip",
            ],
            check=True,
        )
    if not csv_path.exists():
        raise FileNotFoundError(
            f"{csv_path} не найден в папке {folder}. Пожалуйста, убедитесь, что файл был успешно загружен и распакован."
        )
    return csv_path


if __name__ == "__main__":
    print(download_data())
