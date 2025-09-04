from cv2 import imread
import imagehash as imsh
from matplotlib import image as mpimg
from matplotlib import pyplot as plt
from PIL import Image
from scipy import ndimage

angle = -90

image_1 = mpimg.imread("20191222_212459.jpg")
rotated_image_1 = ndimage.rotate(image_1, angle, reshape = True)
plt.imshow(rotated_image_1)
plt.show()

image_2 = mpimg.imread("20191222_212458.jpg")
rotated_image_2 = ndimage.rotate(image_2, angle, reshape = True)
plt.imshow(rotated_image_2)
plt.show()

image_1_a = "20191222_212459.jpg"
hash_1 = imsh.average_hash(Image.open(image_1_a))
hash_1a = imsh.phash(Image.open(image_1_a))
hash_1b = imsh.dhash(Image.open(image_1_a))

image_2_a = "20191222_212458.jpg"
hash_2 = imsh.average_hash(Image.open(image_2_a))
hash_2a = imsh.phash(Image.open(image_2_a))
hash_2b = imsh.dhash(Image.open(image_2_a))

print("This is average hash 1: ", hash_1)
print("This is average hash 2: ", hash_2, "\n")

print("This is p-hash 1a: ", hash_1a)
print("This is p-hash 2a: ", hash_2a, "\n")

print("This is d-hash 1b: ", hash_1b)
print("This is d-hash 2b: ", hash_2b)

comparison1 = hash_1 - hash_2
print("\nFor a 64-bit average hash, a Hamming distance \n"
      "greater than 10 is considered large, indicating that \n"
      "two images are likely different. A distance of 5 \n"
      "or less generally suggests that the images are similar.")
print("The hamming distance for the average hash is: ", comparison1)

comparison2 = hash_1a - hash_2a
print("\nFor a 64-bit p-hash, a Hamming distance \n"
      "greater than 10 is considered large, indicating that \n"
      "two images are likely different. A distance of 5 \n"
      "or less generally suggests that the images are similar.")
print("The hamming distance for the phash is: ", comparison2)

comparison3 = hash_1b - hash_2b
print("\nFor a 64-bit d-hash, a Hamming distance \n"
      "greater than 10 is considered large, indicating that \n"
      "two images are likely different. A distance of 5 \n"
      "or less generally suggests that the images are similar.")
print("The hamming distance for the dhash is: ", comparison3)





