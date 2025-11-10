import os
from pathlib import Path
import yaml
from utils import log


class ConfigManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(ConfigManager, cls).__new__(
                cls, *args, **kwargs)
        return cls._instance

    def __init__(self, config_filename='config.yaml'):
        if hasattr(self, 'initiallzed') and self.initialized:
            return

        self.project_root = Path(__file__).resolve().parent.parent.parent

        config_path = self.project_root / config_filename
        self.params = self._load_yaml(config_path)

        self._build_paths()

        self.initialized = True

    def _load_yaml(self, path):
        try:
            with open(path, 'r') as f:
                config = yaml.safe_load(f)
                return config

        except FileNotFoundError:
            log(f"Config file not found at '{path}'",
                level="error", bold=True)
            raise
        except Exception as e:
            log(f"Error loading or parsing the config file: {e}",
                level="error", bold=True)
            raise

    def _build_paths(self):
        paths_config = self.params['paths']
        data_dir = self.project_root / paths_config['data_dir']
        raw_dir = data_dir / paths_config['raw_dir_name']
        processed_dir = data_dir / paths_config['processed_dir_name']

        self.raw_data_path = raw_dir / paths_config['input_filename']
        self.processed_data_path = processed_dir / paths_config['output_filename']

        os.makedirs(raw_dir, exist_ok=True)
        os.makedirs(processed_dir, exist_ok=True)

