"""Configuration for Kitchen Bots Backend"""
import os
from pathlib import Path
from pydantic import BaseModel

class Settings(BaseModel):
    # App settings
    app_name: str = "Kitchen Bots"
    version: str = "1.0.0"
    debug: bool = False
    
    # Server settings
    host: str = "0.0.0.0"
    port: int = 8080
    
    # Paths
    data_dir: Path = Path(__file__).parent.parent.parent / "data"
    
    # Solo-CLI settings
    solo_cli_path: str = "solo"  # Assumes solo is in PATH
    solo_config_dir: Path = Path.home() / ".solo"
    
    # Robot settings
    robot_type: str = "so101"
    emergency_stop_enabled: bool = True
    
    def __init__(self, **data):
        super().__init__(**data)
        # Load from environment variables
        self.debug = os.getenv("KITCHEN_BOTS_DEBUG", "false").lower() == "true"
        self.host = os.getenv("KITCHEN_BOTS_HOST", self.host)
        self.port = int(os.getenv("KITCHEN_BOTS_PORT", self.port))
        self.robot_type = os.getenv("KITCHEN_BOTS_ROBOT_TYPE", self.robot_type)
        self.emergency_stop_enabled = os.getenv("KITCHEN_BOTS_EMERGENCY_STOP_ENABLED", "true").lower() == "true"
        self.solo_cli_path = os.getenv("KITCHEN_BOTS_SOLO_CLI_PATH", self.solo_cli_path)

settings = Settings()

# Ensure data directory exists
settings.data_dir.mkdir(parents=True, exist_ok=True)

