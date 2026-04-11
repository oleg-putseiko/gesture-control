"""
Detailed Plugin API description can be found in src/plugins/README.md
"""

import subprocess

import pyautogui

from utils.system import OS

MANIFEST = {
    'name': 'System Swipe Right',
    'description': 'Triggers a rightward system action.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'forbidden_posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_RIGHT'},
        }
    ],
}


def execute(hands, context, settings, frame):
    if OS == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 123 using control down'])
    elif OS == 'Windows':
        pyautogui.hotkey('win', 'ctrl', 'left')
    elif OS == 'Linux':
        pyautogui.hotkey('ctrl', 'alt', 'left')
