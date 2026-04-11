# Gesture Control 🖐️💻

A gesture control system using a webcam. Built on computer vision (MediaPipe & OpenCV) and the **Rule Engine (Plugin Architecture)** pattern.

The application allows you to control the system (switch desktops, control music, adjust volume) without touching the mouse or keyboard.

Furthermore, the system is highly extensible, allowing you to easily customize and add new gestures through a flexible plugin architecture.

## 📑 Table of Contents

- [🚀 Getting Started](#-getting-started)
  - [Setup](#1-setup)
  - [Start](#2-start)
  - [Cleanup](#3-cleanup)
- [🏗 Architecture](#-architecture)
- [🧩 Gesture Plugins](#-gesture-plugins)
  - [Generating a New Plugin](#generating-a-new-plugin)
  - [Engine Features](#engine-features)

## 🚀 Getting Started

To make installation and usage as seamless as possible, the project includes automation scripts. You can run them using either `make` or `npm run` depending on your preference.

> **Prerequisites:** Ensure you have **Node.js v24.14.1** installed before proceeding.

### 1. Setup

To completely configure and initialize the repository (installs dependencies, downloads models, sets up virtual environments, etc.), run:

```bash
make setup
# or
npm run setup
```

_(Executes `scripts/setup.sh`)_

### 2. Start

To launch the application safely within the isolated virtual environment (`venv`), run:

```bash
make start
# or
npm run start
```

_(Executes `scripts/start.sh`)_

### 3. Cleanup

To perform a full cleanup of the repository (removes `node_modules`, `.venv`, logs, and cache files), run:

```bash
make cleanup
# or
npm run cleanup
```

_(Executes `scripts/cleanup.sh`)_

---

## 🏗 Architecture

The project is strictly divided into layers (MVC-like structure):

- **`tracker.py`** — Video capture and neural network recognition (Sensor).
- **`detector.py`** — Mathematical model (Model). Calculates movement vectors, swipes, pinches, and recognizes postures.
- **`renderer.py`** — Visualization (View). Draws the hand skeletons and Spatial UI logs over the frame.
- **`main.py`** — Main engine (Controller). Manages cooldowns, asynchronous hand actions, and triggers the appropriate actions.

## 🧩 Gesture Plugins

The project comes with a set of pre-configured gestures ready to use right out of the box:

- ⌨️ **System Navigation:** Swipe to simulate arrow keys for presentations, browsers, or code editors.
- 🎥 **Media Controls:** Effortlessly Play/Pause, or skip to the Next/Previous track.
- 🔉 **Volume Control:** Smoothly adjust system volume by changing the distance between your thumb and index finger.
- ✨ **Visual Effects:** Fun interactive filters, like rendering a live ASCII-art matrix inside a "director's frame" hand gesture.

> **Tip:** To see the full list of currently active plugins and their descriptions directly in your terminal, run:
>
> ```bash
> npm run plugin:list
> ```

Adding new gestures is as simple and safe as possible. You do not need to edit the main core code. The engine will automatically pick up any `.py` files in the `plugins/` folder on the fly.

### Generating a New Plugin

To quickly scaffold a new plugin with the correct API structure, run the following command from the root of the project:

```bash
npm run plugin:new
```

_For detailed information on writing logic, configuring the Plugin API, and a complete table of default gestures, please refer to the [Plugins Documentation](plugins/README.md)._

### Engine Features:

- **Hand Independence:** The left and right hands operate asynchronously. Cooldowns are applied only to the hand that performed the active action.
- **Complex Combinations:** Support for logical AND / OR. You can configure a gesture that triggers from a swipe by either hand, but only if the other hand is relaxed.
- **Smooth Control:** Support for gestures with a `0` cooldown for continuous parameter adjustments in every frame (e.g., two-finger volume control).

### Engine Features:

- **Hand Independence:** The left and right hands operate asynchronously. Cooldowns are applied only to the hand that performed the active action.
- **Complex Combinations:** Support for logical AND / OR. You can configure a gesture that triggers from a swipe by either hand, but only if the other hand is relaxed.
- **Smooth Control:** Support for gestures with a `0` cooldown for continuous parameter adjustments in every frame (e.g., two-finger volume control).
