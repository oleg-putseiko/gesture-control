"""
Name: Media Previous
Description: Returns to the previous media.

Detailed Plugin API description can be found in src/plugins/README.md
"""

import subprocess

from utils.system import OS

if OS != 'Linux':
    from pynput.keyboard import Controller, Key

    keyboard = Controller()

MANIFEST = {
    'name': 'Media Previous',
    'description': 'Returns to the previous media.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_LEFT'},
        }
    ],
}


def execute(hands, context, settings, frame):
    if OS == 'Linux':
        try:
            subprocess.run(['playerctl', 'previous'], check=False)
        except FileNotFoundError:
            print('Error: playerctl is not installed. Please install it to enable media controls.')
    else:
        keyboard.tap(Key.media_previous)
