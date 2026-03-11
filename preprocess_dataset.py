
import os
import cv2
import numpy as np

input_folder = "dataset"
output_folder = "processed_dataset"

os.makedirs(output_folder, exist_ok=True)

for category in os.listdir(input_folder):
    category_path = os.path.join(input_folder, category)
    save_path = os.path.join(output_folder, category)

    os.makedirs(save_path, exist_ok=True)

    for img_name in os.listdir(category_path):
        img_path = os.path.join(category_path, img_name)

        try:
            img = cv2.imread(img_path)

            if img is None:
                continue

            img = cv2.resize(img,(224,224))

            img = img/255.0

            save_img = (img*255).astype(np.uint8)

            cv2.imwrite(os.path.join(save_path,img_name),save_img)

        except:
            continue
