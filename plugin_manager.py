import importlib
import pkgutil
import inspect
import plugins
from plugins.base_plugin import BasePlugin

class PluginManager:
    def __init__(self):
        self.plugins = {}
        self._load_plugins()

    def _load_plugins(self):
        """Dynamically load all plugins from the plugins package."""
        package = plugins
        for _, module_name, _ in pkgutil.iter_modules(package.__path__):
            module = importlib.import_module(f"plugins.{module_name}")
            for name, obj in inspect.getmembers(module):
                if inspect.isclass(obj) and issubclass(obj, BasePlugin) and obj is not BasePlugin:
                    plugin_instance = obj()
                    self.plugins[plugin_instance.name] = plugin_instance

    def get_plugin(self, name):
        return self.plugins.get(name)

    def get_all_plugins(self):
        return self.plugins
