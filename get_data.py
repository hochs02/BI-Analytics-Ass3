"""Download the OkCupid dataset to data/okcupid_profiles.csv and verify its checksum."""

import hashlib
import urllib.request
import zipfile
from pathlib import Path

URL = "https://www.kaggle.com/api/v1/datasets/download/andrewmvd/okcupid-profiles"
EXPECTED_SHA256 = "2a4a29a9ec90c157bbdd2a0a4238c9cb4d2fb4af450c73e9ccb25de7fdfbbe9c"

data_dir = Path(__file__).parent / "data"
zip_path = data_dir / "raw" / "okcupid-profiles.zip"
csv_path = data_dir / "okcupid_profiles.csv"


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


if csv_path.exists() and sha256(csv_path) == EXPECTED_SHA256:
    print("Data already present and verified.")
    raise SystemExit

if not zip_path.exists():
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    print("Downloading from Kaggle ...")
    try:
        urllib.request.urlretrieve(URL, zip_path)
    except OSError as error:
        raise SystemExit(f"Download failed ({error}). Download the zip from "
                         f"https://www.kaggle.com/datasets/andrewmvd/okcupid-profiles, "
                         f"save it as {zip_path} and run again.")

zipfile.ZipFile(zip_path).extract(csv_path.name, data_dir)

if sha256(csv_path) != EXPECTED_SHA256:
    raise SystemExit("Checksum mismatch: the file differs from the expected version.")
print(f"Data ready and verified: {csv_path}")
