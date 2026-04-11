"""
Name: System Swipe Up
Description: Triggers a downward system action.

Detailed Plugin API description can be found in src/plugins/README.md
"""

import subprocess

import pyautogui

from utils.system import OS

MANIFEST = {
    'name': 'System Swipe Up',
    'description': 'Triggers a downward system action.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'forbidden_posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_UP'},
        },
        {
            'left_hand': {'posture': 'SWIPE_UP'},
            'right_hand': {'forbidden_posture': 'FIST'},
        },
    ],
}


def execute(hands, context, settings, frame):
    if OS == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 121'])
    else:
        pyautogui.press('pagedown')
