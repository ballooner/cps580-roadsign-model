# Library imports
import pathlib
import tensorflow as tf
import numpy as np
import pandas as pd
import PIL
import json
import matplotlib.pyplot as plt

# Keras imports
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.models import Sequential

# Creating the variables that hold the paths to all the image and annotation data
TRAIN_DATA_DIR      = pathlib.Path("./data/train/")
TEST_DATA_DIR       = pathlib.Path("./data/test/")
VALIDATE_DATA_DIR   = pathlib.Path("./data/validate/")
ANNOTATION_DIR      = pathlib.Path("./data/annotations/")

# Store and print the amount of images and annotations that the fully annotated dataset contains
# the total number of images will be larger than the amount of annotations
# because not every image contains a sign
num_training_images = len(list(TRAIN_DATA_DIR.glob("*.jpg")))
num_test_images     = len(list(TEST_DATA_DIR.glob("*.jpg")))
num_validate_images = len(list(VALIDATE_DATA_DIR.glob("*.jpg")))
num_annotations     = len(list(ANNOTATION_DIR.glob("*.json")))

print("Num training data images: " + str(num_training_images))
print("Num test data images:     " + str(num_test_images))
print("Num validate data images: " + str(num_validate_images))
print("Total images:             " + str(num_training_images + num_test_images + num_validate_images))
print("Num annotation files:     " + str(num_annotations))

# Parse through all the annotation .json files and find out how many 
# distinct sign labels there are and how many there are. 
category_dict   = {}
sign_type_dict  = {}
variant_dict    = {}
num_signs       = 0

for annotation in ANNOTATION_DIR.iterdir():
    # .gitkeep file is here to keep the directory when it is empty
    # so we need to skip it
    if annotation.name == ".gitkeep":
        continue

    annotation_path = ANNOTATION_DIR / annotation.name
    with open(annotation_path, "r") as file:
        data = json.load(file)
        sign_list = data["objects"]
        num_signs += len(sign_list)
        # Iterate through the signs and get every label
        for sign in sign_list:
            # Labels are separated by "--" into three parts
            # for category, sign type, and variant, so we need to split these parts out and count them
            parts = sign["label"].split("--")

            category = parts[0]
            sign_type = parts[1] if len(parts) > 1 else None
            variant = parts[2] if len(parts) > 2 else None

            category_dict[category] = category_dict.get(category, 0) + 1

            if sign_type is not None:
                sign_type_dict[sign_type] = sign_type_dict.get(sign_type, 0) + 1

            if variant is not None:
                variant_dict[variant] = variant_dict.get(variant, 0) + 1

print(category_dict)
print(sign_type_dict)
print(variant_dict)
print("Number of signs: " + str(num_signs))

# Convert sign type dictionary into a Pandas Series
sign_type_counts = pd.Series(sign_type_dict)

# Sort by frequency and select the 20 most common sign types
top_20_signs = sign_type_counts.sort_values(
    ascending=False
).head(20)

# Create horizontal bar chart
plt.figure(figsize=(12, 8))

top_20_signs.sort_values().plot(
    kind="barh"
)

plt.title("Top 20 Most Common Traffic Sign Types")
plt.xlabel("Number of Annotations")
plt.ylabel("Sign Type")

plt.tight_layout()
plt.show()

print("Number of unique sign types:", len(sign_type_dict))
print("Most common sign type:", max(sign_type_dict, key=sign_type_dict.get))
print("Least common sign type:", min(sign_type_dict, key=sign_type_dict.get))

print("Most common count:", max(sign_type_dict.values()))
print("Least common count:", min(sign_type_dict.values()))