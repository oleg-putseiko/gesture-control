# Gesture Plugins

This directory contains gesture plugins. The main engine automatically loads all `.py` files from here.

## Generating New Plugins

To quickly create a new plugin with the correct structure, use the following command from the project root:

```bash
npm run plugin:new
```

The generator will prompt you for:

1. **Filename**: The name of the `.py` file (e.g., `swipe_right`).
2. **Gesture Name**: A human-readable name (optional).
3. **Description**: A short explanation of what the gesture does (optional).

## Plugin API

Each plugin file must contain a `CONDITIONS` configuration and an `execute()` function. `COOLDOWN` is optional.

### `CONDITIONS` (list[dict])

A list of conditions to trigger the gesture.

- Acts as a logical **OR** — if at least one dictionary in the list matches, the gesture executes.
- Inside a dictionary, side keys (`'left_hand'`, `'right_hand'`) act as a logical **AND**.
- Available checks: `'posture'`, `'last_posture'`, `'forbidden_posture'`.

Example:

```python
CONDITIONS = [
    {
        'left_hand': {'forbidden_posture': 'FIST'},
        'right_hand': {'posture': 'SWIPE_DOWN'},
    }
]
```

### `COOLDOWN` (float) — _Optional_

Cooldown time for active hands in seconds.

- If omitted, the global timer is used.
- Set to `0` if the gesture should trigger every frame (e.g., for smooth volume adjustment).

### `execute(hands, context, settings, frame)`

The function called upon a successful condition match.

- `hands`: dictionary of hand data (`hands['left']`, `hands['right']`).
- `context`: global dictionary to store states between frames (e.g., current volume).
- `settings`: engine settings.
- `frame`: current OpenCV frame.
