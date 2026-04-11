"""
Name: Media Next
Description: Skips to the next media.

Detailed Plugin API description can be found in src/plugins/README.md
"""

import subprocess

from utils.system import OS

if OS != 'Linux':
    from pynput.keyboard import Controller, Key

    keyboard = Controller()

MANIFEST = {
    'name': 'Media Next',
    'description': 'Skips to the next media.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_RIGHT'},
        },
        {
            'left_hand': {'posture': 'SWIPE_RIGHT'},
            'right_hand': {'posture': 'FIST'},
        },
    ],
}


def execute(hands, context, settings, frame):
    if OS == 'Linux':
        try:
            subprocess.run(['playerctl', 'next'], check=False)
        except FileNotFoundError:
            print('Error: playerctl is not installed. Please install it to enable media controls.')
    else:
        keyboard.tap(Key.media_next)
