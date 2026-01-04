"""Status endpoints"""
import logging
from fastapi import APIRouter

from ..models import StatusResponse, RobotStatus
from ..services.solo_cli import solo_cli_manager

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["status"])


@router.get("/status", response_model=StatusResponse)
async def get_status():
    """Get current system status"""
    manager_status = solo_cli_manager.get_status()
    
    return StatusResponse(
        robot_status=manager_status["status"],
        current_action=manager_status["current_action"],
        progress=0,  # TODO: Calculate actual progress
        message="System operational" if manager_status["status"] == RobotStatus.IDLE else "Action in progress",
        start_time=manager_status["start_time"]
    )


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "kitchen-bots-backend",
        "robot_available": not solo_cli_manager.is_busy()
    }

