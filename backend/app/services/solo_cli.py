"""Solo-CLI Process Manager"""
import asyncio
import logging
import signal
from datetime import datetime
from typing import Optional, Callable, AsyncGenerator
from pathlib import Path

from ..config import settings
from ..models import ActionType, RobotStatus

logger = logging.getLogger(__name__)


class SoloCliManager:
    """Manages solo-cli subprocess execution"""
    
    def __init__(self):
        self.current_process: Optional[asyncio.subprocess.Process] = None
        self.current_action: Optional[ActionType] = None
        self.start_time: Optional[datetime] = None
        self.status = RobotStatus.IDLE
        
    async def execute_inference(
        self, 
        model_path: Optional[str] = None,
        output_callback: Optional[Callable] = None
    ) -> int:
        """
        Execute: solo robo --inference --yes
        Returns exit code
        """
        logger.info(f"Starting inference with model: {model_path}")
        self.current_action = ActionType.SERVE_WINE
        self.start_time = datetime.now()
        self.status = RobotStatus.RUNNING
        
        try:
            cmd = [settings.solo_cli_path, "robo", "--inference", "--yes"]
            return await self._run_command(cmd, output_callback)
        finally:
            self.status = RobotStatus.IDLE
            self.current_action = None
    
    async def execute_record(
        self,
        dataset_name: Optional[str] = None,
        task_description: Optional[str] = None,
        episode_duration: int = 60,
        output_callback: Optional[Callable] = None
    ) -> int:
        """
        Execute: solo robo --record --yes
        Returns exit code
        """
        logger.info(f"Starting recording to dataset: {dataset_name}")
        self.current_action = ActionType.MANUAL_ASSIST
        self.start_time = datetime.now()
        self.status = RobotStatus.RUNNING
        
        try:
            cmd = [settings.solo_cli_path, "robo", "--record", "--yes"]
            return await self._run_command(cmd, output_callback)
        finally:
            self.status = RobotStatus.IDLE
            self.current_action = None
    
    async def execute_replay(
        self,
        dataset: Optional[str] = None,
        episode: int = 0,
        output_callback: Optional[Callable] = None
    ) -> int:
        """
        Execute: solo robo --replay --yes
        Returns exit code
        """
        logger.info(f"Starting replay of {dataset}, episode {episode}")
        self.current_action = ActionType.COOK_MEAL  # or PREVIEW
        self.start_time = datetime.now()
        self.status = RobotStatus.RUNNING
        
        try:
            cmd = [settings.solo_cli_path, "robo", "--replay", "--yes"]
            return await self._run_command(cmd, output_callback)
        finally:
            self.status = RobotStatus.IDLE
            self.current_action = None
    
    async def stop_current_process(self) -> bool:
        """
        Stop the currently running process
        Returns True if process was stopped
        """
        if self.current_process is None:
            logger.warning("No process to stop")
            return False
        
        try:
            logger.info("Sending SIGINT to solo-cli process")
            self.status = RobotStatus.STOPPING
            self.current_process.send_signal(signal.SIGINT)
            
            # Wait for graceful shutdown (5 seconds)
            try:
                await asyncio.wait_for(self.current_process.wait(), timeout=5.0)
            except asyncio.TimeoutError:
                logger.warning("Process didn't stop gracefully, sending SIGTERM")
                self.current_process.terminate()
                await asyncio.wait_for(self.current_process.wait(), timeout=3.0)
            
            logger.info("Process stopped successfully")
            return True
        except Exception as e:
            logger.error(f"Error stopping process: {e}")
            return False
        finally:
            self.current_process = None
            self.current_action = None
            self.status = RobotStatus.IDLE
    
    async def _run_command(
        self,
        cmd: list[str],
        output_callback: Optional[Callable] = None
    ) -> int:
        """
        Run a command and stream output
        Returns exit code
        """
        logger.info(f"Executing command: {' '.join(cmd)}")
        
        try:
            self.current_process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=str(Path.home())  # Run from home directory
            )
            
            # Stream output
            async def read_stream(stream, is_stderr=False):
                async for line in stream:
                    decoded = line.decode('utf-8', errors='ignore').strip()
                    if decoded:
                        logger.info(f"{'STDERR' if is_stderr else 'STDOUT'}: {decoded}")
                        if output_callback:
                            await output_callback(decoded, is_stderr)
            
            # Read both stdout and stderr concurrently
            await asyncio.gather(
                read_stream(self.current_process.stdout, False),
                read_stream(self.current_process.stderr, True)
            )
            
            # Wait for process to complete
            exit_code = await self.current_process.wait()
            logger.info(f"Command completed with exit code: {exit_code}")
            
            return exit_code
            
        except Exception as e:
            logger.error(f"Error executing command: {e}")
            raise
        finally:
            self.current_process = None
    
    def get_status(self) -> dict:
        """Get current manager status"""
        return {
            "status": self.status,
            "current_action": self.current_action,
            "start_time": self.start_time,
            "is_running": self.current_process is not None
        }
    
    def is_busy(self) -> bool:
        """Check if manager is currently running a process"""
        return self.current_process is not None


# Global singleton instance
solo_cli_manager = SoloCliManager()

