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

TRAIN_DATA_DIR      = pathlib.Path("./data/train/")
TEST_DATA_DIR       = pathlib.Path("./data/test/")
VALIDATE_DATA_DIR   = pathlib.Path("./data/validate/")
ANNOTATION_DIR      = pathlib.Path("./data/annotations/")

num_training_images = len(list(TRAIN_DATA_DIR.glob("*.jpg")))
num_test_images     = len(list(TEST_DATA_DIR.glob("*.jpg")))
num_validate_images = len(list(VALIDATE_DATA_DIR.glob("*.jpg")))

print("Num training data images: " + str(num_training_images))
print("Num test data images:     " + str(num_test_images))
print("Num validate data images: " + str(num_validate_images))