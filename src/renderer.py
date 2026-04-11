import cv2

from utils.landmark import HandLandmark

HAND_CONNECTIONS = [
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 4),
    (0, 5),
    (5, 6),
    (6, 7),
    (7, 8),
    (5, 9),
    (9, 10),
    (10, 11),
    (11, 12),
    (9, 13),
    (13, 14),
    (14, 15),
    (15, 16),
    (13, 17),
    (17, 18),
    (18, 19),
    (19, 20),
    (0, 17),
]

TIPS = HandLandmark.TIPS.value


class HandRenderer:
    def draw_landmarks(self, image, landmarks):
        h, w, _ = image.shape
        overlay = image.copy()

        for start_idx, end_idx in HAND_CONNECTIONS:
            start_px = (
                int(landmarks[start_idx].x * w),
                int(landmarks[start_idx].y * h),
            )
            end_px = (int(landmarks[end_idx].x * w), int(landmarks[end_idx].y * h))
            cv2.line(overlay, start_px, end_px, (255, 255, 255), 1)

        thumb_px = (int(landmarks[4].x * w), int(landmarks[4].y * h))
        for tip_idx in TIPS[1:]:
            tip_px = (int(landmarks[tip_idx].x * w), int(landmarks[tip_idx].y * h))
            cv2.line(overlay, thumb_px, tip_px, (255, 255, 255), 1)

        cv2.addWeighted(overlay, 0.4, image, 0.6, 0, image)

        for landmark in landmarks:
            px = (int(landmark.x * w), int(landmark.y * h))
            cv2.circle(image, px, 5, (255, 255, 255), cv2.FILLED)

    def draw_wrist_name(self, image, wrist, hand_side, w, h):
        text_x = int(wrist.x * w) - 20
        text_y = int(wrist.y * h) + 30
        cv2.putText(
            image,
            hand_side,
            (text_x, text_y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2,
            cv2.LINE_AA,
        )

    def draw_spatial_logs(self, image, detected_hands_states, w, h):
        if not detected_hands_states:
            return

        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.6
        color = (255, 255, 255)
        thickness = 2

        margin_x = 16
        margin_y = 16
        box_padding = 12
        line_spacing = 8

        for state in detected_hands_states:
            side = state['side']
            logs = [
                f'Ext: {len(state["extended_fingers"])}',
                f'Join: {state["joined_fingers"]}',
                f'Mov: {state["movement"]} | Dir: {state["direction"]}',
            ]

            total_text_height = 0
            max_text_width = 0

            for text in logs:
                (t_w, t_h), _ = cv2.getTextSize(text, font, font_scale, thickness)
                max_text_width = max(max_text_width, t_w)
                total_text_height += t_h

            total_text_height += line_spacing * (len(logs) - 1)

            if side == 'left':
                start_x = margin_x
            else:
                start_x = w - margin_x - max_text_width - (box_padding * 2)

            end_y = h - margin_y
            start_y = end_y - total_text_height - (box_padding * 2)

            current_y = start_y + box_padding
            for text in logs:
                (t_w, t_h), _ = cv2.getTextSize(text, font, font_scale, thickness)
                current_y += t_h
                cv2.putText(
                    image,
                    text,
                    (int(start_x) + box_padding, int(current_y)),
                    font,
                    font_scale,
                    color,
                    thickness,
                    cv2.LINE_AA,
                )
                current_y += line_spacing
