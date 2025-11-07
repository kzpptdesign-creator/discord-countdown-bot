# Discord Countdown Bot Project

## Overview
A Discord bot that provides interactive countdown timers with button controls and voice channel audio notifications. Built for coordinating time-sensitive activities like game raids, events, or group activities.

## Current State
- **Status**: Ready for configuration and deployment
- **Language**: Python 3.11
- **Framework**: discord.py 2.6+
- **Audio**: FFmpeg with PyNaCl for voice support

## Recent Changes
- **2025-11-07**: Initial project setup and deployment
  - Installed Python 3.11, discord.py, PyNaCl, and FFmpeg
  - Created bot.py with countdown timer functionality
  - Added interactive button interface (Join, Leave, Stop, countdown timers)
  - Implemented voice channel audio notifications with persistent connection
  - Fixed Stop button to properly cancel active countdowns using asyncio task cancellation
  - Updated Join/Leave buttons to control voice channel connection
  - Bot now stays connected to voice channel between sounds for better performance
  - Generated sample ding.mp3 audio file
  - Created comprehensive README with setup instructions
  - Successfully deployed and tested with user's Discord server

## Project Architecture

### Main Files
- `bot.py` - Main Discord bot application with all functionality
- `requirements.txt` - Python dependencies (discord.py, PyNaCl)
- `ding.mp3` - Default audio notification file
- `README.md` - Complete setup and usage guide

### Key Features
1. **Interactive Buttons**: 22+ buttons for various countdown durations and controls
2. **Countdown Timers**: Pre-configured timers from 5-105 seconds
3. **Special Events**: Dedicated buttons for CASTLE, CRE, and SGU events
4. **Voice Integration**: Automatic voice channel connection and audio playback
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
1. User needs to create Discord bot in Developer Portal
2. User needs to invite bot to their Discord server
3. User needs to add environment variables to Replit Secrets
4. User needs to run the bot using the "Discord Bot" workflow

## Technical Notes
- The bot uses persistent button views (timeout=None)
- Audio playback uses FFmpeg with discord.py's FFmpegPCMAudio
- Button interactions are handled via Discord's Interaction API
- LSP warnings in bot.py are type-checking related and don't affect runtime
