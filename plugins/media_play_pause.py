"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

MANIFEST = {
    'name': 'Media Play/Pause',
    'description': 'Toggles media playback between play and pause.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'posture': 'FIST'},
            'right_hand': {'posture': 'FIST', 'last_posture': 'PALM'},
        }
    ],
}

keyboard = None
Key = None


def init(context):
    global keyboard, Key
    if context['os'] != 'Linux':
        from pynput.keyboard import Controller
        from pynput.keyboard import Key as PynputKey

        keyboard = Controller()
        Key = PynputKey


def execute(hands, context, settings, frame):
    os = context['os']
    logger = context['logger']

    if os == 'Linux':
        try:
            subprocess.run(['playerctl', 'play-pause'], check=False)
        except FileNotFoundError:
            logger.error("'playerctl' is not installed. Please install it to enable media controls.")
    else:
        keyboard.tap(Key.media_play_pause)
