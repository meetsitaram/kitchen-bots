# 🎨 Kitchen Bots - Visual Guide

## Interface Overview

```
┌─────────────────────────────────────────────────────────────┐
│  🤖 Kitchen Bots              ● Connected / ● Disconnected  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  System Status                           [⏹ EMERGENCY STOP] │
│                                                              │
│  ⚪ IDLE                                                     │
│  Ready for action                                           │
│                                                              │
│  [▓▓▓▓▓▓░░░░░░░░░░░░] 30%                                   │
└─────────────────────────────────────────────────────────────┘

┌──────────────────┬──────────────────┬──────────────────────┐
│  🍷 Serve Wine   │  🍳 Cook a Meal  │  ✋ Manual Assist    │
│  Let the robot   │  Replay a learned│  Record a new       │
│  pour you wine   │  cooking demo    │  demonstration      │
│  [Pour Wine]     │  [Start Cooking] │  [Record Demo]      │
└──────────────────┴──────────────────┴──────────────────────┘
┌──────────────────┐
│  👁️ Preview      │
│  Preview an      │
│  episode first   │
│  [Preview]       │
└──────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  Activity Log                                    [Clear]    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ 10:23:45 ● Starting wine service...              │   │
│  │ 10:23:46 ● Connected to robot                    │   │
│  │ 10:23:50 ● Pouring wine...                       │   │
│  │ 10:24:00 ✓ Wine served successfully!            │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## User Flow Diagrams

### Flow 1: Serve Wine

```
User clicks        Modal opens       User confirms     Robot executes
"Pour Wine"     → with options    → action          → wine serving
     ↓                  ↓                ↓                  ↓
[Pour Wine]    [Model Path: ___]   [Confirm]     Status: RUNNING
                                                  Progress: 0→100%
                                                       ↓
                                                  Status: COMPLETED
                                                  "Wine served!"
```

### Flow 2: Cook a Meal

```
User clicks        Modal opens       User selects      Robot replays
"Start Cooking" → with dataset   → episode        → demonstration
     ↓                  ↓                ↓                  ↓
[Start Cooking] [Dataset: ___]    [Confirm]      Status: RUNNING
                [Episode: 0  ]                    Progress: 0→100%
                                                       ↓
                                                  Status: COMPLETED
                                                  "Meal prepared!"
```

### Flow 3: Manual Assist (Record)

```
User clicks        Modal opens       User configures   Robot records
"Record Demo"   → with settings  → recording      → demonstration
     ↓                  ↓                ↓                  ↓
[Record Demo]   [Dataset: ___]    [Confirm]      Status: RUNNING
                [Task: ___]                       Recording: 60s
                [Duration: 60]                         ↓
                                                  Status: COMPLETED
                                                  "Recording saved!"
```

### Flow 4: Emergency Stop

```
Robot running      User panics       Stop clicked      Robot stops
any action      → needs to stop  → immediately    → safely
     ↓                  ↓                ↓                  ↓
Status: RUNNING    [⏹ STOP]      SIGINT sent      Status: IDLE
Progress: 50%      (enabled)      to process       "Stopped by user"
```

## Status Indicator States

```
⚪ IDLE        - Robot ready for new action
🟢 RUNNING    - Action in progress
✅ COMPLETED  - Action finished successfully
❌ ERROR      - Something went wrong
🟡 STOPPING   - Stopping current action
```

## Connection Status Indicator

```
Connected:     ● Connected      (green dot, steady)
Connecting:    ● Connecting...  (yellow dot, pulsing)
Disconnected:  ● Disconnected   (red dot, steady)
```

## Modal Dialog Structure

```
┌────────────────────────────────────────────┐
│  🍷 Serve Wine                          × │
├────────────────────────────────────────────┤
│                                            │
│  The robot will pour a glass of wine...   │
│                                            │
│  Model Path (optional)                     │
│  [____________________________]            │
│                                            │
│  ⚠️ Make sure robot is in safe position   │
│                                            │
├────────────────────────────────────────────┤
│                    [Cancel]  [Confirm]     │
└────────────────────────────────────────────┘
```

## Log Entry Types

```
INFO:     10:23:45 ● Starting action...
SUCCESS:  10:23:50 ✓ Action completed!
WARNING:  10:23:55 ⚠ Connection unstable
ERROR:    10:24:00 ✗ Action failed!
```

## Color Scheme

```
Primary:     #4F46E5 (Indigo)      - Main actions
Secondary:   #10B981 (Green)       - Success states
Danger:      #EF4444 (Red)         - Emergency/errors
Warning:     #F59E0B (Amber)       - Warnings
Background:  #F9FAFB (Light gray)  - Page background
Surface:     #FFFFFF (White)       - Card surfaces
Text:        #111827 (Dark gray)   - Primary text
Text-2nd:    #6B7280 (Gray)        - Secondary text
```

## Button States

```
Enabled:     [Action Button]        - Blue, clickable
Hover:       [Action Button]↑       - Darker blue, elevated
Disabled:    [Action Button]        - Gray, not clickable
Loading:     [⏳ Action Button]     - With spinner
```

## Responsive Breakpoints

```
Desktop (>1200px):
┌──────────────────────────────────────────────┐
│  Header                                      │
│  ┌──────────────────────────────────────┐   │
│  │  Status Panel                        │   │
│  └──────────────────────────────────────┘   │
│  ┌────┬────┬────┬────┐                      │
│  │ 1  │ 2  │ 3  │ 4  │  Action Cards       │
│  └────┴────┴────┴────┘                      │
│  ┌──────────────────────────────────────┐   │
│  │  Activity Log                        │   │
│  └──────────────────────────────────────┘   │
└──────────────────────────────────────────────┘

Mobile (<768px):
┌─────────────────────┐
│  Header             │
│  ┌───────────────┐  │
│  │  Status       │  │
│  └───────────────┘  │
│  ┌───────────────┐  │
│  │  Action 1     │  │
│  └───────────────┘  │
│  ┌───────────────┐  │
│  │  Action 2     │  │
│  └───────────────┘  │
│  ┌───────────────┐  │
│  │  Action 3     │  │
│  └───────────────┘  │
│  ┌───────────────┐  │
│  │  Action 4     │  │
│  └───────────────┘  │
│  ┌───────────────┐  │
│  │  Log          │  │
│  └───────────────┘  │
└─────────────────────┘
```

## WebSocket Message Flow

```
Frontend                  Backend                 Solo-CLI
    │                        │                        │
    ├─ Connect WS ───────────>                        │
    <───── Connected ────────┤                        │
    │                        │                        │
    ├─ POST /actions/... ───>                        │
    <───── 200 OK ───────────┤                        │
    │                        ├─ spawn process ───────>
    │                        │                        │
    <─ status: RUNNING ──────┤                        │
    <─ log: "Starting..." ───┤                        │
    │                        <─ stdout ───────────────┤
    <─ log: "Progress..." ───┤                        │
    │                        <─ stdout ───────────────┤
    <─ status: progress=50 ──┤                        │
    │                        <─ exit code 0 ──────────┤
    <─ status: COMPLETED ────┤                        │
    <─ log: "Success!" ──────┤                        │
    │                        │                        │
```

## Error Handling Flow

```
Action fails
     ↓
Backend detects error
     ↓
WebSocket sends error message
     ↓
Frontend shows error in:
  - Status panel (❌ ERROR)
  - Activity log (red entry)
  - Optional alert dialog
     ↓
Robot returns to IDLE
     ↓
User can retry action
```

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│  Browser (Frontend)                                          │
│  ┌────────────┬────────────┬────────────┬────────────┐      │
│  │   HTML     │    CSS     │JavaScript  │  WebSocket │      │
│  │ index.html │  main.css  │   app.js   │  ws.js     │      │
│  └────────────┴────────────┴────────────┴────────────┘      │
└───────────────────────┬─────────────────────────────────────┘
                        │ HTTP/WS
                        ↓
┌─────────────────────────────────────────────────────────────┐
│  Backend (FastAPI)                                           │
│  ┌────────────┬────────────┬────────────┬────────────┐      │
│  │  REST API  │ WebSocket  │ Solo-CLI   │   Models   │      │
│  │ actions.py │   ws.py    │  manager   │  models.py │      │
│  └────────────┴────────────┴────────────┴────────────┘      │
└───────────────────────┬─────────────────────────────────────┘
                        │ Subprocess
                        ↓
┌─────────────────────────────────────────────────────────────┐
│  Solo-CLI                                                    │
│  solo robo --inference / --record / --replay                │
└───────────────────────┬─────────────────────────────────────┘
                        │ Serial/USB
                        ↓
┌─────────────────────────────────────────────────────────────┐
│  Robot Hardware (SO100/SO101)                               │
└─────────────────────────────────────────────────────────────┘
```

## Quick Reference: Keyboard Shortcuts (Future)

```
Ctrl/Cmd + S     - Emergency Stop
Ctrl/Cmd + 1     - Serve Wine
Ctrl/Cmd + 2     - Cook Meal
Ctrl/Cmd + 3     - Manual Assist
Ctrl/Cmd + 4     - Preview
Ctrl/Cmd + L     - Clear Log
Esc              - Close Modal
```

## Troubleshooting Visual Indicators

```
✅ Good:   ● Connected, ⚪ IDLE, Clean log
⚠️  Check:  ● Connecting (prolonged), No logs
❌ Bad:    ● Disconnected, ❌ ERROR, Error logs
```

---

**Tip**: Keep this guide open while using Kitchen Bots for quick reference!

