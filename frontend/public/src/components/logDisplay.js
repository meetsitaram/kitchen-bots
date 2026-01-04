/**
 * Log Display Component
 * Handles the display of activity logs
 */

class LogDisplay {
    constructor() {
        // Log to console only since UI is removed
    }

    /**
     * Add a log entry (console only)
     */
    add(level, message, timestamp = new Date()) {
        const timeStr = timestamp instanceof Date 
            ? timestamp.toLocaleTimeString() 
            : new Date(timestamp).toLocaleTimeString();
        
        console.log(`[${timeStr}] ${level.toUpperCase()}: ${message}`);
    }

    /**
     * Add info log
     */
    info(message) {
        this.add('info', message);
    }

    /**
     * Add success log
     */
    success(message) {
        this.add('success', message);
    }

    /**
     * Add warning log
     */
    warning(message) {
        this.add('warning', message);
    }

    /**
     * Add error log
     */
    error(message) {
        this.add('error', message);
    }

    /**
     * Clear all logs
     */
    clear() {
        console.clear();
        this.info('Log cleared');
    }
}

// Export singleton instance
const logDisplay = new LogDisplay();

