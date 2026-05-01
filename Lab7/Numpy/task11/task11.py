import numpy as np
from PIL import Image

def bw_convert():
    img = Image.open("input.jpg")
    arr = np.array(img)
    img_bw = (0.2989 * arr[:,:,0] + 0.5870 * arr[:,:,1] + 0.1140 * arr[:,:,2]).round().astype(np.uint8)
    Image.fromarray(img_bw).save("output.jpg")

if __name__ == '__main__':
    bw_convert()