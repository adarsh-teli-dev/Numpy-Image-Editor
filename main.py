import cv2
import numpy as np
from operations import (
    adjust_brightness,
    negative_image,
    greyscale_image,
    black_white,
    flip_horizontal,
    vertical_flip,
    crop,
    blue_channel,
    green_channel,
    red_channel,
)

image = cv2.imread("images/input.jpg")
image2 = cv2.imread("images/handwritten.jpg")

while True:

    print("========== NUMPY IMAGE EDITOR ==========")
    print("1. Increase Brightness")
    print("2. Decrease Brightness")
    print("3. Negative Image")
    print("4. Grayscale")
    print("5. Black & White")
    print("6. Flip Horizontal")
    print("7. Flip Vertical")
    print("8. Crop")
    print("9. Blue Channel")
    print("10. Green Channel")
    print("11. Red Channel")
    print("12. Image Information")
    print("0. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        value = int(input("Enter brightness value: "))
        output = adjust_brightness(image, value)
        cv2.imwrite("images/output.jpg", output)
        print("Brightness adjusted successfully!")

    elif choice == 2:
        value = int(input("Enter brightness value: "))
        output = adjust_brightness(image, -value)
        cv2.imwrite("images/output.jpg", output)
        print("Brightness decreased successfully!")

    elif choice == 3:
        output = negative_image(image)
        cv2.imwrite("images/output.jpg", output)
        print("Negative image saved!")

    elif choice == 4:
        output = greyscale_image(image)
        cv2.imwrite("images/output.jpg", output)
        print("Grayscale image saved!")

    elif choice == 5:
        threshold = int(input("Enter threshold (0-255): "))
        output = black_white(image2, threshold)
        cv2.imwrite("images/output.jpg", output)
        print("Black & White image saved!")

    elif choice == 6:
        output = flip_horizontal(image)
        cv2.imwrite("images/output.jpg", output)
        print("Horizontal Flip saved!")

    elif choice == 7:
        output = vertical_flip(image)
        cv2.imwrite("images/output.jpg", output)
        print("Vertical Flip saved!")

    elif choice == 8:

        row_start = int(input("Start Row: "))
        row_end = int(input("End Row: "))
        col_start = int(input("Start Column: "))
        col_end = int(input("End Column: "))

        output = crop(image, row_start, row_end, col_start, col_end)

        cv2.imwrite("images/output.jpg", output)

        print("Cropped image saved!")

    elif choice == 9:
        output = blue_channel(image)
        cv2.imwrite("images/output.jpg", output)
        print("Blue channel saved!")

    elif choice == 10:
        output = green_channel(image)
        cv2.imwrite("images/output.jpg", output)
        print("Green channel saved!")

    elif choice == 11:
        output = red_channel(image)
        cv2.imwrite("images/output.jpg", output)
        print("Red channel saved!")

    elif choice == 12:

        print("\n========== IMAGE INFORMATION ==========")
        print("Type:", type(image))
        print("Shape:", image.shape)
        print("Dimensions:", image.ndim)
        print("Size:", image.size)
        print("Datatype:", image.dtype)
        print("Item Size:", image.itemsize)
        print("Minimum Pixel:", image.min())
        print("Maximum Pixel:", image.max())
        print("Pixel [100,100]:", image[100,100])

    elif choice == 0:
        print("\nThank you for using NumPy Image Editor!")
        break

    else:
        print("Invalid Choice!")