"""Action endpoints"""
import logging
from fastapi import APIRouter, HTTPException, BackgroundTasks

from ..models import (
    ServeWineRequest,
    CookMealRequest,
    ManualAssistRequest,
    PreviewRequest,
    ActionResponse,
    ActionType,
    RobotStatus,
    LogLevel
)
from ..services.solo_cli import solo_cli_manager
from ..services.websocket_manager import ws_manager

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/actions", tags=["actions"])


async def output_callback(line: str, is_stderr: bool = False):
    """Callback for solo-cli output"""
    level = LogLevel.ERROR if is_stderr else LogLevel.INFO
    await ws_manager.send_log(level, line)


@router.post("/serve-wine", response_model=ActionResponse)
async def serve_wine(request: ServeWineRequest, background_tasks: BackgroundTasks):
    """Execute wine serving action"""
    if solo_cli_manager.is_busy():
        raise HTTPException(status_code=409, detail="Robot is busy")
    
    try:
        # Send initial status
        await ws_manager.send_status(
            state=RobotStatus.RUNNING,
            action=ActionType.SERVE_WINE,
            message="Starting wine service..."
        )
        
        # Run inference in background
        async def run_inference():
            try:
                exit_code = await solo_cli_manager.execute_inference(
                    model_path=request.model_path,
                    output_callback=output_callback
                )
                
                if exit_code == 0:
                    await ws_manager.send_status(
                        state=RobotStatus.COMPLETED,
                        action=ActionType.SERVE_WINE,
                        progress=100,
                        message="Wine served successfully!"
                    )
                else:
                    await ws_manager.send_error(
                        "Wine serving failed",
                        f"Exit code: {exit_code}"
                    )
            except Exception as e:
                logger.error(f"Error in serve_wine: {e}")
                await ws_manager.send_error(str(e))
        
        background_tasks.add_task(run_inference)
        
        return ActionResponse(
            success=True,
            message="Wine serving started",
            action_id="serve_wine"
        )
    
    except Exception as e:
        logger.error(f"Error starting serve_wine: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/cook-meal", response_model=ActionResponse)
async def cook_meal(request: CookMealRequest, background_tasks: BackgroundTasks):
    """Execute meal cooking action (replay)"""
    if solo_cli_manager.is_busy():
        raise HTTPException(status_code=409, detail="Robot is busy")
    
    try:
        # Send initial status
        await ws_manager.send_status(
            state=RobotStatus.RUNNING,
            action=ActionType.COOK_MEAL,
            message="Starting meal preparation..."
        )
        
        # Run replay in background
        async def run_replay():
            try:
                exit_code = await solo_cli_manager.execute_replay(
                    dataset=request.dataset,
                    episode=request.episode or 0,
                    output_callback=output_callback
                )
                
                if exit_code == 0:
                    await ws_manager.send_status(
                        state=RobotStatus.COMPLETED,
                        action=ActionType.COOK_MEAL,
                        progress=100,
                        message="Meal prepared successfully!"
                    )
                else:
                    await ws_manager.send_error(
                        "Meal preparation failed",
                        f"Exit code: {exit_code}"
                    )
            except Exception as e:
                logger.error(f"Error in cook_meal: {e}")
                await ws_manager.send_error(str(e))
        
        background_tasks.add_task(run_replay)
        
        return ActionResponse(
            success=True,
            message="Meal cooking started",
            action_id="cook_meal"
        )
    
    except Exception as e:
        logger.error(f"Error starting cook_meal: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/manual-assist", response_model=ActionResponse)
async def manual_assist(request: ManualAssistRequest, background_tasks: BackgroundTasks):
    """Start manual assist mode (record)"""
    if solo_cli_manager.is_busy():
        raise HTTPException(status_code=409, detail="Robot is busy")
    
    try:
        # Send initial status
        await ws_manager.send_status(
            state=RobotStatus.RUNNING,
            action=ActionType.MANUAL_ASSIST,
            message="Starting manual assist mode..."
        )
        
        # Run recording in background
        async def run_record():
            try:
                exit_code = await solo_cli_manager.execute_record(
                    dataset_name=request.dataset_name,
                    task_description=request.task_description,
                    episode_duration=request.episode_duration,
                    output_callback=output_callback
                )
                
                if exit_code == 0:
                    await ws_manager.send_status(
                        state=RobotStatus.COMPLETED,
                        action=ActionType.MANUAL_ASSIST,
                        progress=100,
                        message="Recording completed!"
                    )
                else:
                    await ws_manager.send_error(
                        "Recording failed",
                        f"Exit code: {exit_code}"
                    )
            except Exception as e:
                logger.error(f"Error in manual_assist: {e}")
                await ws_manager.send_error(str(e))
        
        background_tasks.add_task(run_record)
        
        return ActionResponse(
            success=True,
            message="Manual assist mode started",
            action_id="manual_assist"
        )
    
    except Exception as e:
        logger.error(f"Error starting manual_assist: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/preview", response_model=ActionResponse)
async def preview(request: PreviewRequest, background_tasks: BackgroundTasks):
    """Preview an episode"""
    if solo_cli_manager.is_busy():
        raise HTTPException(status_code=409, detail="Robot is busy")
    
    try:
        # Send initial status
        await ws_manager.send_status(
            state=RobotStatus.RUNNING,
            action=ActionType.PREVIEW,
            message="Starting preview..."
        )
        
        # Run replay in background
        async def run_preview():
            try:
                exit_code = await solo_cli_manager.execute_replay(
                    dataset=request.dataset,
                    episode=request.episode,
                    output_callback=output_callback
                )
                
                if exit_code == 0:
                    await ws_manager.send_status(
                        state=RobotStatus.COMPLETED,
                        action=ActionType.PREVIEW,
                        progress=100,
                        message="Preview completed!"
                    )
                else:
                    await ws_manager.send_error(
                        "Preview failed",
                        f"Exit code: {exit_code}"
                    )
            except Exception as e:
                logger.error(f"Error in preview: {e}")
                await ws_manager.send_error(str(e))
        
        background_tasks.add_task(run_preview)
        
        return ActionResponse(
            success=True,
            message="Preview started",
            action_id="preview"
        )
    
    except Exception as e:
        logger.error(f"Error starting preview: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/stop", response_model=ActionResponse)
async def stop_action():
    """Emergency stop - stop current action"""
    try:
        success = await solo_cli_manager.stop_current_process()
        
        if success:
            await ws_manager.send_status(
                state=RobotStatus.IDLE,
                message="Action stopped by user"
            )
            return ActionResponse(
                success=True,
                message="Action stopped successfully"
            )
        else:
            return ActionResponse(
                success=False,
                message="No action to stop or stop failed"
            )
    
    except Exception as e:
        logger.error(f"Error stopping action: {e}")
        raise HTTPException(status_code=500, detail=str(e))

