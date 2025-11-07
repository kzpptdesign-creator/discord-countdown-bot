import discord
from discord.ext import commands
from discord.ui import Button, View
import wavelink
import asyncio
import os

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID", "0"))
VOICE_CHANNEL_NAME = os.getenv("VOICE_CHANNEL_NAME", "Battle Room")
SOUND_FILE = os.getenv("SOUND_FILE", "ding.mp3")

LAVALINK_HOST = os.getenv("LAVALINK_HOST", "us1.lavalink.creavite.co")
try:
    LAVALINK_PORT = int(os.getenv("LAVALINK_PORT", "20080"))
except (ValueError, TypeError):
    print("⚠️ LAVALINK_PORT is invalid, using default: 20080")
    LAVALINK_PORT = 20080

LAVALINK_PASSWORD = os.getenv("LAVALINK_PASSWORD", "auto.creavite.co")
LAVALINK_SSL = os.getenv("LAVALINK_SSL", "false").lower() == "true"

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True
bot = commands.Bot(command_prefix="!", intents=intents)

active_countdowns = {}


class CountdownView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(Button(label="Join", style=discord.ButtonStyle.green, custom_id="join"))
        self.add_item(Button(label="Leave", style=discord.ButtonStyle.red, custom_id="leave"))
        self.add_item(Button(label="Stop", style=discord.ButtonStyle.danger, custom_id="stop"))
        for t in [5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,90]:
            self.add_item(Button(label=f"c_{t}", style=discord.ButtonStyle.blurple, custom_id=f"c_{t}"))
        self.add_item(Button(label="_CASTLE-refill-in", style=discord.ButtonStyle.blurple, custom_id="castle"))
        self.add_item(Button(label="_CRE-RALLY", style=discord.ButtonStyle.blurple, custom_id="cre"))
        self.add_item(Button(label="_SGU-rally", style=discord.ButtonStyle.blurple, custom_id="sgu"))


async def play_sound(guild, sound_file=None):
    vc: wavelink.Player = guild.voice_client
    if not vc or not vc.connected:
        return
    
    if sound_file is None:
        sound_file = SOUND_FILE
    
    if not os.path.exists(sound_file):
        print(f"❌ Sound file '{sound_file}' not found.")
        return
    
    try:
        track = await wavelink.Playable.search(f"file://{os.path.abspath(sound_file)}")
        if not track:
            print(f"⚠️ Could not load audio file: {sound_file}")
            return
        
        await vc.play(track[0] if isinstance(track, list) else track)
        
        while vc.playing:
            await asyncio.sleep(0.5)
        
    except Exception as e:
        print(f"⚠️ Error while playing sound: {e}")


async def run_countdown(guild, seconds):
    try:
        countdown_audio = f"c_{seconds}.mp3"
        await play_sound(guild, countdown_audio)
        
        await asyncio.sleep(seconds)
        
        channel = discord.utils.get(guild.text_channels, id=CHANNEL_ID)
        if channel:
            await channel.send(f"✅ Time's up for {seconds} seconds countdown!")
        await play_sound(guild)
        
    except asyncio.CancelledError:
        channel = discord.utils.get(guild.text_channels, id=CHANNEL_ID)
        if channel:
            await channel.send(f"🛑 Countdown cancelled!")
        print(f"Countdown for {seconds} seconds was cancelled")
        raise
    finally:
        if guild.id in active_countdowns:
            del active_countdowns[guild.id]


@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    print(f"📝 Target Channel ID: {CHANNEL_ID}")
    print(f"🔊 Voice Channel Name: {VOICE_CHANNEL_NAME}")
    print(f"🔔 Sound File: {SOUND_FILE}")
    
    nodes = [wavelink.Node(
        uri=f"{'https' if LAVALINK_SSL else 'http'}://{LAVALINK_HOST}:{LAVALINK_PORT}",
        password=LAVALINK_PASSWORD
    )]
    
    try:
        await wavelink.Pool.connect(nodes=nodes, client=bot, cache_capacity=100)
        print(f"✅ Connected to Lavalink server: {LAVALINK_HOST}:{LAVALINK_PORT}")
    except Exception as e:
        print(f"❌ Failed to connect to Lavalink: {e}")
        print(f"⚠️ Voice features will not work without Lavalink connection")
    
    if CHANNEL_ID == 0:
        print("❌ CHANNEL_ID not set. Please set the CHANNEL_ID environment variable.")
        return
    
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        await channel.send("Control buttons posted successfully.")
        await channel.send("Controls for wos countdown:", view=CountdownView())
        print("✅ Buttons posted to channel successfully!")
        
        voice_channel = discord.utils.get(channel.guild.voice_channels, name=VOICE_CHANNEL_NAME)
        if voice_channel:
            try:
                print(f"🔊 Attempting to join voice channel: {VOICE_CHANNEL_NAME}")
                vc: wavelink.Player = await voice_channel.connect(cls=wavelink.Player)
                print(f"✅ Connected to voice channel: {VOICE_CHANNEL_NAME}")
                await asyncio.sleep(1)
                await play_sound(channel.guild, "join.mp3")
                print(f"🔊 Played join.mp3 successfully")
            except Exception as e:
                print(f"⚠️ Failed to auto-join voice: {type(e).__name__}: {e}")
        else:
            print(f"❌ Voice channel '{VOICE_CHANNEL_NAME}' not found.")
    else:
        print(f"❌ Channel not found. Check CHANNEL_ID: {CHANNEL_ID}")


@bot.event
async def on_interaction(interaction: discord.Interaction):
    cid = interaction.data.get("custom_id")

    if cid and cid.startswith("c_"):
        seconds = int(cid.split("_")[1])
        
        if interaction.guild.id in active_countdowns:
            await interaction.response.send_message("⚠️ A countdown is already running. Press Stop to cancel it first.", ephemeral=True)
            return
        
        await interaction.response.send_message(f"⏰ Countdown started for {seconds} seconds!", ephemeral=False)
        
        task = asyncio.create_task(run_countdown(interaction.guild, seconds))
        active_countdowns[interaction.guild.id] = task

    elif cid == "join":
        voice_channel = discord.utils.get(interaction.guild.voice_channels, name=VOICE_CHANNEL_NAME)
        if not voice_channel:
            await interaction.response.send_message(f"❌ Voice channel '{VOICE_CHANNEL_NAME}' not found.", ephemeral=True)
            return

        await interaction.response.send_message(f"🔊 Joining {voice_channel.name}...", ephemeral=True)
        try:
            vc: wavelink.Player = await voice_channel.connect(cls=wavelink.Player)
            print(f"✅ Connected to voice channel: {voice_channel.name}")
            await asyncio.sleep(1)
            await play_sound(interaction.guild, "join.mp3")
            await interaction.followup.send(f"✅ Joined {voice_channel.name}!", ephemeral=True)
        except Exception as e:
            print(f"❌ Failed to connect to voice: {e}")
            await interaction.followup.send(f"❌ Failed to join voice channel: {e}", ephemeral=True)
    
    elif cid == "leave":
        vc: wavelink.Player = interaction.guild.voice_client
        if vc:
            await play_sound(interaction.guild, "leave.mp3")
            await vc.disconnect()
            await interaction.response.send_message("👋 Left voice channel!", ephemeral=True)
        else:
            await interaction.response.send_message("⚠️ Not in a voice channel.", ephemeral=True)
    elif cid == "stop":
        if interaction.guild.id in active_countdowns:
            task = active_countdowns[interaction.guild.id]
            task.cancel()
            await interaction.response.send_message("🛑 Countdown stopped.", ephemeral=False)
            await play_sound(interaction.guild)
        else:
            await interaction.response.send_message("⚠️ No active countdown to stop.", ephemeral=True)

    elif cid == "castle":
        await interaction.response.send_message("🏰 CASTLE refill countdown triggered!", ephemeral=False)
        await play_sound(interaction.guild, "CASTLE-refill-in.mp3")
    elif cid == "cre":
        await interaction.response.send_message("🚀 CRE rally countdown triggered!", ephemeral=False)
        await play_sound(interaction.guild, "CRE-RALLY.mp3")
    elif cid == "sgu":
        await interaction.response.send_message("🧭 SGU rally countdown triggered!", ephemeral=False)
        await play_sound(interaction.guild)


if __name__ == "__main__":
    if not TOKEN:
        print("❌ DISCORD_BOT_TOKEN environment variable is not set!")
        print("Please add your Discord Bot Token to the Secrets.")
    else:
        bot.run(TOKEN)
