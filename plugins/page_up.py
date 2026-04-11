"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

import pyautogui

MANIFEST = {
    'name': 'Page Up',
    'description': 'Presses the Page Up key.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'forbidden_posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_DOWN'},
        },
        {
            'left_hand': {'posture': 'SWIPE_DOWN'},
            'right_hand': {'forbidden_posture': 'FIST'},
        },
    ],
}


def execute(hands, context, settings, frame):
    if context['os'] == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 116'])
    else:
        pyautogui.press('pageup')
