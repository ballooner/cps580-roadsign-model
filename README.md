## Intallation Steps
1. Clone repo
2. Download Mapillary data and put them into the correct folders.
[Mapillary Data](https://www.mapillary.com/dataset/trafficsign)

Download: 
* mtsd_fully_annoted_annotation.zip
* mtsd_fully_annotated_images.test.zip
* mtsd_fully_annotated_images.train.0.zip
* mtsd_fully_annotated_images.train.1.zip
* mtsd_fully_annotated_images.train.2.zip
* mtsd_fully_annotated_images.val.zip

The mtsd_fully_annotated_images.test.zip folder, when extracted,
will contain an images folder. Copy the images to the test folder in the data
directory that is in the repo. 

The mtsd_fully_annotated_images.train.*.zip 
folders will also have image folders, copy the images from them into the
train folder that is in the data directory. 

Do the same thing with the
mtsd_fully_annotated_images_val folder but put the images into the validate 
directory. 

The mtsd_fully_annotated_annotation.zip will contain a "annotations" folder.
Put all the .json files that are contained within this folder into the
annotations directory within the project's data folder.

3. Create a Python env, activate it,
and install the requirements in requirements.txt

4. Now you can run the model.py file
