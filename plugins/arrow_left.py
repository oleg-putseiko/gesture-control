"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

import pyautogui

MANIFEST = {
    'name': 'Arrow Left',
    'description': 'Presses the left arrow key.',
    'enabled': True,
    'conditions': [
        {
            'left_hand': {'forbidden_posture': 'FIST'},
            'right_hand': {'posture': 'SWIPE_RIGHT'},
        },
        {
            'left_hand': {'posture': 'SWIPE_RIGHT'},
            'right_hand': {'forbidden_posture': 'FIST'},
        },
    ],
}


def execute(hands, context, settings, frame):
    os = context['os']

    # Нажатие обычной левой стрелки
    if os == 'Darwin':
        subprocess.run(['osascript', '-e', 'tell application "System Events" to key code 123'])
    else:
        pyautogui.press('left')
