import collections
import math

from utils.landmark import HandLandmark

FINGER_NAMES = ['THUMB', 'INDEX', 'MIDDLE', 'RING', 'PINKY']

PIPS = HandLandmark.PIPS.value
TIPS = HandLandmark.TIPS.value


class HandStateDetector:
    def __init__(self):
        self.history = {
            'left': collections.deque(maxlen=10),
            'right': collections.deque(maxlen=10),
        }

    def get_distance(self, p1, p2, w=1, h=1):
        return math.hypot((p2.x - p1.x) * w, (p2.y - p1.y) * h)

    def detect_direction(self, landmarks, wrist):
        dx = landmarks[9].x - wrist.x
        dy = landmarks[9].y - wrist.y
        if abs(dy) > abs(dx):
            return 'UP' if dy < 0 else 'DOWN'
        else:
            return 'RIGHT' if dx > 0 else 'LEFT'

    def detect_facing(self, landmarks):
        z_diff = landmarks[5].z - landmarks[17].z
        return 'PROFILE' if abs(z_diff) > 0.05 else 'PALM'

    def detect_joined_fingers(self, landmarks, extended_fingers, pinched_with_thumb, hand_size, w, h):
        joined_groups = []
        current_group = []

        for i in range(1, 4):
            finger1, finger2 = FINGER_NAMES[i], FINGER_NAMES[i + 1]

            if (
                finger1 in extended_fingers
                and finger2 in extended_fingers
                and finger1 not in pinched_with_thumb
                and finger2 not in pinched_with_thumb
            ):
                dist_tips = self.get_distance(landmarks[TIPS[i]], landmarks[TIPS[i + 1]], w, h)
                dist_pips = self.get_distance(landmarks[PIPS[i]], landmarks[PIPS[i + 1]], w, h)

                threshold = hand_size * 0.30 if i == 3 else hand_size * 0.25

                if min(dist_tips, dist_pips) < threshold:
                    if not current_group:
                        current_group.append(finger1)
                    current_group.append(finger2)
                else:
                    if current_group:
                        joined_groups.append(current_group)
                        current_group = []
            else:
                if current_group:
                    joined_groups.append(current_group)
                    current_group = []

        if current_group:
            joined_groups.append(current_group)

        return [list(dict.fromkeys(g)) for g in joined_groups]

    def detect_extended_fingers(self, landmarks, wrist):
        extended_fingers = []

        for i in range(1, 5):
            if self.get_distance(landmarks[TIPS[i]], wrist) > self.get_distance(landmarks[PIPS[i]], wrist):
                extended_fingers.append(FINGER_NAMES[i])

        if self.get_distance(landmarks[4], landmarks[17]) > self.get_distance(landmarks[3], landmarks[17]):
            extended_fingers.insert(0, 'THUMB')

        return extended_fingers

    def detect_movement(self, landmarks, hand_side, hand_size):
        hist = self.history[hand_side]

        track_point = landmarks[9]
        hist.append((track_point.x, track_point.y, hand_size))

        if len(hist) >= 8:
            hist_list = list(hist)
            y_hist = [h[1] for h in hist_list]
            x_hist = [h[0] for h in hist_list]
            size_hist = [h[2] for h in hist_list]

            recent_dy = y_hist[-1] - y_hist[-3]
            recent_dx = x_hist[-1] - x_hist[-3]

            swipe_dy = y_hist[-3] - y_hist[-8]
            swipe_dx = x_hist[-3] - x_hist[-8]

            size_ratio = size_hist[-1] / size_hist[0] if size_hist[0] > 0 else 1.0

            SWIPE_THRESH_X = 0.05
            TILT_THRESH_Y = 0.035
            STABLE_THRESH = 0.015

            FORWARD_THRESH = 1.20
            BACKWARD_THRESH = 0.80

            if swipe_dy > TILT_THRESH_Y and abs(recent_dy) < STABLE_THRESH:
                return 'DOWN'
            elif swipe_dy < -TILT_THRESH_Y and abs(recent_dy) < STABLE_THRESH:
                return 'UP'

            elif swipe_dx > SWIPE_THRESH_X and abs(recent_dx) < STABLE_THRESH:
                return 'RIGHT'
            elif swipe_dx < -SWIPE_THRESH_X and abs(recent_dx) < STABLE_THRESH:
                return 'LEFT'

            elif size_ratio > FORWARD_THRESH:
                return 'FORWARD'
            elif size_ratio < BACKWARD_THRESH:
                return 'BACKWARD'

        return 'STATIC'

    def detect_thumb_distances(self, landmarks, hand_size, w, h):
        thumb_distances = {}
        pinched_with_thumb = []

        for i in range(1, 5):
            dist = self.get_distance(landmarks[4], landmarks[TIPS[i]], w, h)
            thumb_distances[FINGER_NAMES[i]] = dist

            if dist < (hand_size * 0.25):
                pinched_with_thumb.append(FINGER_NAMES[i])

        return thumb_distances, pinched_with_thumb

    def clear_history(self, hand_side):
        self.history[hand_side].clear()
