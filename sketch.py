import cv2 as cv

def image_to_sketch(input_path, output_path):
    image=cv.imread(input_path)
    gray_image = cv.cvtColor(image, cv.COLOR_BGR2GRAY)

    invert_image = cv.bitwise_not(gray_image)

    blur_image = cv.GaussianBlur(invert_image,(21,21),0)

    invert_blur = cv.bitwise_not(blur_image)

    sketch = cv.divide(gray_image,invert_blur,scale=256.0)

    cv.imwrite(output_path,sketch)