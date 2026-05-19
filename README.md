# Smart Object Detector

Student-friendly artificial intelligence project by **KKRGENAI Innovations**.

This project teaches object detection step by step. Students can run the beginner version without downloading a large model, then upgrade to a deep neural network detector when they are ready.

## Project Idea

Object detection means finding objects in an image and drawing a box around each object. It is used in robots, security cameras, self-driving cars, virtual reality, augmented reality, and smart mobile apps.

In this project, students will:

1. Create a sample image with simple objects.
2. Detect objects in the image.
3. Draw bounding boxes and labels.
4. Save output images and detection reports.
5. Learn how the same workflow can be upgraded to deep neural networks.

## KKRGENAI Innovations

KKRGENAI Innovations provides AI training, AI solutions, software development, app and web development, cloud management, data analytics, and proof-of-concept support for real-world AI applications.

- Website: https://kkrgenaiinnovations.com/
- Email: info@kkrgenaiinnovations.com
- WhatsApp: +1 470-861-6312
- X: https://x.com/kkr_genai_
- Facebook: https://www.facebook.com/kkrgenaiinnovations
- Instagram: https://www.instagram.com/kkrgenaiinnovations/
- LinkedIn: https://www.linkedin.com/company/kkr-genai-innovations/about/

## Folder Structure

```text
smart-object-detector/
├── data/
│   └── README.md
├── docs/
│   ├── PROJECT_REPORT.md
│   └── STUDENT_GUIDE.md
├── outputs/
│   └── example_detection_results.txt
├── src/
│   ├── brand.py
│   ├── create_sample_image.py
│   └── detect_objects.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.9 or newer
- Basic command line knowledge
- Internet only for installing packages

## Step 1: Create a Virtual Environment

### Windows PowerShell

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Step 2: Install Packages

```bash
pip install -r requirements.txt
```

## Step 3: Create a Sample Image

```bash
python src/create_sample_image.py
```

This creates:

```text
data/sample_objects.png
```

## Step 4: Run the Beginner Object Detector

```bash
python src/detect_objects.py --image data/sample_objects.png
```

This creates:

```text
outputs/detected_objects.png
outputs/detection_results.txt
```

## Step 5: Try Your Own Image

Copy any image into the `data` folder and run:

```bash
python src/detect_objects.py --image data/your_image_name.jpg
```

## Example Output

Terminal output will look similar to this:

```text
KKRGENAI Smart Object Detector
Input image: data/sample_objects.png
Mode: color

Detected objects:
1. red ball | confidence: 0.98 | box: x=81, y=131, w=119, h=119
2. blue box | confidence: 0.96 | box: x=280, y=95, w=151, h=121
3. green bottle | confidence: 0.95 | box: x=520, y=55, w=91, h=231
4. yellow cone | confidence: 0.94 | box: x=670, y=110, w=146, h=201

Saved image: outputs/detected_objects.png
Saved report: outputs/detection_results.txt
```

## Optional Deep Learning Mode

The beginner detector is designed for easy classroom execution. To explore deep neural networks, install Ultralytics YOLO:

```bash
pip install ultralytics
python src/detect_objects.py --mode yolo --image data/sample_objects.png
```

The first YOLO run may download model weights. This requires internet access.

## Student Learning Outcomes

After completing this project, students should understand:

- What object detection means.
- Difference between image classification and object detection.
- What bounding boxes are.
- Why confidence scores are useful.
- How AI projects are organized.
- How a beginner detector can be upgraded to a deep neural network.

## GitHub Setup

Use these commands after creating your own GitHub repository:

```bash
git init
git config user.name "KKRGENAI"
git config user.email "info@kkrgenaiinnovations.com"
git add .
git commit -m "Create smart object detector project"
git branch -M main
git remote add origin YOUR_PUBLIC_REPOSITORY_URL
git push -u origin main
```

## License

This project is released under the MIT License for learning and educational use.
