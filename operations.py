import numpy as np 

def adjust_brightness(image, value):
    result = image.astype(np.int32)
    result = result + value
    result = np.clip(result, 0, 255)
    return result.astype(np.uint8)

def negative_image(image):
    return 255-image

def greyscale_image(image):
    return image.mean(axis = 2).astype(np.uint8)

def black_white(image, threshold=127):
    grey = greyscale_image(image)
    return np.where(grey > threshold, 255, 0).astype(np.uint8)

def flip_horizontal(image):
    return image[:,::-1]

def vertical_flip(image):
    return image[::-1,:]

def crop(image,row_start,row_end,col_start,col_end):
    return image[row_start:row_end,col_start:col_end]

def blue_channel(image):
    blue = image.copy()

    blue[:, :, 1] = 0
    blue[:, :, 2] = 0

    return blue

def green_channel(image):
    green = image.copy()

    green[:, :, 0] = 0
    green[:, :, 2] = 0

    return green


def red_channel(image):
    red = image.copy()

    red[:, :, 0] = 0
    red[:, :, 1] = 0

    return red