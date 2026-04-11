"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

import pyautogui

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
    if context['os'] == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 116'])
    else:
        pyautogui.press('pageup')
