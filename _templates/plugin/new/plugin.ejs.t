---
to: src/plugins/<%= filename.replace(/\.py$/, '') %>.py
---
"""
Name: <%= plugin_name || 'Unnamed Gesture' %>
Description: <%= description || 'No description provided.' %>

Detailed Plugin API description can be found in src/plugins/README.md
"""

CONDITIONS = [
    # TODO: Describe gesture conditions. For example:
    # {'left_hand': {'posture': 'FIST'}, 'right_hand': {'posture': 'SWIPE_RIGHT'}}
]

# Uncomment and modify if an individual cooldown is needed (0 for continuous actions)
# COOLDOWN = 0.8


def execute(hands, context, settings, frame):
    # TODO: Add gesture execution logic here
    pass
