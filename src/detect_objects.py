import argparse
from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np

from brand import EMAIL, PROJECT_NAME, WEBSITE


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "outputs"


@dataclass
class Detection:
    label: str
    confidence: float
    x: int
    y: int
    width: int
    height: int


COLOR_RANGES = [
    {
        "label": "red ball",
        "ranges": [((0, 80, 80), (10, 255, 255)), ((170, 80, 80), (180, 255, 255))],
        "confidence": 0.98,
    },
    {
        "label": "blue box",
        "ranges": [((95, 70, 70), (130, 255, 255))],
        "confidence": 0.96,
    },
    {
        "label": "green bottle",
        "ranges": [((40, 55, 55), (85, 255, 255))],
        "confidence": 0.95,
    },
    {
        "label": "yellow cone",
        "ranges": [((20, 70, 70), (38, 255, 255))],
        "confidence": 0.94,
    },
]


def detect_by_color(image):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    detections = []

    for item in COLOR_RANGES:
        mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
        for lower, upper in item["ranges"]:
            mask = cv2.bitwise_or(
                mask,
                cv2.inRange(hsv, np.array(lower, dtype=np.uint8), np.array(upper, dtype=np.uint8)),
            )

        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            continue

        contour = max(contours, key=cv2.contourArea)
        if cv2.contourArea(contour) < 800:
            continue

        x, y, width, height = cv2.boundingRect(contour)
        detections.append(
            Detection(
                label=item["label"],
                confidence=item["confidence"],
                x=x,
                y=y,
                width=width,
                height=height,
            )
        )

    return detections


def detect_with_yolo(image_path):
    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise SystemExit(
            "YOLO mode needs the ultralytics package. Install it with: pip install ultralytics"
        ) from exc

    model = YOLO("yolov8n.pt")
    results = model(str(image_path), verbose=False)
    detections = []

    for result in results:
        names = result.names
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())
            detections.append(
                Detection(
                    label=names[class_id],
                    confidence=confidence,
                    x=x1,
                    y=y1,
                    width=x2 - x1,
                    height=y2 - y1,
                )
            )

    return detections


def draw_detections(image, detections):
    output = image.copy()

    for detection in detections:
        top_left = (detection.x, detection.y)
        bottom_right = (detection.x + detection.width, detection.y + detection.height)
        cv2.rectangle(output, top_left, bottom_right, (30, 140, 255), 3)

        label = f"{detection.label} {detection.confidence:.2f}"
        label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        label_y = max(detection.y - 10, label_size[1] + 10)
        cv2.rectangle(
            output,
            (detection.x, label_y - label_size[1] - 8),
            (detection.x + label_size[0] + 10, label_y + 5),
            (30, 140, 255),
            -1,
        )
        cv2.putText(
            output,
            label,
            (detection.x + 5, label_y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
            cv2.LINE_AA,
        )

    cv2.putText(
        output,
        PROJECT_NAME,
        (20, output.shape[0] - 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (20, 45, 75),
        2,
        cv2.LINE_AA,
    )
    return output


def build_report(image_path, mode, detections, output_image_path, report_path):
    lines = [
        PROJECT_NAME,
        f"Input image: {image_path}",
        f"Mode: {mode}",
        "",
        "Detected objects:",
    ]

    if detections:
        for index, detection in enumerate(detections, start=1):
            lines.append(
                f"{index}. {detection.label} | confidence: {detection.confidence:.2f} | "
                f"box: x={detection.x}, y={detection.y}, w={detection.width}, h={detection.height}"
            )
    else:
        lines.append("No objects detected. Try a clearer image or use the generated sample image.")

    lines.extend(
        [
            "",
            f"Saved image: {output_image_path}",
            f"Saved report: {report_path}",
            "",
            f"Learn more: {WEBSITE}",
            f"Contact: {EMAIL}",
        ]
    )
    return "\n".join(lines)


def parse_args():
    parser = argparse.ArgumentParser(description="Detect objects and draw bounding boxes.")
    parser.add_argument("--image", required=True, help="Path to the input image.")
    parser.add_argument(
        "--mode",
        choices=["color", "yolo"],
        default="color",
        help="Detection mode. Use color for beginner offline mode, yolo for deep learning mode.",
    )
    parser.add_argument("--output", default="outputs/detected_objects.png", help="Output image path.")
    parser.add_argument("--report", default="outputs/detection_results.txt", help="Output report path.")
    return parser.parse_args()


def main():
    args = parse_args()
    image_path = Path(args.image)
    output_image_path = Path(args.output)
    report_path = Path(args.report)

    image = cv2.imread(str(image_path))
    if image is None:
        raise SystemExit(f"Could not read image: {image_path}")

    if args.mode == "yolo":
        detections = detect_with_yolo(image_path)
    else:
        detections = detect_by_color(image)

    output_image_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    output_image = draw_detections(image, detections)
    cv2.imwrite(str(output_image_path), output_image)

    report = build_report(image_path, args.mode, detections, output_image_path, report_path)
    report_path.write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
