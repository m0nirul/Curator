import os
import yaml
from typing import Dict, Any, List

DEFAULT_POLICY_SCHEMA = {
    "directories": [],
    "policies": [
        {
            "name": "default_cleanup",
            "type": "delete",
            "age_days": 30,
            "pattern": "*.log"
        }
    ]
}

def load_config(config_path: str) -> Dict[str, Any]:
    """
    Loads the configuration from a YAML file.
    If the file does not exist, returns the default policy schema.
    If the file is invalid YAML, raises a ValueError.
    """
    user_config = {}

    if not os.path.exists(config_path):
        print(f"INFO: Configuration file '{config_path}' not found. Using default policy schema.")
    else:
        try:
            with open(config_path, 'r') as f:
                user_config = yaml.safe_load(f)
                if user_config is None: # Handle empty YAML file
                    user_config = {}
        except yaml.YAMLError as e:
            raise ValueError(f"Error parsing configuration file '{config_path}': {e}")
        except Exception as e:
            raise IOError(f"Error reading configuration file '{config_path}': {e}")

    # Merge user_config with default schema to ensure all expected keys are present
    # and provide default values if not specified by the user.
    config = DEFAULT_POLICY_SCHEMA.copy()
    
    # Deep merge for dictionaries, simple update for top-level keys
    for key, default_value in DEFAULT_POLICY_SCHEMA.items():
        if key in user_config:
            if isinstance(default_value, dict) and isinstance(user_config[key], dict):
                config[key] = default_value.copy() # Start with defaults
                config[key].update(user_config[key]) # Overlay user values
            elif isinstance(default_value, list) and isinstance(user_config[key], list):
                config[key] = user_config[key] # If user provides a list, use it directly
            else:
                config[key] = user_config[key] # Otherwise, just use the user value

    # Basic validation for lists
    if not isinstance(config.get('policies'), list):
        print(f"WARNING: 'policies' section in '{config_path}' is not a valid list. Using default policies.")
        config['policies'] = DEFAULT_POLICY_SCHEMA['policies']
    if not isinstance(config.get('directories'), list):
        print(f"WARNING: 'directories' section in '{config_path}' is not a valid list. Using default directories.")
        config['directories'] = DEFAULT_POLICY_SCHEMA['directories']

    return config
