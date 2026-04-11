# Gesture Plugins

This directory contains gesture plugins. The main engine automatically loads all `.py` files from here.

## 📑 Table of Contents

- [🧩 Included Base Plugins](#-included-base-plugins)
- [🛠 CLI Tools](#-cli-tools)
  - [List Active Plugins](#list-active-plugins)
  - [Generate a New Plugin](#generate-a-new-plugin)
- [⚙️ Plugin API](#️-plugin-api)
  - [MANIFEST](#manifest-dict)
  - [init()](#initcontext--optional-hook)
  - [execute()](#executehands-context-settings-frame)

## 🧩 Included Base Plugins

The system comes with a set of pre-configured basic plugins.

| Plugin                | Description                                                                                   | Default Gesture(s)                                                 |
| :-------------------- | :-------------------------------------------------------------------------------------------- | :----------------------------------------------------------------- |
| **ASCII Box**         | Projects a desaturated ASCII filter with a dynamic bloom effect inside the resulting polygon. | Both hands: `L_SHAPE`                                              |
| **Arrow Left**        | Presses the left arrow key.                                                                   | `SWIPE_RIGHT` + Other hand: not `FIST`                             |
| **Arrow Right**       | Presses the right arrow key.                                                                  | `SWIPE_LEFT` + Other hand: not `FIST`                              |
| **Media Next**        | Skips to the next media.                                                                      | `FIST` + Other hand: `SWIPE_LEFT`                                  |
| **Media Play/Pause**  | Toggles media playback between play and pause.                                                | `FIST` + Other hand: from `PALM` to `FIST`                         |
| **Media Previous**    | Returns to the previous media.                                                                | `FIST` + Other hand: `SWIPE_RIGHT`                                 |
| **System Swipe Down** | Triggers an upward system action.                                                             | `SWIPE_DOWN` + Other hand: not `FIST`                              |
| **System Swipe Up**   | Triggers a downward system action.                                                            | `SWIPE_UP` + Other hand: not `FIST`                                |
| **Volume Control**    | Adjusts the system audio volume based on finger distance.                                     | `FIST` + Distance between thumb and index finger on the other hand |

_(Note: Exact gestures are defined in the `conditions` array of each plugin's `MANIFEST` and can be customized)._

---

## 🛠 CLI Tools

We provide utility scripts to manage your plugins easily from the project root.

### List Active Plugins

To see all valid plugins loaded by the system, run:

```bash
npm run plugin:list
```

This bash script parses the `MANIFEST` of all plugins and outputs a clean list with their names and descriptions.

### Generate a New Plugin

To quickly create a new plugin with the correct boilerplate structure, run:

```bash
npm run plugin:new
```

The generator will prompt you for the filename, a human-readable name, and a short description.

---

## ⚙️ Plugin API

Every plugin file must contain a `MANIFEST` dictionary and an `execute()` function. You can also optionally include an `init()` hook.

### `MANIFEST` (dict)

The core configuration of your plugin. It replaces legacy individual variables.

```python
MANIFEST = {

    'name': 'Arrow Left',
    'description': 'Presses the left arrow key.',
    'enabled': True,
    'cooldown': 0.8, # Optional. If omitted, the default timer is used. Set to 0 to trigger every frame.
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
```

#### Conditions Array:

- The `conditions` list acts as a logical **OR** — if at least one dictionary in the list matches, the gesture executes.
- Inside a dictionary, side keys (`'left'`, `'right'`) act as a logical **AND**.
- Available checks: `'posture'`, `'last_posture'`, `'forbidden_posture'`.

### `init(context)` — _Optional Hook_

Called exactly **once** when the plugin is loaded by the `PluginManager`. Use this for heavy imports, initializing external APIs (like audio drivers), or lazy loading to prevent frame drops.

```python
def init(context):
    if context['os'] == 'Windows':
        # Load heavy Windows-specific libraries here
        context['logger'].info("Plugin successfully initialized.")
```

### `execute(hands, context, settings, frame)`

The function called upon a successful condition match.

- `hands`: dictionary of hand data (`hands['left']`, `hands['right']`).
- `context`: global dictionary containing shared dependencies (e.g., `context['os']`, `context['logger']`, `context['last_volume']`).
- `settings`: global engine settings payload.
- `frame`: current OpenCV frame (can be modified directly to apply visual filters).
