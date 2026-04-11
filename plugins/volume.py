"""
Detailed Plugin API description can be found in plugins/README.md
"""

import subprocess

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

windows_volume = None


def init(context):
    global windows_volume

    if context['os'] == 'Windows':
        from ctypes import POINTER, cast

        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        windows_volume = cast(interface, POINTER(IAudioEndpointVolume))


def execute(hands, context, settings, frame):
    os = context['os']

    right_state = hands['right']['state']
    raw_dist = right_state['thumb_distances'].get('INDEX', 0)
    hand_size = right_state['hand_size']

    if hand_size > 0:
        norm_dist = raw_dist / hand_size
        vol_percent = int(((norm_dist - 0.15) / (0.80 - 0.15)) * 100)
        vol_percent = max(0, min(100, vol_percent))

        if abs(vol_percent - context.get('last_volume', 50)) >= 3:
            if os == 'Darwin':
                subprocess.Popen(['osascript', '-e', f'set volume output volume {vol_percent}'])

            elif os == 'Linux':
                subprocess.Popen(['pactl', 'set-sink-volume', '@DEFAULT_SINK@', f'{vol_percent}%'])

            elif os == 'Windows' and windows_volume is not None:
                scalar_volume = vol_percent / 100.0
                windows_volume.SetMasterVolumeLevelScalar(scalar_volume, None)

            context['last_volume'] = vol_percent
