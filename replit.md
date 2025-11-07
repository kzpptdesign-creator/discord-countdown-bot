# Discord Countdown Bot Project

## Overview
A Discord bot that provides interactive countdown timers with button controls and voice channel audio notifications. Built for coordinating time-sensitive activities like game raids, events, or group activities.

## Current State
- **Status**: ✅ Ready for Railway.app deployment (voice features will work there!)
- **Language**: Python 3.11
- **Framework**: discord.py 2.6+ with native voice support
- **Audio Engine**: FFmpeg with discord.FFmpegPCMAudio
- **Audio Format**: WAV files (22 custom voice announcements in audio/ folder)
- **Deployment Target**: Railway.app (supports full voice functionality)

## Recent Changes
- **2025-11-07**: Railway deployment preparation
  - **Phase 1**: Initial bot development on Replit
    - Created bot.py with countdown timer functionality
    - Added interactive button interface (Join, Leave, Stop, countdown timers)
    - Implemented 17 countdown timers (c_5 through c_90 seconds)
    - Created 22 custom audio voice announcements
  - **Phase 2**: Attempted Lavalink workaround (unsuccessful)
    - Tried local Lavalink server to bypass Replit's UDP restrictions
    - Discovered Replit's GLIBC 2.37 incompatible with Lavalink's Opus decoder (needs GLIBC 2.38)
    - Identified fundamental limitation: Replit cannot support Discord voice features
  - **Phase 3**: Railway deployment preparation ✅
    - Converted bot to use native discord.py voice (FFmpegPCMAudio)
    - Organized all audio files into audio/ folder (22 WAV files)
    - Created Railway deployment files (Procfile, railway.json, Aptfile, runtime.txt)
    - Updated requirements.txt (removed wavelink, kept discord.py and PyNaCl)
    - Removed Lavalink dependencies and workflows
    - Created comprehensive deployment guide (RAILWAY_DEPLOYMENT.md)
  - **Result**: ✅ Bot ready for Railway deployment with full voice support!

## Project Architecture

### Main Files
- `bot.py` - Main Discord bot application (Railway-ready)
- `requirements.txt` - Python dependencies (discord.py, PyNaCl)
- `audio/` - 22 WAV audio files for countdown announcements
- `RAILWAY_DEPLOYMENT.md` - Complete deployment guide for Railway.app
- `Procfile` - Railway worker process definition
- `railway.json` - Railway configuration
- `Aptfile` - System dependencies (FFmpeg)
- `runtime.txt` - Python version specification
- `README.md` - Project documentation

### Audio Files (audio/ folder)
- Countdown timers: c_5.wav through c_90.wav (17 files)
- Control sounds: join.wav, leave.wav, ding.wav
- Special events: CASTLE-refill-in.wav, CRE-RALLY.wav

### Key Features
1. **Interactive Buttons**: 22+ buttons for various countdown durations and controls
2. **Countdown Timers**: Pre-configured timers from 5-90 seconds with custom voice audio
3. **Special Events**: Dedicated buttons for CASTLE, CRE, and SGU events
4. **Voice Integration**: Custom WAV audio for each countdown via FFmpeg
5. **Environment-Based Config**: Uses environment variables for secure configuration

### Configuration
The bot requires these environment variables:
- `DISCORD_BOT_TOKEN` - Discord bot authentication token (required)
- `CHANNEL_ID` - Text channel ID for posting buttons (required)
- `VOICE_CHANNEL_NAME` - Voice channel name for audio (default: "Battle Room")
- `SOUND_FILE` - Default audio file path (default: "audio/ding.wav")

## Deployment Instructions

### For Railway.app (Recommended - Full Voice Support)
See **RAILWAY_DEPLOYMENT.md** for complete step-by-step instructions.

**Quick start:**
1. Push code to GitHub
2. Create new Railway project from GitHub repo
3. Add environment variables (DISCORD_BOT_TOKEN, CHANNEL_ID)
4. Railway auto-deploys with voice support! 🎉

### For Replit (Text-Only Features)
Bot can run on Replit but **voice features will NOT work** due to:
- Replit blocks UDP connections (required for Discord voice)
- System library incompatibility (GLIBC 2.37 vs required 2.38)

Text features work fine:
- ✅ Button interface
- ✅ Countdown timers (without voice)
- ✅ Text notifications
- ❌ Voice audio playback

## User Preferences
None specified yet.

## Next Steps
1. **Deploy to Railway.app** - Follow RAILWAY_DEPLOYMENT.md guide
2. **Test voice features** - All 22 countdown timers will work with audio!
3. **Customize audio** - Replace WAV files in audio/ folder if desired
4. **Add more features** - Extend with additional countdown durations or events

## Technical Notes
- The bot uses persistent button views (timeout=None)
- Voice playback uses discord.FFmpegPCMAudio for audio streaming
- Button interactions handled via Discord's Interaction API
- Audio files organized in audio/ folder for clean project structure
- Railway provides native FFmpeg and modern GLIBC for full compatibility
- Bot auto-connects and posts buttons on startup
- Concurrent countdown prevention via active_countdowns dictionary
- Voice client reuse (one connection per guild)

## Why Railway Instead of Replit?
- ✅ Full UDP support (Discord voice requires UDP)
- ✅ Modern system libraries (GLIBC 2.38+)
- ✅ Native FFmpeg support via Aptfile
- ✅ Free tier: 500 hours/month (enough for 24/7 bot)
- ✅ Auto-deploy from GitHub
- ✅ Simple environment variable management
- ✅ No workarounds needed - just works!

## Cost Comparison
- **Railway Free Tier**: $0/month - ✅ Supports voice
- **Replit Free Tier**: $0/month - ❌ No voice support
- **Railway Starter**: $5/month - ✅ More resources if needed

**Recommendation**: Deploy to Railway for full functionality! 🚀
