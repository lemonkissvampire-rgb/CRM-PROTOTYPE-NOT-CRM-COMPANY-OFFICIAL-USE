# CRM Application Server Setup

## Quick Start

### Option 1: One-Click Start (Recommended)
Simply double-click `start-server.bat` to start both servers automatically.

### Option 2: Manual Start

1. **Start the Web Server** (in one terminal):
   ```bash
   python -m http.server 8080
   ```

2. **Start the AI Server** (in another terminal):
   ```bash
   python ai_server.py
   ```

3. **Open your browser** and go to:
   ```
   http://localhost:8080
   ```

## What's Running?

- **Web Server** (Port 8080): Serves your CRM application files
- **AI Server** (Port 8001): Handles AI assistant requests

## Features

✅ **AI Assistant**: The AI chatbot will now respond to your queries
✅ **Lead Management**: Import/export leads data
✅ **Sales Tracking**: View and manage sales records
✅ **Gmail Integration**: Connect your Gmail for outreach

## Troubleshooting

### "AI service unavailable" message?
- Make sure both servers are running
- Check that port 8001 is not blocked by firewall
- Restart the servers using `start-server.bat`

### Can't access the website?
- Ensure Python is installed on your system
- Check that port 8080 is available
- Try accessing http://127.0.0.1:8080 instead

### How to stop the servers?
- If using `start-server.bat`: Press any key in the terminal
- If running manually: Press `Ctrl+C` in each terminal window

## Requirements

- Python 3.6 or higher (usually pre-installed on Windows 10/11)
- No additional packages needed!

## Notes

- The AI server uses a simple rule-based system for responses
- All data is stored locally in your browser
- No internet connection required for basic functionality
- Gmail integration requires internet connection

## Support

If you encounter any issues, check the console output in the terminal windows for error messages.
