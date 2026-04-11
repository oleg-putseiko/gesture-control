---
to: plugins/<%= filename.replace(/\.py$/, '') %>.py
---
"""
Detailed Plugin API description can be found in plugins/README.md
"""

MANIFEST = {
    'name': '<%= plugin_name || "Unnamed Gesture" %>',
    'description': '<%= description || "No description provided." %>',
    'enabled': True,
    # 'cooldown': 0.8, # Optional. Uncomment to override the global timer. Set to 0 to trigger every frame.
    'conditions': [
        # TODO: Add gesture conditions here. For example:
        # {
        #     'left_hand': {'posture': 'FIST'},
        #     'right_hand': {'posture': 'SWIPE_RIGHT'}
        # }
    ],
}


# def init(context):
#     """
#     Optional hook. Called exactly once when the plugin is loaded.
#     Use this for heavy imports or initializing external APIs (e.g., audio drivers).
#     """
#     pass


def execute(hands, context, settings, frame):
    # TODO: Add gesture execution logic here
    pass
