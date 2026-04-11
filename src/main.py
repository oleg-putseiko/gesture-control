import importlib.util
import os
import time

import cv2
from dotenv import load_dotenv

from tracker import HandTracker
from utils.env import Env

load_dotenv()

WINDOW_NAME = Env.str('WINDOW_NAME', 'Gesture Control')
WINDOW_SCALE = Env.float('WINDOW_SCALE', 0.5)

HAND_SIDES = ['left', 'right']
DEFAULT_COOLDOWN = Env.float('DEFAULT_COOLDOWN_TIME', 0.8)


def get_posture(state):
    ext = state['extended_fingers']
    pinch = state['pinched_with_thumb']
    mov = state['movement']

    if len(ext) == 0:
        return 'FIST'

    if len(ext) == 2 and 'THUMB' in ext and 'INDEX' in ext:
        return 'L_SHAPE'

    if len(ext) >= 3 and not pinch:
        if mov == 'LEFT':
            return 'SWIPE_LEFT'
        elif mov == 'RIGHT':
            return 'SWIPE_RIGHT'
        elif mov == 'UP':
            return 'SWIPE_UP'
        elif mov == 'DOWN':
            return 'SWIPE_DOWN'
        elif len(ext) >= 4:
            return 'PALM'

    return None


def load_plugins(dirname='src/plugins'):
    plugins = []

    if not os.path.exists(dirname):
        os.makedirs(dirname)
        return plugins

    for filename in os.listdir(dirname):
        if filename.endswith('.py') and not filename.startswith('__'):
            filepath = os.path.join(dirname, filename)
            spec = importlib.util.spec_from_file_location(filename[:-3], filepath)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            if hasattr(module, 'MANIFEST') and hasattr(module, 'execute'):
                manifest = module.MANIFEST

                if not manifest.get('enabled', True):
                    continue

                conditions = manifest.get('conditions', [])
                if not conditions or not isinstance(conditions, list) or len(conditions) == 0:
                    continue

                plugin = {
                    'name': filename,
                    'conditions': conditions,
                    'cooldown': manifest.get('cooldown', DEFAULT_COOLDOWN),
                    'execute': module.execute,
                }
                plugins.append(plugin)

    print(f'Found plugins: {len(plugins)}')
    return plugins


def match_condition(condition, hands):
    for side_hand_key, cond in condition.items():
        side = side_hand_key.replace('_hand', '')
        hand = hands[side]

        if not hand['state']:
            if 'posture' in cond or 'last_posture' in cond:
                return False
            continue

        if 'posture' in cond and cond['posture'] != hand['posture']:
            return False

        if 'last_posture' in cond and cond['last_posture'] != hand['last_posture']:
            return False

        if 'forbidden_posture' in cond and cond['forbidden_posture'] == hand['posture']:
            return False

    return True


def execute_action(hands, context, settings, frame):
    current_time = time.time()
    matched_plugins = []
    sides_to_cooldown = set()

    for plugin in settings['plugins']:
        cooldown = plugin['cooldown']
        should_cooldown = cooldown is not None and cooldown > 0

        for condition in plugin['conditions']:
            active_sides = []

            for side_hand_key, cond in condition.items():
                if 'posture' in cond or 'last_posture' in cond:
                    active_sides.append(side_hand_key.replace('_hand', ''))

            if not active_sides:
                continue

            are_sides_cooled_down = True
            if should_cooldown:
                for side in active_sides:
                    if current_time - hands[side]['last_action_time'] <= cooldown:
                        are_sides_cooled_down = False
                        break

            if are_sides_cooled_down and match_condition(condition, hands):
                matched_plugins.append(plugin)

                if should_cooldown:
                    sides_to_cooldown.update(active_sides)

                break

    for plugin in matched_plugins:
        if cooldown is not None and cooldown > 0:
            print(f'>> [EXECUTE] {plugin["name"]}')

        plugin['execute'](hands, context, settings, frame)

    for side in sides_to_cooldown:
        hands[side]['last_action_time'] = current_time


def main():
    tracker = HandTracker()

    settings = {
        'cooldown': DEFAULT_COOLDOWN,
        'plugins': load_plugins(),
    }

    context = {
        'last_volume': 0,
    }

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
            hands[side]['posture'] = get_posture(state)

        execute_action(hands, context, settings, frame)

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
