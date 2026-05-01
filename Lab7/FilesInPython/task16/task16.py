with open("input.bmp", "rb") as f:
    header = f.read(54)
    data = f.read()

data_neg = bytes([255 - b for b in data])

with open("output.bmp", "wb") as f:
    f.write(header + data_neg)