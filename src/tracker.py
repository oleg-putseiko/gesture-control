import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from detector import HandStateDetector
from renderer import HandRenderer
from utils.env import Env

MODEL_PATH = Env.str('LANDMARKER_MODEL_PATH', 'models/hand_landmarker.task')


class HandTracker:
    def __init__(self, camera_index=0, model_path=MODEL_PATH):
        self.cap = cv2.VideoCapture(camera_index)

        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=2,
            min_hand_detection_confidence=0.7,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6,
        )
        self.mp_detector = vision.HandLandmarker.create_from_options(options)

        self.renderer = HandRenderer()
        self.state_detector = HandStateDetector()

        self.missing_frames = {'left': 0, 'right': 0}

    def process_next_frame(self):
        success, image = self.cap.read()
        if not success:
            return None, []

        image = cv2.flip(image, 1)
        h, w, _ = image.shape
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)

        detection_result = self.mp_detector.detect(mp_image)

        detected_hands_states = []
        detected_sides = []

        if detection_result.hand_landmarks:
            for idx, landmarks in enumerate(detection_result.hand_landmarks):
                self.renderer.draw_landmarks(image, landmarks)

                mp_side = detection_result.handedness[idx][0].category_name
                hand_side = 'right' if mp_side == 'Left' else 'left'
                detected_sides.append(hand_side)

                self.missing_frames[hand_side] = 0

                wrist = landmarks[0]

                hand_size = self.state_detector.get_distance(wrist, landmarks[9], w, h)
                distances, pinches = self.state_detector.detect_thumb_distances(landmarks, hand_size, w, h)

                state = {
                    'side': hand_side,
                    'extended_fingers': self.state_detector.detect_extended_fingers(landmarks, wrist),
                    'pinched_with_thumb': pinches,
                    'joined_fingers': [],
                    'direction': self.state_detector.detect_direction(landmarks, wrist),
                    'facing': self.state_detector.detect_facing(landmarks),
                    'movement': self.state_detector.detect_movement(landmarks, hand_side, hand_size),
                    'thumb_distances': distances,
                    'hand_size': hand_size,
                    'landmarks': landmarks,
                }

                state['joined_fingers'] = self.state_detector.detect_joined_fingers(
                    landmarks,
                    state['extended_fingers'],
                    state['pinched_with_thumb'],
                    hand_size,
                    w,
                    h,
                )

                detected_hands_states.append(state)

                self.renderer.draw_wrist_name(image, wrist, hand_side, w, h)

        for side in ['left', 'right']:
            if side not in detected_sides:
                self.missing_frames[side] += 1
                if self.missing_frames[side] > 5:
                    self.state_detector.clear_history(side)

        self.renderer.draw_spatial_logs(image, detected_hands_states, w, h)

        return image, detected_hands_states

    def release(self):
        self.cap.release()
