from ads_ml.data import download


def test_skips_when_file_exists(tmp_path, monkeypatch):
    fake_csv = tmp_path / "vehicles.csv"
    fake_csv.write_text("price\n100\n")

    monkeypatch.setattr(download, "folder", tmp_path)
    monkeypatch.setattr(download, "csv_path", fake_csv)

    def fail(*args, **kwargs):
        raise AssertionError("Kaggle should not be called when the file exists")

    monkeypatch.setattr(download.subprocess, "run", fail)
    result = download.download_data()
    assert result == fake_csv
