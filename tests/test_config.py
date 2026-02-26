import os
import yaml
import sys
from pathlib import Path

# Add server to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'server'))

from config import get_default_config, load_config

def test_get_default_config():
    """
    Tests that get_default_config() returns the expected default dictionary.
    """
    defaults = get_default_config()
    assert isinstance(defaults, dict)
    assert 'server' in defaults
    assert 'database' in defaults
    assert defaults['server']['transport'] == 'stdio'
    assert defaults['database']['url'] == 'sqlite:///chameleon.db'

def test_load_config_from_yaml(tmp_path):
    """
    Tests that a YAML file can be loaded and its values override the defaults.
    """
    config_content = {
        'server': {
            'transport': 'sse',
            'port': 9999
        },
        'database': {
            'url': 'postgresql://user:pass@host/db'
        }
    }
    config_file = tmp_path / "config.yaml"
    with open(config_file, 'w') as f:
        yaml.dump(config_content, f)

    # Mock the config file path
    config = load_config(config_path=str(config_file))

    assert config['server']['transport'] == 'sse'
    assert config['server']['port'] == 9999
    assert config['database']['url'] == 'postgresql://user:pass@host/db'
    # Check that a default value is still present
    assert config['server']['host'] == '0.0.0.0'

def test_load_config_with_env_vars(monkeypatch, tmp_path):
    """
    Tests that environment variables correctly override values from a YAML file and defaults.
    """
    config_content = {
        'server': {
            'port': 9999
        },
        'database': {
            'url': 'postgresql://user:pass@host/db'
        }
    }
    config_file = tmp_path / "config.yaml"
    with open(config_file, 'w') as f:
        yaml.dump(config_content, f)

    # Set environment variables
    monkeypatch.setenv('CHAMELEON_SERVER_PORT', '8888')
    monkeypatch.setenv('CHAMELEON_DATABASE_URL', 'sqlite:///env.db')

    config = load_config(config_path=str(config_file))

    # Env var should override YAML
    assert config['server']['port'] == 8888
    # Env var should override YAML
    assert config['database']['url'] == 'sqlite:///env.db'
    # Default value should persist
    assert config['server']['transport'] == 'stdio'
