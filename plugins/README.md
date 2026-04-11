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

| Plugin               | Description                                                                                   | Default Gesture(s)                                                 |
| :------------------- | :-------------------------------------------------------------------------------------------- | :----------------------------------------------------------------- |
| **Arrow Left**       | Presses the left arrow key.                                                                   | `SWIPE_RIGHT` + Other hand: not `FIST`                             |
| **Arrow Right**      | Presses the right arrow key.                                                                  | `SWIPE_LEFT` + Other hand: not `FIST`                              |
| **ASCII Box**        | Projects a desaturated ASCII filter with a dynamic bloom effect inside the resulting polygon. | Both hands: `L_SHAPE`                                              |
| **Media Next**       | Skips to the next media.                                                                      | `FIST` + Other hand: `SWIPE_LEFT`                                  |
| **Media Play/Pause** | Toggles media playback between play and pause.                                                | `FIST` + Other hand: from `PALM` to `FIST`                         |
| **Media Previous**   | Returns to the previous media.                                                                | `FIST` + Other hand: `SWIPE_RIGHT`                                 |
| **Page Down**        | Presses the Page Down key.                                                                    | `SWIPE_UP` + Other hand: not `FIST`                                |
| **Page Up**          | Presses the Page Up key.                                                                      | `SWIPE_DOWN` + Other hand: not `FIST`                              |
| **Volume Control**   | Adjusts the system audio volume based on finger distance.                                     | `FIST` + Distance between thumb and index finger on the other hand |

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

The core function called every frame when your plugin's conditions are successfully met.

#### 1. `hands` (dict)

Contains the real-time tracking data and state for both hands.

- `hands['left']` / `hands['right']` (dict):
  - `posture` _(str | None)_: The recognized gesture (e.g., `'FIST'`, `'PALM'`).
  - `last_posture` _(str | None)_: The gesture from the previous frame.
  - `last_action_time` _(float)_: Timestamp of the last triggered action (used for cooldowns).
  - **`state`** _(dict | None)_: Deep tracking data calculated by the engine:
    - `side` _(str)_: `'left'` or `'right'`.
    - `hand_size` _(float)_: Relative size of the hand in the frame.
    - `extended_fingers` _(list[int])_: List of fingers currently extended (0-4).
    - `pinched_with_thumb` _(list[int])_: List of fingers currently pinching with the thumb.
    - `joined_fingers` _(list[list[int]])_: Groups of fingers that are touching each other (e.g., `[[2, 3]]` if middle and ring fingers are joined).
    - `direction` _(str)_: Vector direction of the hand (e.g., `'UP'`, `'LEFT'`).
    - `facing` _(str)_: Where the palm is facing (`'FRONT'`, `'BACK'`).
    - `movement` _(dict)_: Velocity and direction vectors of the hand movement.
    - `thumb_distances` _(dict)_: Raw distances between the thumb and other fingers.
    - `landmarks` _(list)_: Raw 3D coordinates `[x, y, z]` for all 21 hand joints.
      > **Reference:** See the [MediaPipe Hand Landmarks Map](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker#models) for joint index IDs (0-20).

#### 2. `context` (dict)

A global dependency container. Provides system utilities and persistent state.

- `context['os']` _(str)_: `'Windows'`, `'Darwin'`, or `'Linux'`.
- `context['logger']` _(class)_: Built-in logger. Use `context['logger'].action('TAG', 'Message')`.
- _Custom State:_ Any data you store in `context` during `init()` is available here.

#### 3. `settings` (dict)

Global engine configuration (e.g., `debug_mode`, `camera_index`).

#### 4. `frame` (numpy.ndarray)

The raw OpenCV BGR image matrix. You can modify it to draw custom UI or apply visual filters.
