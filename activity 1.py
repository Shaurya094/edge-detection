import cv2
import numpy as np
import matplotlib.pyplot as plt

def display(title, image):
    plt.figure(figsize=(8, 8))
    if len(image.shape) == 2:
        plt.imshow(image, cmap='gray')
    else:
        plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis('off')
    plt.show()

def interactive_edge_detection(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print("No image found")
        return
    
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display("Original Grayscale Image", gray_image)

    print ("Select and option: \n1. Sobel Edge \n2. Cany Edge \n3. Laplacian Edge \n4. Gaussian Smoothing \n5. Median Filtering \n6. Exit")

    while True:
        choice = int(input("Enter your chouce (1-6): "))
        if choice == 1:
            sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
            sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
            combined_sobel = cv2.bitwise_or(sobelx.astype(np.uint8), sobely.astype(np.uint8))
            display("Sobel Edge Detection", combined_sobel)
        elif choice == 2:
            print ("Adjust thresholds for Canny (default: 100 and 200)")
            lower_thresh = int(input("Enter lower threshold: "))
            upper_thresh = int(input("Enter upper threshold: "))
            edges = cv2.Canny(gray_image, lower_thresh, upper_thresh)
            display("Canny Edge Detection", edges)
        elif choice == 3:
            laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
            display("Laplacian Edge Detection", np.abs(laplacian).astype(np.uint8))
        elif choice == 4:
            print("Adjust kernel size for Gausian blur (must be odd, defualt: 5)")
            kernel_size = int(input("Enter hernel size (odd): "))
            blurred = cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
            display("Gaussian Smoother Image", blurred)
        elif choice == 5:
            print("Adjust kernel size for Median blur (must be odd, defualt: 5)")
            kernel_size = int(input("Enter hernel size (odd): "))
            median_filtered = cv2.medianBlur(image, kernel_size)
            display("Median Filtered Image", median_filtered)
        elif choice == 6:
            print("Exiting...")
            break
        else: 
            print("Invalid choice. Please enter a number from 1 - 6.")

interactive_edge_detection('example.jpg')