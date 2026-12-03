
from pathlib import Path
import yaml
import cv2
from collections import Counter

ROOT = Path(__file__).resolve().parent / "original_dataset"
print("Dataset location:", ROOT)

if not (ROOT / "data.yaml").exists():
    raise FileNotFoundError(
        f"data.yaml not found at: {ROOT}"
    )
# Read dataset configuration
with open(ROOT / "data.yaml", "r") as f:
    config = yaml.safe_load(f)

print("\n========== DATASET INFORMATION ==========")
print("Number of classes:", config["nc"])
print("Class names:", config["names"])

splits = ["train", "valid", "test"]

for split in splits:

    image_folder = ROOT / split / "images"
    label_folder = ROOT / split / "labels"

    if not image_folder.exists():
        print(f"\n{split}: image folder not found")
        continue

    images = list(image_folder.glob("*"))

    image_count = 0
    missing_labels = 0
    empty_labels = 0
    object_counts = Counter()

    for image_path in images:

        if image_path.suffix.lower() not in [
            ".jpg", ".jpeg", ".png", ".bmp", ".webp"
        ]:
            continue

        image_count += 1

        label_path = (
            label_folder / f"{image_path.stem}.txt"
        )

        if not label_path.exists():
            missing_labels += 1
            continue

        lines = label_path.read_text().splitlines()

        if not lines:
            empty_labels += 1
            continue

        for line in lines:
            try:
                values = line.split()
                class_id = int(float(values[0]))
                object_counts[class_id] += 1
            except (ValueError, IndexError):
                print("Suspicious annotation:", label_path)

    print(f"\n========== {split.upper()} ==========")
    print("Images:", image_count)
    print("Missing label files:", missing_labels)
    print("Empty label files:", empty_labels)
    print("Class distribution:", dict(object_counts))
