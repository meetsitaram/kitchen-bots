"""Data models for Kitchen Bots"""
from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class ActionType(str, Enum):
    """Available action types"""
    SERVE_WINE = "serve-wine"
    COOK_MEAL = "cook-meal"
    MANUAL_ASSIST = "manual-assist"
    PREVIEW = "preview"


class RobotStatus(str, Enum):
    """Robot operation status"""
    IDLE = "idle"
    RUNNING = "running"
    COMPLETED = "completed"
    ERROR = "error"
    STOPPING = "stopping"


class LogLevel(str, Enum):
    """Log message levels"""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    SUCCESS = "success"


# Request/Response Models
class ActionRequest(BaseModel):
    """Base action request"""
    pass


class ServeWineRequest(ActionRequest):
    """Request to serve wine"""
    model_path: Optional[str] = None


class CookMealRequest(ActionRequest):
    """Request to cook a meal"""
    dataset: Optional[str] = None
    episode: Optional[int] = 0


class ManualAssistRequest(ActionRequest):
    """Request to start manual assist mode"""
    dataset_name: Optional[str] = None
    task_description: Optional[str] = None
    episode_duration: int = 60


class PreviewRequest(ActionRequest):
    """Request to preview an episode"""
    dataset: Optional[str] = None
    episode: Optional[int] = None


class ActionResponse(BaseModel):
    """Response from action request"""
    success: bool
    message: str
    action_id: Optional[str] = None


class StatusResponse(BaseModel):
    """Current system status"""
    robot_status: RobotStatus
    current_action: Optional[ActionType] = None
    progress: int = Field(0, ge=0, le=100)
    message: str = ""
    start_time: Optional[datetime] = None


class Episode(BaseModel):
    """Episode metadata"""
    id: int
    name: str
    dataset: str
    episode_number: int
    created_at: datetime
    duration: Optional[float] = None
    task_description: Optional[str] = None
    thumbnail_path: Optional[str] = None
    status: str = "recorded"


class AppConfig(BaseModel):
    """Application configuration"""
    actions: dict = {
        "serve_wine": {
            "model": "models/wine_serving_v1",
            "enabled": True
        },
        "cook_meal": {
            "dataset": "local/cooking_demos",
            "default_episode": 0,
            "enabled": True
        },
        "manual_assist": {
            "dataset_prefix": "manual_",
            "episode_duration": 60,
            "enabled": True
        },
        "preview": {
            "auto_select_recent": True,
            "enabled": True
        }
    }
    robot: dict = {
        "type": "so101",
        "emergency_stop_enabled": True
    }


# WebSocket Messages
class WebSocketMessage(BaseModel):
    """Base WebSocket message"""
    type: str
    timestamp: datetime = Field(default_factory=datetime.now)


class StatusMessage(WebSocketMessage):
    """Status update message"""
    type: str = "status"
    action: Optional[ActionType] = None
    state: RobotStatus
    progress: int = 0
    message: str = ""


class LogMessage(WebSocketMessage):
    """Log message"""
    type: str = "log"
    level: LogLevel
    message: str


class ErrorMessage(WebSocketMessage):
    """Error message"""
    type: str = "error"
    message: str
    details: Optional[str] = None

