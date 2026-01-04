# 🤖 Kitchen Bots

A beautiful web-based control interface for your robot kitchen assistant. Built on top of `solo-cli` and LeRobot.

## Features

✨ **Simple & Intuitive Interface**
- One-click actions for common tasks
- Real-time status updates via WebSocket
- Activity log for monitoring operations

🍷 **Serve Wine**
- Execute trained wine pouring models with a single click

🍳 **Cook Meals**
- Replay recorded cooking demonstrations
- Select from multiple episodes

✋ **Manual Assist Mode**
- Record new demonstrations for future playback
- Teleoperate the robot for custom tasks

👁️ **Preview Mode**
- Preview episodes before executing them
- Verify recordings work correctly

🛑 **Emergency Stop**
- Instantly stop any running action
- Safety first!

## Architecture

```
kitchen-bots/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/      # REST API endpoints
│   │   ├── services/ # Business logic
│   │   ├── config.py # Configuration
│   │   ├── models.py # Data models
│   │   └── main.py   # FastAPI app
│   └── requirements.txt
├── frontend/         # Vanilla JS frontend
│   └── public/
│       ├── index.html
│       ├── styles/   # CSS
│       └── src/      # JavaScript
├── data/             # Application data
├── docs/             # Documentation
└── README.md
```

## Prerequisites

- **solo-cli** installed and configured
- **Python 3.8+**
- **LeRobot** environment set up
- **Robot** (SO100/SO101 or bimanual variant) connected and calibrated

## Installation

### 1. Install Backend Dependencies

```bash
cd kitchen-bots/backend
pip install -r requirements.txt
```

### 2. Configure (Optional)

Create a `.env` file in the backend directory:

```bash
# Backend settings
KITCHEN_BOTS_DEBUG=false
KITCHEN_BOTS_PORT=8080
KITCHEN_BOTS_HOST=0.0.0.0

# Robot settings
KITCHEN_BOTS_ROBOT_TYPE=so101
KITCHEN_BOTS_EMERGENCY_STOP_ENABLED=true
```

## Usage

### Start the Backend Server

```bash
cd kitchen-bots/backend
python run.py
```

The server will start on `http://localhost:8080`

### Access the Web Interface

Open your browser and navigate to:
```
http://localhost:8080
```

Or, for local development, open:
```
kitchen-bots/frontend/public/index.html
```

## How It Works

### Backend (FastAPI)

1. **REST API**: Provides endpoints for actions (serve-wine, cook-meal, etc.)
2. **WebSocket**: Real-time updates for status and logs
3. **Solo-CLI Manager**: Executes `solo robo` commands as subprocesses
4. **Process Management**: Handles running processes and emergency stops

### Frontend (Vanilla JS)

1. **API Service**: Communicates with REST endpoints
2. **WebSocket Service**: Receives real-time updates
3. **UI Components**: Status display, log viewer, action handlers
4. **Modal Dialogs**: Input forms for action parameters

## API Endpoints

### Status
- `GET /api/status` - Get current system status
- `GET /api/health` - Health check

### Actions
- `POST /api/actions/serve-wine` - Execute wine serving
- `POST /api/actions/cook-meal` - Replay cooking demo
- `POST /api/actions/manual-assist` - Start recording
- `POST /api/actions/preview` - Preview episode
- `POST /api/actions/stop` - Emergency stop

### WebSocket
- `WS /ws` - Real-time updates

## WebSocket Message Types

### Status Update
```json
{
  "type": "status",
  "action": "serve-wine",
  "state": "running",
  "progress": 50,
  "message": "Pouring wine..."
}
```

### Log Message
```json
{
  "type": "log",
  "level": "info",
  "message": "Starting inference..."
}
```

### Error Message
```json
{
  "type": "error",
  "message": "Action failed",
  "details": "Exit code: 1"
}
```

## Configuration

The application can be configured via environment variables or the `.env` file:

| Variable | Default | Description |
|----------|---------|-------------|
| `KITCHEN_BOTS_PORT` | `8080` | Server port |
| `KITCHEN_BOTS_HOST` | `0.0.0.0` | Server host |
| `KITCHEN_BOTS_DEBUG` | `false` | Debug mode |
| `KITCHEN_BOTS_ROBOT_TYPE` | `so101` | Robot type |
| `KITCHEN_BOTS_EMERGENCY_STOP_ENABLED` | `true` | Enable emergency stop |

## Development

### Backend Development

```bash
cd kitchen-bots/backend
# Install in development mode
pip install -r requirements.txt

# Run with auto-reload
uvicorn app.main:app --reload --port 8080
```

### Frontend Development

Simply open `frontend/public/index.html` in your browser or use a local server:

```bash
cd kitchen-bots/frontend/public
python -m http.server 8000
```

Then navigate to `http://localhost:8000`

## Troubleshooting

### WebSocket Connection Issues
- Ensure the backend is running
- Check firewall settings
- Verify the WebSocket URL in `frontend/public/src/services/websocket.js`

### Solo-CLI Not Found
- Ensure `solo` is in your PATH
- Or set `KITCHEN_BOTS_SOLO_CLI_PATH` to the full path

### Robot Connection Issues
- Verify robot is connected and calibrated using `solo robo --calibrate`
- Check USB port permissions
- Ensure solo-cli configuration is correct

## Safety

⚠️ **Important Safety Notes:**

1. **Emergency Stop**: Always keep the emergency stop button accessible
2. **Workspace**: Ensure the robot workspace is clear of obstacles
3. **Supervision**: Never leave the robot operating unattended
4. **Testing**: Test all actions in a safe environment first

## Future Enhancements

- [ ] Episode library browser
- [ ] Video preview of episodes
- [ ] Multi-robot support
- [ ] Scheduled actions
- [ ] Action history and analytics
- [ ] Mobile app interface
- [ ] Voice commands
- [ ] Camera feed integration

## License

See LICENSE file.

## Support

For issues and questions:
- solo-cli: Check the solo-cli documentation
- LeRobot: Visit the LeRobot repository
- Kitchen Bots: Open an issue in this repository

## Credits

Built with:
- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [solo-cli](https://github.com/your-repo/solo-cli) - Robot control CLI
- [LeRobot](https://github.com/huggingface/lerobot) - Robot learning framework

