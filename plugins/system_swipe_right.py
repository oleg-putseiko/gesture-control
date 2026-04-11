"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

import pyautogui

MANIFEST = {
    'name': 'System Swipe Right',
    'description': 'Triggers a leftward system action.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'forbidden_posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_RIGHT'},
        }
    ],
}


def execute(hands, context, settings, frame):
    os = context['os']

    if os == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 123 using control down'])
    elif os == 'Windows':
        pyautogui.hotkey('win', 'ctrl', 'left')
    elif os == 'Linux':
        pyautogui.hotkey('ctrl', 'alt', 'left')
