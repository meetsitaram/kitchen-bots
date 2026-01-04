/**
 * Kitchen Bots - Main Application
 * Initializes and coordinates all components
 */

class KitchenBotsApp {
    constructor() {
        this.connectionStatus = document.getElementById('connectionStatus');
        this.emergencyStopBtn = document.getElementById('emergencyStop');
        
        this.init();
    }

    /**
     * Initialize the application
     */
    async init() {
        console.log('Initializing Kitchen Bots...');

        // Set up WebSocket listeners
        this.setupWebSocket();

        // Set up emergency stop
        this.setupEmergencyStop();

        // Connect to WebSocket
        wsService.connect();

        // Initial status check
        await this.checkStatus();

        // Log initialization
        logDisplay.info('Kitchen Bots initialized and ready');
    }

    /**
     * Set up WebSocket event listeners
     */
    setupWebSocket() {
        // Connection status
        wsService.on('connection', (data) => {
            this.updateConnectionStatus(data.connected);
            
            if (data.connected) {
                logDisplay.success('Connected to server');
            } else if (data.error) {
                logDisplay.error('WebSocket connection error');
            } else {
                logDisplay.warning('Disconnected from server');
            }
        });

        // Status updates
        wsService.on('status', (data) => {
            console.log('Status update:', data);
            statusDisplay.update(data);
            
            // Enable/disable action buttons based on state
            const isIdle = data.state.toLowerCase() === 'idle';
            actionHandler.setButtonsEnabled(isIdle);
        });

        // Log messages
        wsService.on('log', (data) => {
            console.log('Log message:', data);
            
            switch (data.level.toLowerCase()) {
                case 'info':
                    logDisplay.info(data.message);
                    break;
                case 'warning':
                    logDisplay.warning(data.message);
                    break;
                case 'error':
                    logDisplay.error(data.message);
                    break;
                case 'success':
                    logDisplay.success(data.message);
                    break;
                default:
                    logDisplay.info(data.message);
            }
        });

        // Error messages
        wsService.on('error', (data) => {
            console.error('Error message:', data);
            logDisplay.error(`Error: ${data.message}`);
            
            if (data.details) {
                logDisplay.error(`Details: ${data.details}`);
            }
            
            statusDisplay.showError(data.message);
        });
    }

    /**
     * Set up emergency stop button
     */
    setupEmergencyStop() {
        this.emergencyStopBtn.addEventListener('click', async () => {
            try {
                logDisplay.warning('Emergency stop requested');
                const response = await apiService.stop();
                
                if (response.success) {
                    logDisplay.success('Action stopped successfully');
                } else {
                    logDisplay.warning(response.message);
                }
            } catch (error) {
                logDisplay.error(`Failed to stop: ${error.message}`);
            }
        });
    }

    /**
     * Update connection status indicator
     */
    updateConnectionStatus(connected) {
        const indicator = this.connectionStatus.querySelector('.status-indicator');
        const text = this.connectionStatus.querySelector('.status-text');

        if (connected) {
            indicator.classList.add('connected');
            indicator.classList.remove('disconnected');
            text.textContent = 'Connected';
        } else {
            indicator.classList.remove('connected');
            indicator.classList.add('disconnected');
            text.textContent = 'Disconnected';
        }
    }

    /**
     * Check current system status
     */
    async checkStatus() {
        try {
            const status = await apiService.getStatus();
            statusDisplay.update({
                state: status.robot_status,
                action: status.current_action,
                progress: status.progress,
                message: status.message,
            });
            
            // Enable/disable buttons based on status
            const isIdle = status.robot_status.toLowerCase() === 'idle';
            actionHandler.setButtonsEnabled(isIdle);
            
        } catch (error) {
            console.error('Failed to get status:', error);
            logDisplay.warning('Failed to get initial status');
        }
    }

    /**
     * Health check (can be called periodically)
     */
    async healthCheck() {
        try {
            const health = await apiService.healthCheck();
            console.log('Health check:', health);
            return health.status === 'healthy';
        } catch (error) {
            console.error('Health check failed:', error);
            return false;
        }
    }
}

// Initialize app when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        window.kitchenBotsApp = new KitchenBotsApp();
    });
} else {
    window.kitchenBotsApp = new KitchenBotsApp();
}

// Optional: Periodic health check (every 30 seconds)
setInterval(async () => {
    if (window.kitchenBotsApp && wsService.isConnected()) {
        await window.kitchenBotsApp.healthCheck();
    }
}, 30000);

