from pathlib import Path

import cv2
import numpy as np

from brand import COMPANY_NAME, PROJECT_NAME


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_IMAGE = DATA_DIR / "sample_objects.png"


def draw_label(image, text, origin):
    cv2.putText(
        image,
        text,
        origin,
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (40, 40, 40),
        2,
        cv2.LINE_AA,
    )


def create_sample_image():
    DATA_DIR.mkdir(exist_ok=True)

    image = np.full((420, 900, 3), (245, 247, 250), dtype=np.uint8)

    cv2.putText(
        image,
        PROJECT_NAME,
        (35, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (20, 45, 75),
        2,
        cv2.LINE_AA,
    )
    cv2.putText(
        image,
        COMPANY_NAME,
        (35, 78),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.75,
        (75, 75, 75),
        2,
        cv2.LINE_AA,
    )

    cv2.circle(image, (140, 190), 60, (40, 45, 220), -1)
    draw_label(image, "red ball", (93, 285))

    cv2.rectangle(image, (280, 95), (430, 215), (215, 95, 25), -1)
    draw_label(image, "blue box", (304, 250))

    cv2.rectangle(image, (520, 85), (610, 285), (85, 170, 65), -1)
    cv2.rectangle(image, (545, 55), (585, 85), (85, 170, 65), -1)
    draw_label(image, "green bottle", (492, 320))

    cone_points = np.array([[740, 105], [675, 285], [810, 285]], dtype=np.int32)
    cv2.fillPoly(image, [cone_points], (40, 205, 235))
    cv2.rectangle(image, (670, 285), (815, 310), (30, 165, 210), -1)
    draw_label(image, "yellow cone", (690, 345))

    cv2.imwrite(str(OUTPUT_IMAGE), image)
    return OUTPUT_IMAGE


if __name__ == "__main__":
    output_path = create_sample_image()
    print(f"Created sample image: {output_path}")
