# Discord Countdown Bot

A Discord bot that manages countdown timers with interactive button controls and voice channel audio notifications. Perfect for coordinating game events, raids, or any time-sensitive activities!

## Features

- **Interactive Button Controls**: Easy-to-use buttons for starting countdowns
- **Multiple Countdown Timers**: Pre-configured buttons for 5-95 second countdowns
- **Special Task Buttons**: Dedicated buttons for CASTLE refill, CRE rally, and SGU rally events
- **Voice Channel Audio**: Custom voice announcements for each countdown duration
- **Text Notifications**: Posts countdown completion messages to your designated channel

## ⚠️ Important: Voice Limitations on Replit

**Discord voice connections require UDP**, which Replit blocks by design. This means:

- ✅ **All buttons work perfectly** (text notifications, countdown logic)
- ❌ **Voice audio will NOT play** on Replit (connection times out)

### Solutions:

1. **Deploy to a UDP-supporting platform** (recommended):
   - **Railway.app** - Free tier, supports voice ✅
   - **Fly.io** - Discord bot friendly ✅
   - **DigitalOcean** - $4/month VPS ✅
   - **Your own computer** - Run 24/7 ✅

2. **Use Replit for testing only** and deploy elsewhere for voice features

The bot code is fully functional and ready to use on any platform that supports UDP connections!

## Setup Instructions

### 1. Create a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click **"New Application"** and give it a name
3. Go to the **"Bot"** section in the left sidebar
4. Click **"Add Bot"**
5. Under **"Privileged Gateway Intents"**, enable:
   - ✅ Message Content Intent
   - ✅ Server Members Intent
   - ✅ Presence Intent
6. Click **"Reset Token"** and copy your bot token (you'll need this for step 3)

### 2. Invite the Bot to Your Server

1. In the Developer Portal, go to **"OAuth2"** → **"URL Generator"**
2. Under **"Scopes"**, select:
   - ✅ `bot`
   - ✅ `applications.commands`
3. Under **"Bot Permissions"**, select:
   - ✅ Send Messages
   - ✅ Read Messages/View Channels
   - ✅ Connect (for voice)
   - ✅ Speak (for voice)
4. Copy the generated URL at the bottom and open it in your browser
5. Select your server and authorize the bot

### 3. Configure Environment Variables

You need to set up the following environment variables in Replit Secrets:

1. Click the **"Secrets"** tab (lock icon) in the left sidebar
2. Add these secrets:

| Key | Description | Example |
|-----|-------------|---------|
| `DISCORD_BOT_TOKEN` | Your Discord bot token from step 1 | `MTIzNDU2Nzg5MDEyMzQ1Njc4OQ.GhIjKl...` |
| `CHANNEL_ID` | The text channel ID where buttons will appear | `123456789012345678` |
| `VOICE_CHANNEL_NAME` | Name of the voice channel for audio | `Battle Room` |
| `SOUND_FILE` | Audio file to play (optional) | `ding.mp3` |

#### How to Get Channel ID:

1. Enable Developer Mode in Discord:
   - User Settings → Advanced → Developer Mode (toggle on)
2. Right-click on your text channel → Copy ID
3. Paste the ID as the `CHANNEL_ID` value

### 4. Upload Custom Audio (Optional)

The bot comes with a default `ding.mp3` file. To use your own:

1. Upload your audio file (MP3 format recommended) to the root directory
2. Update the `SOUND_FILE` environment variable with your filename

### 5. Run the Bot

Click the **"Run"** button at the top of Replit, and the bot will:
1. Connect to Discord
2. Post the control buttons to your specified channel
3. Wait for button interactions

## Usage

Once the bot is running, you'll see buttons in your Discord channel:

### Control Buttons
- **Join** - Mark yourself as joined (sends ephemeral message)
- **Leave** - Mark yourself as left (sends ephemeral message)
- **Stop** - Stop countdown and play notification sound

### Countdown Buttons
- **c_5** through **c_95** - Start countdowns for 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, or 95 seconds
  - Each countdown has its own custom voice announcement (e.g., c_5.mp3, c_10.mp3, etc.)
  - Plays custom voice audio at start (when deployed on UDP-supporting platform)
  - Waits for the specified duration
  - Plays ding.mp3 and posts notification when complete

### Special Task Buttons
- **_CASTLE-refill-in** - Trigger CASTLE refill event
- **_CRE-RALLY** - Trigger CRE rally event
- **_SGU-rally** - Trigger SGU rally event

## Troubleshooting

### Bot doesn't connect
- Verify your `DISCORD_BOT_TOKEN` is correct
- Make sure the bot is invited to your server
- Check that all required intents are enabled in the Developer Portal

### Buttons don't appear
- Verify `CHANNEL_ID` is correct (right-click channel → Copy ID)
- Make sure the bot has "Send Messages" and "View Channel" permissions

### No audio in voice channel
- Verify `VOICE_CHANNEL_NAME` matches your voice channel name exactly (case-sensitive)
- Make sure the bot has "Connect" and "Speak" permissions
- Ensure the `ding.mp3` file exists in the project directory

### "Already connected" errors
- The bot can only be in one voice channel at a time per server
- Wait for the current audio to finish, or restart the bot

## Technical Details

- **Language**: Python 3.11
- **Library**: discord.py 2.6+
- **Audio**: FFmpeg with PyNaCl
- **Hosting**: Replit

## License

Free to use and modify for your Discord server!
