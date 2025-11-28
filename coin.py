import cv2
import numpy as np
import os
print("\nSelect the coin image file...")
image_path = input("Enter image file name (example: coins.jpg): ")
if not os.path.exists(image_path):
    print("\n Error: File not found!")
    print(" Make sure the image is in the SAME folder as main.py")
    exit()
img = cv2.imread(image_path)
print("✅ Image loaded successfully!")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (7, 7), 0)
ret, thresh = cv2.threshold(blur, 120, 255, cv2.THRESH_BINARY_INV)
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
diameters = []
for c in contours:
    (x, y), radius = cv2.minEnclosingCircle(c)
    diameter = radius * 2
    diameters.append(round(diameter, 2))
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
sorted_diameters = bubble_sort(diameters)
total = 0
def classify_coin(arr, index=0):
    global total
    if index == len(arr):
        return
    d = arr[index]
    if 19 <= d <= 21:
        print(f"Diameter: {d} → ₹1 coin detected")
        total += 1
    elif 22 <= d <= 23:
        print(f"Diameter: {d} → ₹2 coin detected")
        total += 2
    elif 23 < d <= 25:
        print(f"Diameter: {d} → ₹5 coin detected")
        total += 5
    elif 25 < d <= 28:
        print(f"Diameter: {d} → ₹10 coin detected")
        total += 10
    else:
        print(f"Diameter: {d} → Unknown coin")
    classify_coin(arr, index + 1)
print("\nDetected Diameters:", sorted_diameters)
print("\nClassifying Coins...\n")
classify_coin(sorted_diameters)
print("\n--------------------------------")
print(" TOTAL MONEY =", total, "₹")
print("--------------------------------")
cv2.imshow("Detected Coins", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
