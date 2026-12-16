import joblib
import json
import numpy as np
import pandas as pd
import base64
import cv2
import wavelet
#import w2d
import sklearn
import pywt




def w2d(img, mode ='haar', level = 1):
    imArray= img
    # data type conversion.
    # convet into grayscale
    imArray = cv2.cvtColor(imArray, cv2.COLOR_RGB2GRAY)

    # CONVERT IT INTO FLOAT DATATYPE.
    imArray = np.float32(imArray)
    imArray /=255

    # compute cofficients
    coeffs = pywt.wavedec2(imArray, mode, level = level)

    # process Coefficients
    coeffs_H = list(coeffs)
    coeffs_H[0] *=0

    # reconstruct the image
    imArray_H = pywt.waverec2(coeffs_H, mode);
    imArray_H *=255
    imArray_H = np.uint8(imArray_H)

    return imArray_H