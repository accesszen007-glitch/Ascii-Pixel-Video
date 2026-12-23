import cv2
import os

INPUT_VIDEO = "eye (2).mp4"
OUTPUT_VIDEO = "pixel_output.mp4"

PIXEL_WIDTH = 120

cap = cv2.VideoCapture(INPUT_VIDEO)

if not cap.isOpened():
    print("Cannot open video:", INPUT_VIDEO)
    raise SystemExit

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

small_height = max(1, int(height * PIXEL_WIDTH / width))

writer = cv2.VideoWriter(
    OUTPUT_VIDEO,
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps if fps > 0 else 25,
    (width, height)
)

print("Processing video...")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    small = cv2.resize(frame, (PIXEL_WIDTH, small_height))
    pixel = cv2.resize(
        small, (width, height),
        interpolation=cv2.INTER_NEAREST
    )
    writer.write(pixel)

cap.release()
writer.release()

print("Conversion completed!")
print("Saved:", OUTPUT_VIDEO)