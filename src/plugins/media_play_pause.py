"""
Name: Media Play/Pause
Description: Toggles media playback between play and pause.

Detailed Plugin API description can be found in src/plugins/README.md
"""

import subprocess

from utils.system import OS

if OS != 'Linux':
    from pynput.keyboard import Controller, Key

    keyboard = Controller()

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


def execute(hands, context, settings, frame):
    if OS == 'Linux':
        try:
            subprocess.run(['playerctl', 'play-pause'], check=False)
        except FileNotFoundError:
            print('Error: playerctl is not installed. Please install it to enable media controls.')
    else:
        keyboard.tap(Key.media_play_pause)
