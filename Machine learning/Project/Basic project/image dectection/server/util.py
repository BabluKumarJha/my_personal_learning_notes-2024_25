import joblib
import json
import numpy as np
import pandas as pd
import base64
import cv2
from flask import Flask, request, jsonify
from wavelet import w2d
import sklearn

__class_name_to_number = {}
__class_number_to_name = {}

__model = None


# convert image into string. Base 64 # base 64 image encoding.
def classify_image(image_base64, file_path:None):
    ims = get_cropped_image_if_2_eyes(image_base64, file_path)
    result = []

    for img in ims:
        scalled_raw_img = cv2.resize(img, (32,32))
        img_har = w2d(img, 'db1',5)
        scalled_img_har = cv2.resize(img_har, (32,32))
        combined_img = np.vstack((scalled_raw_img.reshape(32*32,1),scalled_img_har.reshape(32*32,1)))
        len_image_array = 32*32*3+32*32
        final = combined_img(1, len_image_array).astype(float)

        __model.predict(final)[0]

def load_saved_artifacts():
    print("loading saved artifacts...start")
    global __class_name_to_number
    global __class_number_to_name

    with open("./artifacts/class_dictionary.json", "r") as f:
        __class_name_to_number = json.load(f)
        __class_number_to_name = {v:k for k,v in __class_name_to_number.items()}

    global __model
    if __model is None:
        with open('./artifacts/saved_image_model.pkl', 'rb') as f:
            __model = joblib.load(f)
    print("loading saved artifacts...done")





def get_cv2_image_from_base64(b64str):
    encoded_data = b64str.split(',')[1]
    nparr = np.fromstring(base64.b64decode(encoded_data), np.uint8)
    img = cv2.imdecoder(nparr, cv2.IMREAD_COLOR)
    return img


def get_cropped_image_if_2_eyes(image_path, image_base64_data):
    face_cascade =  cv2.CascadeClassifier("C:\\Users\\BKJST\\Downloads\\py-master\\DataScience\\CelebrityFaceRecognition\\model\\opencv\\haarcascades\\haarcascade_frontalface_default.xml")
    eye_cascade = cv2.CascadeClassifier('C:\\Users\\BKJST\\Downloads\\py-master\\DataScience\\CelebrityFaceRecognition\\model\\opencv\\haarcascades\\haarcascade_eye.xml')

    if image_path:
        img = cv2.imread(image_path)
    else:
        img = get_cv2_image_from_base64(image_base64_data)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3,5)

    cropped_faces = []
    for (x,y,w,h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = img[y:y+h, x:x+w]
        eyes = eye_cascade.detectMultiScale(roi_gray)



def get_b64_test_image_for_virat():
    with  open('b64.txt') as f:
        return f.read()




if __name__ == '__main__':
    load_saved_artifacts()
    # print(classify_image(get_b64_test_image_for_virat(),None))
