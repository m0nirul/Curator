import yaml

# Default values for policy parameters if not specified in the configuration file.
DEFAULT_POLICY = {
    "path": ".",  # The directory path to scan. Default to current directory.
    "recursive": False, # Whether to scan subdirectories recursively.
    "include": ["*.log"], # List of glob patterns for files to include.
    "exclude": [], # List of glob patterns for files to exclude.
    "age_days_delete": None, # Files older than this age (in days) will be deleted. None means no deletion.
    "age_days_archive": None, # Files older than this age (in days) will be archived. None means no archiving.
    "archive_format": "gz" # The compression format for archiving (e.g., 'gz', 'bz2', 'xz', 'zip').
}

class Config:
    """
    Handles loading and parsing of the application's configuration file.
    Supports YAML format for policy definitions and global settings.
    """
    def __init__(self, config_path: str):
        self._raw_config = {}
        try:
            with open(config_path, 'r') as f:
                self._raw_config = yaml.safe_load(f) or {}
        except FileNotFoundError:
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        except yaml.YAMLError as e:
            raise ValueError(f"Error parsing configuration file '{config_path}': {e}")

        self.policies = []
        self._load_policies()

    def _load_policies(self):
        """
        Parses the 'policies' section from the raw configuration,
        applying default values and performing basic validation.
        """
        policies_data = self._raw_config.get("policies", [])
        if not isinstance(policies_data, list):
            raise ValueError("Configuration 'policies' section must be a list.")

        for i, policy_raw in enumerate(policies_data):
            if not isinstance(policy_raw, dict):
                raise ValueError(f"Each policy in 'policies' must be a dictionary (policy index {i}).")

            # Merge with default policy values to ensure all keys exist
            policy = DEFAULT_POLICY.copy()
            policy.update(policy_raw)

            # Basic validation for required fields and types
            if not policy.get("path"):
                raise ValueError(f"Policy at index {i} is missing a 'path' specification.")

            for key in ["age_days_delete", "age_days_archive"]:
                value = policy.get(key)
                if value is not None:
                    try:
                        policy[key] = int(value)
                        if policy[key] < 0:
                            raise ValueError # Catch negative values
                    except ValueError:
                        raise ValueError(f"Policy at index {i}: '{key}' must be a non-negative integer or None.")

            for key in ["include", "exclude"]:
                if not isinstance(policy.get(key), list):
                    raise ValueError(f"Policy at index {i}: '{key}' must be a list of glob patterns.")

            if not isinstance(policy.get("recursive"), bool):
                raise ValueError(f"Policy at index {i}: 'recursive' must be a boolean value.")

            self.policies.append(policy)

    def get_policies(self) -> list[dict]:
        """
        Returns the list of parsed and validated policies.
        """
        return self.policies

    def get_global_setting(self, key: str, default=None):
        """
        Retrieves a global setting from the configuration.
        """
        return self._raw_config.get(key, default)
