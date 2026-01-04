/**
 * API Service for Kitchen Bots
 * Handles all REST API communication with the backend
 */

const API_BASE_URL = window.location.protocol === 'file:' 
    ? 'http://localhost:8080' 
    : window.location.origin;

class ApiService {
    constructor(baseUrl = API_BASE_URL) {
        this.baseUrl = baseUrl;
    }

    /**
     * Generic fetch wrapper with error handling
     */
    async _fetch(endpoint, options = {}) {
        try {
            const response = await fetch(`${this.baseUrl}${endpoint}`, {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers,
                },
                ...options,
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || `HTTP error! status: ${response.status}`);
            }

            return data;
        } catch (error) {
            console.error(`API Error (${endpoint}):`, error);
            throw error;
        }
    }

    /**
     * Get system status
     */
    async getStatus() {
        return this._fetch('/api/status');
    }

    /**
     * Health check
     */
    async healthCheck() {
        return this._fetch('/api/health');
    }

    /**
     * Serve wine action
     */
    async serveWine(modelPath = null) {
        return this._fetch('/api/actions/serve-wine', {
            method: 'POST',
            body: JSON.stringify({ model_path: modelPath }),
        });
    }

    /**
     * Cook meal action
     */
    async cookMeal(dataset = null, episode = 0) {
        return this._fetch('/api/actions/cook-meal', {
            method: 'POST',
            body: JSON.stringify({ dataset, episode }),
        });
    }

    /**
     * Manual assist action (record)
     */
    async manualAssist(datasetName = null, taskDescription = null, episodeDuration = 60) {
        return this._fetch('/api/actions/manual-assist', {
            method: 'POST',
            body: JSON.stringify({
                dataset_name: datasetName,
                task_description: taskDescription,
                episode_duration: episodeDuration,
            }),
        });
    }

    /**
     * Preview action
     */
    async preview(dataset = null, episode = null) {
        return this._fetch('/api/actions/preview', {
            method: 'POST',
            body: JSON.stringify({ dataset, episode }),
        });
    }

    /**
     * Emergency stop
     */
    async stop() {
        return this._fetch('/api/actions/stop', {
            method: 'POST',
        });
    }
}

// Export singleton instance
const apiService = new ApiService();

