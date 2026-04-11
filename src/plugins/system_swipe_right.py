"""
Name: System Swipe Right
Description: Triggers a rightward system action.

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
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 124 using control down'])
    elif OS == 'Windows':
        pyautogui.hotkey('win', 'ctrl', 'right')
    elif OS == 'Linux':
        pyautogui.hotkey('ctrl', 'alt', 'right')
