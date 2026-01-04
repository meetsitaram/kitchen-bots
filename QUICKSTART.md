# 🚀 Kitchen Bots - Quick Start Guide

Get up and running with Kitchen Bots in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ solo-cli installed (`solo --version`)
- ✅ Robot connected and calibrated (`solo robo --calibrate`)
- ✅ Python 3.8+ installed
- ✅ pip installed

## Step 1: Install Dependencies (2 minutes)

```bash
cd kitchen-bots/backend
pip install -r requirements.txt
```

## Step 2: Start the Server (1 minute)

```bash
python run.py
```

You should see:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8080
```

## Step 3: Open the Web Interface (1 minute)

Open your browser and go to:
```
http://localhost:8080
```

You should see the Kitchen Bots interface with:
- ✅ "Connected" status in the top right
- ✅ "IDLE" robot status
- ✅ Four action cards: Serve Wine, Cook a Meal, Manual Assist, Preview

## Step 4: Test an Action (1 minute)

### Option A: Record a Demo (Recommended for first-time)

1. Click **"Manual Assist"**
2. Leave defaults and click **"Confirm"**
3. The robot will enter teleoperation mode
4. Manually guide the robot through a task
5. Recording will stop automatically after 60 seconds

### Option B: Serve Wine (If you have a trained model)

1. Click **"Pour Wine"**
2. Leave model path empty (uses default)
3. Click **"Confirm"**
4. Watch the robot pour wine!

### Option C: Preview an Episode

1. Click **"Preview"**
2. Leave dataset and episode empty (uses latest)
3. Click **"Confirm"**
4. Watch a replay of your latest recording

## What's Next?

### Serve Wine
Train a wine-serving model and test it:
```bash
solo robo --inference
```

### Cook a Meal
Record cooking demos and replay them:
```bash
solo robo --record  # Record demo
solo robo --replay  # Replay demo
```

### Monitor the Activity Log
Watch the bottom panel for real-time updates from the robot.

### Emergency Stop
If anything goes wrong, click the red **"EMERGENCY STOP"** button!

## Common Issues

### Issue: "Disconnected" Status
**Solution**: Make sure the backend server is running

### Issue: "Robot is busy"
**Solution**: Wait for current action to complete or use Emergency Stop

### Issue: "Solo-CLI not found"
**Solution**: Add solo to your PATH or set `KITCHEN_BOTS_SOLO_CLI_PATH`

### Issue: Can't connect to robot
**Solution**: 
1. Check USB connection
2. Run `solo robo --calibrate` to verify setup
3. Check port permissions

## Tips

💡 **Action Buttons Disabled?**
The robot is currently busy. Wait for it to return to IDLE state.

💡 **Want to Stop an Action?**
Use the Emergency Stop button (only enabled when robot is running).

💡 **Can't See Logs?**
Check the Activity Log panel at the bottom of the page.

💡 **Want Custom Settings?**
Create a `.env` file in `backend/` directory.

## Testing Checklist

- [ ] Backend starts without errors
- [ ] Frontend shows "Connected" status
- [ ] Can click action buttons
- [ ] Modal opens when clicking actions
- [ ] Can see logs in Activity Log
- [ ] Emergency Stop button works
- [ ] Robot responds to commands

## Success! 🎉

You're now ready to use Kitchen Bots!

Try different actions and watch your robot become a helpful kitchen assistant.

## Need Help?

- Check the main README.md for detailed documentation
- Review the API documentation
- Check solo-cli documentation
- Open an issue on GitHub

