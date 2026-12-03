import sys
import os
from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_name = sys.argv[1]
    output_name = sys.argv[2]

    valid = (".jpg", ".jpeg", ".png")
    input_ext = os.path.splitext(input_name)[1].lower()
    output_ext = os.path.splitext(output_name)[1].lower()

    if output_ext not in valid:
        sys.exit("Invalid output")
    if input_ext not in valid:
        sys.exit("Invalid input")
    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")

    try:
        photo = Image.open(input_name)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")
    size = shirt.size

    photo = ImageOps.fit(photo, size)
    photo.paste(shirt, shirt)
    photo.save(output_name)


if __name__ == "__main__":
    main()
