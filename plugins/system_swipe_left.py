"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

import pyautogui

MANIFEST = {
    'name': 'System Swipe Left',
    'description': 'Triggers a rightward system action.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'forbidden_posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_LEFT'},
        }
    ],
}


def execute(hands, context, settings, frame):
    os = context['os']

    if os == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 124 using control down'])
    elif os == 'Windows':
        pyautogui.hotkey('win', 'ctrl', 'right')
    elif os == 'Linux':
        pyautogui.hotkey('ctrl', 'alt', 'right')
