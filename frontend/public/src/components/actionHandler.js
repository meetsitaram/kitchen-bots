/**
 * Action Handler Component
 * Handles user actions and modal interactions
 */

class ActionHandler {
    constructor() {
        this.modal = document.getElementById('actionModal');
        this.modalTitle = document.getElementById('modalTitle');
        this.modalBody = document.getElementById('modalBody');
        this.modalClose = document.getElementById('modalClose');
        this.modalCancel = document.getElementById('modalCancel');
        this.modalConfirm = document.getElementById('modalConfirm');

        this.currentAction = null;
        this.actionButtons = document.querySelectorAll('.action-btn[data-action]');

        this._bindEvents();
    }

    /**
     * Bind event listeners
     */
    _bindEvents() {
        // Action buttons
        this.actionButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const action = e.currentTarget.dataset.action;
                this.handleAction(action);
            });
        });

        // Modal close
        this.modalClose.addEventListener('click', () => this.closeModal());
        this.modalCancel.addEventListener('click', () => this.closeModal());

        // Modal confirm
        this.modalConfirm.addEventListener('click', () => this.confirmAction());

        // Click outside modal to close
        this.modal.addEventListener('click', (e) => {
            if (e.target === this.modal) {
                this.closeModal();
            }
        });
    }

    /**
     * Handle action button click
     */
    handleAction(action) {
        this.currentAction = action;

        switch (action) {
            case 'serve-wine':
                this.showServeWineModal();
                break;
            case 'cook-meal':
                this.showCookMealModal();
                break;
            case 'manual-assist':
                this.showManualAssistModal();
                break;
            case 'preview':
                this.showPreviewModal();
                break;
        }
    }

    /**
     * Show serve wine modal
     */
    showServeWineModal() {
        this.modalTitle.textContent = '🍷 Serve Wine';
        this.modalBody.innerHTML = `
            <p>The robot will pour a glass of wine using the trained model.</p>
            <div class="form-group">
                <label for="modelPath">Model Path (optional)</label>
                <input type="text" id="modelPath" placeholder="Default model will be used">
            </div>
            <p style="color: var(--text-secondary); font-size: 0.875rem; margin-top: 1rem;">
                ⚠️ Make sure the robot is in a safe position and glasses are placed correctly.
            </p>
        `;
        this.openModal();
    }

    /**
     * Show cook meal modal
     */
    showCookMealModal() {
        this.modalTitle.textContent = '🍳 Cook a Meal';
        this.modalBody.innerHTML = `
            <p>Replay a recorded cooking demonstration.</p>
            <div class="form-group">
                <label for="dataset">Dataset (optional)</label>
                <input type="text" id="dataset" placeholder="Default dataset will be used">
            </div>
            <div class="form-group">
                <label for="episode">Episode Number</label>
                <input type="number" id="episode" value="0" min="0">
            </div>
            <p style="color: var(--text-secondary); font-size: 0.875rem; margin-top: 1rem;">
                ℹ️ The robot will replay the selected episode from the dataset.
            </p>
        `;
        this.openModal();
    }

    /**
     * Show manual assist modal
     */
    showManualAssistModal() {
        this.modalTitle.textContent = '✋ Manual Assist';
        this.modalBody.innerHTML = `
            <p>Record a new demonstration by manually guiding the robot.</p>
            <div class="form-group">
                <label for="datasetName">Dataset Name (optional)</label>
                <input type="text" id="datasetName" placeholder="Auto-generated name">
            </div>
            <div class="form-group">
                <label for="taskDescription">Task Description (optional)</label>
                <textarea id="taskDescription" rows="3" placeholder="Describe what you're demonstrating..."></textarea>
            </div>
            <div class="form-group">
                <label for="episodeDuration">Recording Duration (seconds)</label>
                <input type="number" id="episodeDuration" value="60" min="10" max="300">
            </div>
            <p style="color: var(--text-secondary); font-size: 0.875rem; margin-top: 1rem;">
                📹 Recording will start immediately after confirmation.
            </p>
        `;
        this.openModal();
    }

    /**
     * Show preview modal
     */
    showPreviewModal() {
        this.modalTitle.textContent = '👁️ Preview Episode';
        this.modalBody.innerHTML = `
            <p>Preview a recorded episode before executing it.</p>
            <div class="form-group">
                <label for="previewDataset">Dataset (optional)</label>
                <input type="text" id="previewDataset" placeholder="Most recent dataset">
            </div>
            <div class="form-group">
                <label for="previewEpisode">Episode Number (optional)</label>
                <input type="number" id="previewEpisode" placeholder="Latest episode" min="0">
            </div>
            <p style="color: var(--text-secondary); font-size: 0.875rem; margin-top: 1rem;">
                ℹ️ The robot will replay the episode for preview purposes.
            </p>
        `;
        this.openModal();
    }

    /**
     * Confirm and execute action
     */
    async confirmAction() {
        try {
            logDisplay.info(`Starting action: ${this.currentAction}`);
            this.closeModal();

            let response;

            switch (this.currentAction) {
                case 'serve-wine':
                    const modelPath = document.getElementById('modelPath')?.value || null;
                    response = await apiService.serveWine(modelPath);
                    break;

                case 'cook-meal':
                    const dataset = document.getElementById('dataset')?.value || null;
                    const episode = parseInt(document.getElementById('episode')?.value) || 0;
                    response = await apiService.cookMeal(dataset, episode);
                    break;

                case 'manual-assist':
                    const datasetName = document.getElementById('datasetName')?.value || null;
                    const taskDescription = document.getElementById('taskDescription')?.value || null;
                    const episodeDuration = parseInt(document.getElementById('episodeDuration')?.value) || 60;
                    response = await apiService.manualAssist(datasetName, taskDescription, episodeDuration);
                    break;

                case 'preview':
                    const previewDataset = document.getElementById('previewDataset')?.value || null;
                    const previewEpisode = document.getElementById('previewEpisode')?.value 
                        ? parseInt(document.getElementById('previewEpisode').value) 
                        : null;
                    response = await apiService.preview(previewDataset, previewEpisode);
                    break;
            }

            if (response && response.success) {
                logDisplay.success(response.message);
            } else {
                logDisplay.error(response?.message || 'Action failed');
            }

        } catch (error) {
            logDisplay.error(`Error executing ${this.currentAction}: ${error.message}`);
            statusDisplay.showError(error.message);
        }
    }

    /**
     * Open modal
     */
    openModal() {
        this.modal.style.display = 'flex';
    }

    /**
     * Close modal
     */
    closeModal() {
        this.modal.style.display = 'none';
        this.currentAction = null;
    }

    /**
     * Enable/disable action buttons
     */
    setButtonsEnabled(enabled) {
        this.actionButtons.forEach(btn => {
            btn.disabled = !enabled;
        });
    }
}

// Export singleton instance
const actionHandler = new ActionHandler();

