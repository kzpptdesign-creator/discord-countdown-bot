# Discord Countdown Bot Project

## Overview
A Discord bot that provides interactive countdown timers with button controls and voice channel audio notifications. Built for coordinating time-sensitive activities like game raids, events, or group activities.

## Current State
- **Status**: ✅ Fully functional on Replit (text + voice features working!)
- **Language**: Python 3.11
- **Framework**: discord.py 2.6+ with wavelink 3.4.1
- **Audio Engine**: Local Lavalink v4.0.8 server (bypasses UDP restrictions)
- **Audio Format**: OGG/Opus files (22 custom voice announcements)
- **Solution**: Lavalink handles voice connection via WebSocket, eliminating UDP dependency

## Recent Changes
- **2025-11-07**: Voice feature implementation via Lavalink
  - **Phase 1**: Initial bot setup
    - Installed Python 3.11, discord.py, PyNaCl, and FFmpeg
    - Created bot.py with countdown timer functionality
    - Added interactive button interface (Join, Leave, Stop, countdown timers)
    - Implemented 17 countdown timers (c_5 through c_90 seconds)
    - Added 22 custom MP3 files: individual voice announcements for each countdown duration
  - **Phase 2**: Lavalink integration (bypassed UDP restrictions)
    - Installed Java (GraalVM 19.0.2) for Lavalink server
    - Downloaded and configured Lavalink v4.0.8 JAR
    - Created application.yml with local/HTTP sources (disabled YouTube to avoid prefix conflicts)
    - Set up Lavalink server workflow on port 8080
    - Updated bot.py to use wavelink library and connect to localhost:8080
    - Changed from Playable.search() to Pool.fetch_tracks() for local file loading
  - **Phase 3**: Audio format conversion
    - Converted all 22 MP3 files to OGG/Opus format using FFmpeg
    - Updated all audio references in bot.py to use .ogg files
    - Successfully tested voice join and audio playback
  - **Result**: ✅ Voice features now fully functional on Replit!

## Project Architecture

### Main Files
- `bot.py` - Main Discord bot application with all functionality
- `requirements.txt` - Python dependencies (discord.py, PyNaCl, wavelink)
- `Lavalink.jar` - Lavalink v4.0.8 audio server
- `application.yml` - Lavalink server configuration
- `*.ogg` - 22 OGG/Opus audio files for countdown announcements
- `README.md` - Complete setup and usage guide

### Key Features
1. **Interactive Buttons**: 22+ buttons for various countdown durations and controls
2. **Countdown Timers**: Pre-configured timers from 5-95 seconds with custom voice audio
3. **Special Events**: Dedicated buttons for CASTLE, CRE, and SGU events
4. **Voice Integration**: Custom OGG/Opus audio for each countdown via Lavalink
5. **Environment-Based Config**: Uses Replit Secrets for secure configuration

### Configuration
The bot requires these environment variables (set in Replit Secrets):
- `DISCORD_BOT_TOKEN` - Discord bot authentication token (required)
- `CHANNEL_ID` - Text channel ID for posting buttons (required)
- `VOICE_CHANNEL_NAME` - Voice channel name for audio (default: "Battle Room")
- `SOUND_FILE` - Audio file path (default: "ding.ogg")
- Lavalink connection settings are hardcoded in bot.py (localhost:8080)

## User Preferences
None specified yet.

## Next Steps
1. ✅ Bot is fully functional on Replit with voice features!
2. Test all countdown timers with voice announcements
3. Optional: Customize voice announcements by replacing .ogg files
4. Optional: Add more countdown durations or special events

## Technical Notes
- The bot uses persistent button views (timeout=None)
- Voice playback uses Lavalink server (WebSocket-based, no UDP required)
- Button interactions are handled via Discord's Interaction API
- **Lavalink runs locally on port 8080 (port 443 not available in Replit workflows)**
- Audio format: OGG/Opus used instead of MP3 (Lavalink can stream OGG via HTTP without native decoders)
- Design choice: Disabled YouTube source in Lavalink to prevent search prefix issues
- Important: Use `wavelink.Pool.fetch_tracks()` for local files (doesn't add ytmsearch: prefix)
- Lavalink config: Only 'local' and 'http' sources enabled, password: "youshallnotpass"
- Join button has 5-second timeout for better user experience
- Auto-connect disabled on startup to avoid unnecessary voice join
- LSP warnings in bot.py are type-checking related and don't affect runtime
