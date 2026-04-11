import importlib.util
import os
import time

from utils.logger import Logger


class PluginRegistry:
    def __init__(self, context, plugins_dir='plugins', default_cooldown=0.8):
        self.context = context
        self.plugins_dir = plugins_dir
        self.default_cooldown = default_cooldown
        self.plugins = self._load()

    def execute(self, hands, context, frame):
        current_time = time.time()
        matched_plugins = []
        sides_to_cooldown = set()

        settings_payload = {
            'cooldown': self.default_cooldown,
            'plugins': self.plugins,
        }

        for plugin in self.plugins:
            is_matched, active_sides = self._match(plugin, hands)

            if is_matched:
                matched_plugins.append(plugin)
                sides_to_cooldown.update(active_sides)

        for plugin in matched_plugins:
            if plugin['cooldown'] is not None and plugin['cooldown'] > 0:
                Logger.action('EXECUTE', plugin['name'])

            plugin['execute'](hands, context, settings_payload, frame)

        for side in sides_to_cooldown:
            hands[side]['last_action_time'] = current_time

    def _match(self, plugin, hands):
        current_time = time.time()

        cooldown = plugin['cooldown']
        should_cooldown = cooldown is not None and cooldown > 0

        for condition in plugin['conditions']:
            active_sides = []

            for side_hand_key, cond in condition.items():
                if 'posture' in cond or 'last_posture' in cond:
                    active_sides.append(side_hand_key.replace('_hand', ''))

            if not active_sides:
                continue

            are_sides_cooled_down = True
            if should_cooldown:
                for side in active_sides:
                    if current_time - hands[side]['last_action_time'] <= cooldown:
                        are_sides_cooled_down = False
                        break

            if are_sides_cooled_down and self._match_condition(condition, hands):
                return True, active_sides

        return False, []

    def _match_condition(self, condition, hands):
        for side_hand_key, cond in condition.items():
            side = side_hand_key.replace('_hand', '')
            hand = hands[side]

            if not hand['state']:
                if 'posture' in cond or 'last_posture' in cond:
                    return False
                continue

            if 'posture' in cond and cond['posture'] != hand['posture']:
                return False

            if 'last_posture' in cond and cond['last_posture'] != hand['last_posture']:
                return False

            if 'forbidden_posture' in cond and cond['forbidden_posture'] == hand['posture']:
                return False

        return True

    def _load(self):
        plugins = []
        total_found = 0

        if not os.path.exists(self.plugins_dir):
            os.makedirs(self.plugins_dir)
            return plugins

        for filename in os.listdir(self.plugins_dir):
            if filename.endswith('.py') and not filename.startswith('__'):
                total_found += 1

                filepath = os.path.join(self.plugins_dir, filename)
                spec = importlib.util.spec_from_file_location(filename[:-3], filepath)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                if hasattr(module, 'MANIFEST') and hasattr(module, 'execute'):
                    manifest = module.MANIFEST

                    if not manifest.get('enabled', True):
                        continue

                    conditions = manifest.get('conditions', [])
                    if not conditions or not isinstance(conditions, list) or len(conditions) == 0:
                        continue

                    name = manifest.get('name', filename)

                    if hasattr(module, 'init'):
                        try:
                            module.init(self.context)
                        except Exception as e:
                            Logger.error(f'Error initializing plugin {name}: {e}')
                            continue

                    plugin = {
                        'name': name,
                        'cooldown': manifest.get('cooldown', self.default_cooldown),
                        'conditions': conditions,
                        'execute': module.execute,
                    }
                    plugins.append(plugin)

        Logger.info(f'Loaded plugins: {len(plugins)}/{total_found}')
        return plugins
