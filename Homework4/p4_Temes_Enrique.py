#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Image blurring library.
@author: icardei
"""

import numpy as np
import matplotlib.pyplot as plt

def image_load(filename):
    """Load an image file into an ndarray."""
    return plt.imread(filename)

def image_save(filename, img):
    """Save an image img into a file with a given name filename."""
    plt.imsave(filename, img)
    
def img_blur(img, weights):
    """ A faster implementation for weighted blurring with numpy.
    img is the image ndarray
    weights is the n x n matrix used for the convolution, i.e. the weights.
    """
    (h, w, _) = img.shape
    hoffsets = np.arange(weights.shape[1], dtype=np.int32) - int(weights.shape[1] / 2)
    voffsets = np.arange(weights.shape[0], dtype=np.int32) - int(weights.shape[0] / 2)
    sums = np.zeros(img.shape, dtype=np.float64)
    total_weight = 0
    for i in voffsets:
        for j in hoffsets:
            # print(i + int(weights.shape[0] / 2), j + int(weights.shape[1] / 2))
            weight = weights[i + int(weights.shape[0] / 2), j + int(weights.shape[1] / 2)] 
            total_weight += weight
            # slice ranges for img and for the blurred image array, sums
            tsum = (max(0, i),min(h + i, h), max(0,j), min(w+j, w))
            ta = (max(0,-i), min(h, h-i), max(0, -j), min(w-j,w))
            (sr0, sr1, sc0, sc1) = tsum
            (ar0, ar1, ac0, ac1) = ta
            # update weighted sum with the current slice and current weight:
            sums[sr0:sr1, sc0:sc1] += img[ar0:ar1, ac0:ac1].astype(np.float64) * weight
    # scale each pixel value by 1/total_weight
    b = (sums / total_weight).astype(np.uint8)  # convert pixel values to uint8
    return b

#Problem 4
#Part A
def img_miniature(img, slices):
    weights1 = np.ones((3,3))
    weights2 = np.ones((7,7))
    weights3 = np.ones((11,11))

    blurred1 = img_blur(img, weights1)
    blurred2 = img_blur(img, weights2)
    blurred3 = img_blur(img, weights3)

    height = img.shape[0]
    slice_height = height // slices
    sections = []
    for i in range(0, slices):
        start_row = i*slice_height
        if i == slices - 1:
            end_row = height
        else:
            end_row = (i+1)*slice_height

        if i == 0 or i == 4:
            sections.append(blurred3[start_row:end_row, :, :])
        elif i == 1 or i == 3:
            sections.append(blurred2[start_row:end_row, :, :])
        else:
            sections.append(blurred1[start_row:end_row, :, :])

    return np.concatenate(sections, axis=0)

#Part B
def main():
    filename = "florida-keys-800-480.jpg" 
    img = image_load(filename)
    miniature = img_miniature(img, 5)
    image_save("florida-keys-miniature.png", miniature)

main()
