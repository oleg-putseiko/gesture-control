"""
Name: ASCII Box
Description: Projects a desaturated ASCII filter with a dynamic bloom effect inside the resulting polygon.

Detailed Plugin API description can be found in src/plugins/README.md
"""

import cv2
import numpy as np

MANIFEST = {
    'name': 'ASCII Box',
    'description': 'Projects a desaturated ASCII filter with a dynamic bloom effect inside the resulting polygon.',
    'enabled': True,
    'cooldown': 0,
    'conditions': [
        {
            'left_hand': {'posture': 'L_SHAPE'},
            'right_hand': {'posture': 'L_SHAPE'},
        },
    ],
}

BLOCK_SIZE = 24
BLOOM_THRESHOLD = 255
BLOOM_STRENGTH = 1.2
SATURATION = 0.9
ASCII_CHARS = '1)jtvcxzY?[]{}NUEHQ'
CHAR_BRIGHTNESS_MIN = 160


def execute(hands, context, settings, frame):
    h_frame, w_frame, _ = frame.shape

    left_lms = hands['left']['state']['landmarks']
    right_lms = hands['right']['state']['landmarks']

    filter_vertices = [
        (left_lms[8].x, left_lms[8].y),
        (left_lms[4].x, left_lms[4].y),
        (right_lms[4].x, right_lms[4].y),
        (right_lms[8].x, right_lms[8].y),
    ]

    pixel_points = [(int(x * w_frame), int(y * h_frame)) for x, y in filter_vertices]
    pts = np.array(pixel_points, dtype=np.int32)

    hull = cv2.convexHull(pts)

    x, y, w, h = cv2.boundingRect(hull)
    x, y = max(0, x), max(0, y)
    w = min(w, w_frame - x)
    h = min(h, h_frame - y)

    if w < BLOCK_SIZE or h < BLOCK_SIZE:
        return

    roi = frame[y : y + h, x : x + w]

    hsv_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv_roi[:, :, 1] *= SATURATION
    hsv_roi[:, :, 1] = np.clip(hsv_roi[:, :, 1], 0, 255)
    muted_roi = cv2.cvtColor(hsv_roi.astype(np.uint8), cv2.COLOR_HSV2BGR)

    gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

    _, bright_mask = cv2.threshold(gray_roi, BLOOM_THRESHOLD, 255, cv2.THRESH_BINARY)
    bright_spots = cv2.bitwise_and(muted_roi, muted_roi, mask=bright_mask)

    k_size = int(25 * BLOOM_STRENGTH)
    k_size = k_size + 1 if k_size % 2 == 0 else k_size
    k_size = max(3, k_size)

    glow = cv2.GaussianBlur(bright_spots, (k_size, k_size), 0)

    glow_weight = max(0.5, BLOOM_STRENGTH * 0.8)
    glowing_roi = cv2.addWeighted(muted_roi, 1.0, glow, glow_weight, 0)

    text_canvas = np.zeros_like(roi)
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = BLOCK_SIZE / 25.0

    for i in range(0, h, BLOCK_SIZE):
        for j in range(0, w, BLOCK_SIZE):
            center_y = min(i + BLOCK_SIZE // 2, h - 1)
            center_x = min(j + BLOCK_SIZE // 2, w - 1)
            intensity = gray_roi[center_y, center_x]

            if intensity > CHAR_BRIGHTNESS_MIN:
                char_idx = int((intensity / 256.0) * len(ASCII_CHARS))
                char = ASCII_CHARS[min(char_idx, len(ASCII_CHARS) - 1)]

                color = (255, 240, 220) if intensity > 180 else (200, 180, 150)

                text_x = j
                text_y = i + int(BLOCK_SIZE * 0.8)
                cv2.putText(text_canvas, char, (text_x, text_y), font, font_scale, color, 1, cv2.LINE_AA)

    final_roi = cv2.addWeighted(glowing_roi, 1.0, text_canvas, 1.0, 0)

    mask = np.zeros((h_frame, w_frame), dtype=np.uint8)
    cv2.fillConvexPoly(mask, hull, 255)

    roi_mask = mask[y : y + h, x : x + w]

    np.copyto(frame[y : y + h, x : x + w], final_roi, where=(roi_mask[:, :, None] == 255))

    cv2.polylines(frame, [hull], isClosed=True, color=(255, 255, 255), thickness=1, lineType=cv2.LINE_AA)
