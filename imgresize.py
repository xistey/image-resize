import argparse
import os
from PIL import Image

def resize(input_path, width=None, height=None, percent=None, output=None):
    img = Image.open(input_path)
    if percent: w, h = int(img.width*percent/100), int(img.height*percent/100)
    elif width and height: w, h = width, height
    elif width: ratio = width/img.width; w, h = width, int(img.height*ratio)
    elif height: ratio = height/img.height; w, h = int(img.width*ratio), height
    else: print("Specify width, height, or percent"); return
    img = img.resize((w, h), Image.LANCZOS)
    out = output or f"resized_{os.path.basename(input_path)}"
    img.save(out)
    print(f"Resized to {w}x{h}: {out}")

def main():
    parser = argparse.ArgumentParser(description='Resize images')
    parser.add_argument('input', help='Input image path')
    parser.add_argument('-w', '--width', type=int)
    parser.add_argument('-ht', '--height', type=int)
    parser.add_argument('-p', '--percent', type=float)
    parser.add_argument('-o', '--output', help='Output path')
    args = parser.parse_args()
    resize(args.input, args.width, args.height, args.percent, args.output)

if __name__ == '__main__': main()