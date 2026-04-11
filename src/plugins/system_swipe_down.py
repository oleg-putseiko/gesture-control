"""
Name: System Swipe Down
Description: Triggers an upward system action.

Detailed Plugin API description can be found in src/plugins/README.md
"""

import subprocess

import pyautogui

from utils.system import OS

MANIFEST = {
    'name': 'System Swipe Down',
    'description': 'Triggers an upward system action.',
    'enabled': True,
    'conditions': [
        {
            'left': {'forbidden_posture': 'FIST'},
            'right': {'posture': 'SWIPE_DOWN'},
        },
        {
            'left': {'posture': 'SWIPE_DOWN'},
            'right': {'forbidden_posture': 'FIST'},
        },
    ],
}


def execute(hands, context, settings, frame):
    if OS == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 116'])
    else:
        pyautogui.press('pageup')
