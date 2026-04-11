import cv2
from dotenv import load_dotenv

from plugin_registry import PluginRegistry
from tracker import HandTracker
from utils.env import Env
from utils.logger import Logger
from utils.posture import Posture
from utils.system import OS

load_dotenv()

WINDOW_NAME = Env.str('WINDOW_NAME', 'Gesture Control')
WINDOW_SCALE = Env.float('WINDOW_SCALE', 0.5)

HAND_SIDES = ['left', 'right']
DEFAULT_COOLDOWN = Env.float('DEFAULT_COOLDOWN_TIME', 0.8)


def main():

    context = {
        'last_volume': 0,
        'os': OS,
        'logger': Logger,
    }

    tracker = HandTracker()
    registry = PluginRegistry(context=context, default_cooldown=DEFAULT_COOLDOWN)

    hands = {
        'left': {
            'state': None,
            'posture': None,
            'last_posture': None,
            'last_action_time': 0,
        },
        'right': {
            'state': None,
            'posture': None,
            'last_posture': None,
            'last_action_time': 0,
        },
    }

    cv2.namedWindow(WINDOW_NAME)
    cv2.setWindowProperty(WINDOW_NAME, cv2.WND_PROP_TOPMOST, 1)

    while True:
        frame, states = tracker.process_next_frame()

        if frame is None:
            break

        for side in HAND_SIDES:
            hands[side]['state'] = None
            hands[side]['posture'] = None

        for state in states:
            side = state['side']
            hands[side]['state'] = state
            hands[side]['posture'] = Posture.detect(state)

        registry.execute(hands, context, frame)

        for side in HAND_SIDES:
            posture = hands[side]['posture']
            if posture is not None:
                hands[side]['last_posture'] = posture

        scaled_frame = cv2.resize(frame, (0, 0), fx=WINDOW_SCALE, fy=WINDOW_SCALE)
        cv2.imshow(WINDOW_NAME, scaled_frame)

        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

    tracker.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
