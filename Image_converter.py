import os, sys
from PIL import Image


class First():
    def __init__(self,image):
        self.image = Image.open(image)

    def convert_png(self):
        f, e = os.path.splitext(self.image.filename)
        r_file = f + ".png"
        try:
            self.image.save(r_file)
            return r_file
        except OSError:
            print("Can't convert", self.image.filename)
            return None



test_img = First("images/image_1.jpg")

print(test_img.convert_png())
