# Library imports
import pathlib
import tensorflow as tf
import numpy as np
import pandas as pd
import PIL
import json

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
print("Num annotations:          " + str(num_annotations))

# Parse through all the annotation .json files and find out how many 
# distinct sign labels there are and how many there are. 
category_set = set()
sign_type_set = set()
variant_set = set()

for annotation in ANNOTATION_DIR.iterdir():
    # .gitkeep file is here to keep the directory when it is empty
    # so we need to skip it
    if annotation.name == ".gitkeep":
        continue

    annotation_path = ANNOTATION_DIR / annotation.name
    with open(annotation_path, "r") as file:
        data = json.load(file)
        sign_list = data["objects"]
        # Iterate through the signs and get every label
        for sign in sign_list:
            parts = sign["label"].split("--")

            category = parts[0]
            sign_type = parts[1] if len(parts) > 1 else None
            variant = parts[2] if len(parts) > 2 else None

            category_set.add(category)

            if sign_type is not None:
                sign_type_set.add(sign_type)

            if variant is not None:
                variant_set.add(variant)

print(category_set)
print(sign_type_set)
print(variant_set)
