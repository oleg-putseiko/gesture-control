"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

import pyautogui

MANIFEST = {
    'name': 'Arrow Right',
    'description': 'Presses the right arrow key.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'forbidden_posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_LEFT'},
        },
        {
            'left_hand': {'posture': 'SWIPE_LEFT'},
            'right_hand': {'forbidden_posture': 'FIST'},
        },
    ],
}


def execute(hands, context, settings, frame):
    os = context['os']

    if os == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 124'])
    else:
        pyautogui.press('right')
