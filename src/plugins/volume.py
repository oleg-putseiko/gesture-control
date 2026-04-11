"""
Name: Volume Control
Description: Adjusts the system audio volume.

Detailed Plugin API description can be found in src/plugins/README.md
"""

import subprocess

from utils.system import OS

if OS == 'Windows':
    from ctypes import POINTER, cast

    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

MANIFEST = {
    'name': 'Volume Control',
    'description': 'Adjusts the system audio volume.',
    'enabled': True,
    'cooldown': 0,
    'conditions': [
        {
            'left_hand': {'posture': 'FIST'},
            'right_hand': {'posture': 'L_SHAPE'},
        }
    ],
}


def execute(hands, context, settings, frame):
    right_state = hands['right']['state']
    raw_dist = right_state['thumb_distances'].get('INDEX', 0)
    hand_size = right_state['hand_size']

    if hand_size > 0:
        norm_dist = raw_dist / hand_size
        vol_percent = int(((norm_dist - 0.15) / (0.80 - 0.15)) * 100)
        vol_percent = max(0, min(100, vol_percent))

        if abs(vol_percent - context.get('last_volume', 50)) >= 3:
            if OS == 'Darwin':
                subprocess.Popen(['osascript', '-e', f'set volume output volume {vol_percent}'])

            elif OS == 'Linux':
                subprocess.Popen(['pactl', 'set-sink-volume', '@DEFAULT_SINK@', f'{vol_percent}%'])

            elif OS == 'Windows':
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))

                scalar_volume = vol_percent / 100.0
                volume.SetMasterVolumeLevelScalar(scalar_volume, None)

            context['last_volume'] = vol_percent
