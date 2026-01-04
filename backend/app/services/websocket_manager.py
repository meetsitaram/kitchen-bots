"""WebSocket Connection Manager"""
import asyncio
import logging
from typing import Set
from datetime import datetime
from fastapi import WebSocket

from ..models import (
    StatusMessage, 
    LogMessage, 
    ErrorMessage, 
    RobotStatus, 
    LogLevel,
    ActionType
)

logger = logging.getLogger(__name__)


class WebSocketManager:
    """Manages WebSocket connections and broadcasts"""
    
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
        
    async def connect(self, websocket: WebSocket):
        """Accept and store a new WebSocket connection"""
        await websocket.accept()
        self.active_connections.add(websocket)
        logger.info(f"WebSocket connected. Total connections: {len(self.active_connections)}")
        
        # Send initial status
        await self.send_status(
            state=RobotStatus.IDLE,
            message="Connected to Kitchen Bots"
        )
    
    def disconnect(self, websocket: WebSocket):
        """Remove a WebSocket connection"""
        self.active_connections.discard(websocket)
        logger.info(f"WebSocket disconnected. Total connections: {len(self.active_connections)}")
    
    async def send_message(self, message: dict, websocket: WebSocket):
        """Send a message to a specific WebSocket"""
        try:
            await websocket.send_json(message)
        except Exception as e:
            logger.error(f"Error sending message to websocket: {e}")
            self.disconnect(websocket)
    
    async def broadcast(self, message: dict):
        """Broadcast a message to all connected clients"""
        if not self.active_connections:
            return
        
        disconnected = set()
        for connection in self.active_connections:
            try:
                # Convert message to JSON-compatible format
                if hasattr(message, 'model_dump'):
                    json_message = message.model_dump(mode='json')
                else:
                    json_message = message
                await connection.send_json(json_message)
            except Exception as e:
                logger.error(f"Error broadcasting to websocket: {e}")
                disconnected.add(connection)
        
        # Remove disconnected clients
        for conn in disconnected:
            self.disconnect(conn)
    
    async def send_status(
        self,
        state: RobotStatus,
        action: ActionType = None,
        progress: int = 0,
        message: str = ""
    ):
        """Send status update to all clients"""
        status_msg = StatusMessage(
            action=action,
            state=state,
            progress=progress,
            message=message
        )
        await self.broadcast(status_msg.model_dump(mode='json'))
    
    async def send_log(self, level: LogLevel, message: str):
        """Send log message to all clients"""
        log_msg = LogMessage(
            level=level,
            message=message
        )
        await self.broadcast(log_msg.model_dump(mode='json'))
    
    async def send_error(self, message: str, details: str = None):
        """Send error message to all clients"""
        error_msg = ErrorMessage(
            message=message,
            details=details
        )
        await self.broadcast(error_msg.model_dump(mode='json'))
    
    def has_connections(self) -> bool:
        """Check if there are any active connections"""
        return len(self.active_connections) > 0


# Global singleton instance
ws_manager = WebSocketManager()

