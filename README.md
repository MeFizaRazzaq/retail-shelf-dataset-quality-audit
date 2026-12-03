@"
# Retail Shelf Dataset Quality Audit

## Project Overview

A practical computer vision project focused on dataset quality analysis, annotation validation, data cleaning, and augmentation.

The project uses a retail shelf object detection dataset to investigate how dataset quality affects model performance.

## Objectives

- Analyze dataset structure and class distribution.
- Identify missing and invalid annotations.
- Detect duplicate images.
- Inspect image quality.
- Validate bounding box annotations.
- Apply data cleaning techniques.
- Experiment with data augmentation.
- Compare YOLOv8 model performance before and after improvements.

## Dataset

Retail Shelf Availability

Source: https://universe.roboflow.com/nick-workplace/retail-shelf-availability-r4z1v

The original dataset is not included in this repository. Please refer to its source for licensing and download information.

## Technologies

- Python
- OpenCV
- Pandas
- NumPy
- Matplotlib
- Ultralytics YOLOv8

## Project Structure

```text
Retail_Shelf_Availability/
├── audit/
├── baseline/
├── cleaned_dataset/
├── original_dataset/
├── results/
├── inspect_dataset.py
├── .gitignore
└── README.md