/**
 * Status Display Component
 * Handles the display of system status
 */

class StatusDisplay {
    constructor() {
        this.abortBtn = document.getElementById('emergencyStop');
    }

    /**
     * Update status display
     */
    update(statusData) {
        const { state, action, progress, message } = statusData;

        // Update abort button based on state
        this.abortBtn.disabled = state !== 'running';
        
        // Log status to console for debugging
        console.log(`Status: ${state.toUpperCase()} - ${message || this._getDefaultMessage(state)}`);
    }

    /**
     * Get default message for state
     */
    _getDefaultMessage(state) {
        const messages = {
            idle: 'Ready for action',
            running: 'Action in progress...',
            completed: 'Action completed successfully!',
            error: 'An error occurred',
            stopping: 'Stopping...',
        };
        return messages[state.toLowerCase()] || 'Unknown state';
    }

    /**
     * Show error state
     */
    showError(message) {
        this.update({
            state: 'error',
            message: message,
            progress: 0,
        });
    }

    /**
     * Show idle state
     */
    showIdle() {
        this.update({
            state: 'idle',
            message: 'Ready for action',
            progress: 0,
        });
    }
}

// Export singleton instance
const statusDisplay = new StatusDisplay();

