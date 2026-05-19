# Student Guide: Smart Object Detector

## 1. What Is a Deep Neural Network?

A deep neural network is a machine learning model made of many connected layers. Each layer learns patterns from data. In image projects, early layers may learn edges and colors, middle layers may learn shapes, and deeper layers may learn objects like cars, people, bottles, or animals.

Top technology companies use neural networks for:

- Face recognition
- Language translation
- Voice assistants
- Medical image analysis
- Recommendation systems
- Robotics
- Object detection

## 2. Classification vs Object Detection

Image classification answers:

```text
What is in this image?
```

Object detection answers:

```text
What objects are in this image, and where are they located?
```

Object detection gives:

- Object name
- Bounding box position
- Confidence score

## 3. Project Execution Steps

### Step A: Open the Project Folder

Open a terminal in the project folder.

### Step B: Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step C: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step D: Generate Sample Data

```bash
python src/create_sample_image.py
```

### Step E: Detect Objects

```bash
python src/detect_objects.py --image data/sample_objects.png
```

### Step F: Check the Output

Open:

```text
outputs/detected_objects.png
outputs/detection_results.txt
```

## 4. How the Beginner Detector Works

The beginner detector uses color segmentation:

1. Reads the image.
2. Converts it from BGR color format to HSV color format.
3. Finds red, blue, green, and yellow regions.
4. Removes small noise using image processing.
5. Finds contours.
6. Draws bounding boxes.
7. Saves the result.

This is not a full deep neural network, but it helps students understand the object detection pipeline before using complex AI models.

## 5. How to Upgrade to Deep Learning

Install YOLO support:

```bash
pip install ultralytics
```

Run:

```bash
python src/detect_objects.py --mode yolo --image data/sample_objects.png
```

YOLO can detect many common real-world objects. The first run may download model weights from the internet.

## 6. Mini Assignments

1. Add one more colored object to `src/create_sample_image.py`.
2. Add its HSV range to `src/detect_objects.py`.
3. Run the detector again.
4. Try the detector on a real classroom or table image.
5. Compare beginner mode and YOLO mode.

## 7. Common Errors

### Error: Could not read image

Check that the image path is correct.

```bash
python src/detect_objects.py --image data/sample_objects.png
```

### Error: No module named cv2

Install requirements again:

```bash
pip install -r requirements.txt
```

### Error: YOLO mode needs the ultralytics package

Install YOLO package:

```bash
pip install ultralytics
```

## 8. Viva Questions

1. What is object detection?
2. What is a bounding box?
3. What is a confidence score?
4. How is object detection different from classification?
5. Where is object detection used in real life?
6. Why do deep neural networks need training data?
7. What is YOLO?
8. What are the limitations of the beginner color detector?
