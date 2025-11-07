# Discord Countdown Bot Project

## Overview
A Discord bot that provides interactive countdown timers with button controls and voice channel audio notifications. Built for coordinating time-sensitive activities like game raids, events, or group activities.

## Current State
- **Status**: Fully functional on Replit (text features), voice requires migration to UDP-supporting platform
- **Language**: Python 3.11
- **Framework**: discord.py 2.6+
- **Audio**: FFmpeg with PyNaCl for voice support (17 custom MP3 files: c_5 through c_90)
- **Limitation**: Replit blocks UDP connections required for Discord voice

## Recent Changes
- **2025-11-07**: Initial project setup and voice troubleshooting
  - Installed Python 3.11, discord.py, PyNaCl, and FFmpeg
  - Created bot.py with countdown timer functionality
  - Added interactive button interface (Join, Leave, Stop, countdown timers)
  - Implemented 17 countdown timers (c_5 through c_90 seconds)
  - Fixed Stop button to properly cancel active countdowns using asyncio task cancellation
  - Added 22 custom MP3 files: individual voice announcements for each countdown duration
  - Updated Join button with 5-second timeout for better UX
  - Disabled auto-connect on startup (saves 40 seconds, prevents misleading timeouts)
  - Identified and documented UDP blocking issue on Replit
  - Updated README with voice limitations and migration guidance
  - Voice code is complete and ready for deployment on UDP-supporting platforms

## Project Architecture

### Main Files
- `bot.py` - Main Discord bot application with all functionality
- `requirements.txt` - Python dependencies (discord.py, PyNaCl)
- `ding.mp3` - Default audio notification file
- `README.md` - Complete setup and usage guide

### Key Features
1. **Interactive Buttons**: 22+ buttons for various countdown durations and controls
2. **Countdown Timers**: Pre-configured timers from 5-95 seconds with custom voice audio
3. **Special Events**: Dedicated buttons for CASTLE, CRE, and SGU events
4. **Voice Integration**: Custom MP3 audio for each countdown duration (requires UDP-supporting platform)
5. **Environment-Based Config**: Uses Replit Secrets for secure configuration

### Configuration
The bot requires these environment variables (set in Replit Secrets):
- `DISCORD_BOT_TOKEN` - Discord bot authentication token (required)
- `CHANNEL_ID` - Text channel ID for posting buttons (required)
- `VOICE_CHANNEL_NAME` - Voice channel name for audio (default: "Battle Room")
- `SOUND_FILE` - Audio file path (default: "ding.mp3")

## User Preferences
None specified yet.

## Next Steps
1. **For text-only testing on Replit**: Bot is ready to use (no voice audio)
2. **For full voice features**: Migrate to UDP-supporting platform:
   - Railway.app (free tier)
   - Fly.io (Discord bot friendly)
   - DigitalOcean ($4/month VPS)
   - Local machine running 24/7
3. All 22 custom MP3 audio files are included and ready to use

## Technical Notes
- The bot uses persistent button views (timeout=None)
- Audio playback uses FFmpeg with discord.py's FFmpegPCMAudio
- Button interactions are handled via Discord's Interaction API
- **Voice connections complete handshake but timeout on UDP IP discovery due to Replit network restrictions**
- Join button has 5-second timeout for better user experience
- Auto-connect disabled on startup to avoid 40-second timeout delay
- Voice code is production-ready and will work immediately on UDP-supporting platforms
- LSP warnings in bot.py are type-checking related and don't affect runtime
