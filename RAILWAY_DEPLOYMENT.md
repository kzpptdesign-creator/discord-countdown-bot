# Deploy Discord Countdown Bot to Railway

This guide will help you deploy your Discord bot to Railway.app with full voice support.

## Prerequisites

1. A [Railway.app](https://railway.app) account (free tier available)
2. Your Discord bot token
3. Your Discord channel ID
4. Git installed on your computer (or use Railway's GitHub integration)

## Step 1: Prepare Your Repository

Your project is already configured for Railway with these files:
- ✅ `Procfile` - Tells Railway to run `python bot.py`
- ✅ `runtime.txt` - Specifies Python 3.11
- ✅ `requirements.txt` - Lists Python dependencies
- ✅ `Aptfile` - Installs FFmpeg for audio support
- ✅ `railway.json` - Railway configuration
- ✅ `bot.py` - Your Discord bot code
- ✅ `audio/` - Folder with 22 WAV audio files

## Step 2: Push to GitHub (Optional but Recommended)

If you haven't already, push your code to GitHub:

```bash
# Initialize git if not already done
git init
git add .
git commit -m "Prepare Discord bot for Railway deployment"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

## Step 3: Deploy to Railway

### Option A: Deploy from GitHub (Recommended)

1. Go to [Railway.app](https://railway.app) and sign in
2. Click **"New Project"**
3. Select **"Deploy from GitHub repo"**
4. Choose your Discord bot repository
5. Railway will automatically detect your project and start building

### Option B: Deploy with Railway CLI

1. Install Railway CLI:
   ```bash
   npm install -g @railway/cli
   ```

2. Login to Railway:
   ```bash
   railway login
   ```

3. Initialize and deploy:
   ```bash
   railway init
   railway up
   ```

## Step 4: Configure Environment Variables

After deployment, add your bot credentials:

1. In your Railway project dashboard, go to **"Variables"** tab
2. Add these environment variables:
   - `DISCORD_BOT_TOKEN` = Your Discord bot token
   - `CHANNEL_ID` = Your Discord channel ID (where buttons will be posted)
   - `VOICE_CHANNEL_NAME` = Your voice channel name (default: "Battle Room")

## Step 5: Verify Deployment

1. Check the **"Deployments"** tab to see build progress
2. Once deployed, check the **"Logs"** tab
3. You should see:
   ```
   ✅ Logged in as YOUR_BOT_NAME
   📝 Target Channel ID: YOUR_CHANNEL_ID
   🔊 Voice Channel Name: Battle Room
   ✅ Buttons posted to channel successfully!
   ```

## Step 6: Test Voice Features

1. Go to your Discord server
2. Join the voice channel (e.g., "Battle Room")
3. Click the **"Join"** button in your text channel
4. The bot should join the voice channel and play a join sound! 🎉

## Features That Now Work

✅ **Voice Join/Leave** - Bot can join and leave voice channels
✅ **Audio Playback** - All 22 custom countdown voice announcements work
✅ **Countdown Timers** - c_5 through c_90 with voice audio
✅ **Special Events** - CASTLE, CRE, and SGU rally countdowns
✅ **Interactive Buttons** - Full button interface in Discord

## Troubleshooting

### Bot doesn't start
- Check **Logs** tab for error messages
- Verify `DISCORD_BOT_TOKEN` is set correctly
- Ensure your bot has proper Discord permissions

### No voice audio
- Verify `VOICE_CHANNEL_NAME` matches your Discord voice channel name
- Check bot has "Connect" and "Speak" permissions in Discord
- Ensure FFmpeg installed (check build logs for "Installing ffmpeg")

### Buttons not appearing
- Verify `CHANNEL_ID` is correct
- Bot needs "Send Messages" permission in that channel
- Check logs for connection errors

## Railway Free Tier Limits

- ✅ 500 hours/month execution time
- ✅ Enough for a Discord bot running 24/7
- ✅ Deployments from GitHub automatically redeploy on git push

## Cost Estimate

- **Free tier**: $0/month (sufficient for most Discord bots)
- **Starter plan**: $5/month (if you need more resources)

## Updating Your Bot

With GitHub integration:
1. Make changes to your code
2. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Update bot features"
   git push
   ```
3. Railway automatically detects and redeploys! 🚀

With Railway CLI:
```bash
railway up
```

## Need Help?

- Railway Docs: https://docs.railway.app
- Discord.py Docs: https://discordpy.readthedocs.io
- Railway Discord: https://discord.gg/railway

---

**Your bot is now ready for Railway deployment with full voice support!** 🎮🔊
