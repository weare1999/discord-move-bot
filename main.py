import os
import sys

# Attempt to import discord; install if not present
try:
    import discord
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "discord.py"])
    import discord

# Environment variable for bot token (set this in Replit secrets)
TOKEN = os.environ.get("DISCORD_BOT_TOKEN")
# Name of the voice channel to move
CHANNEL_NAME_TO_MOVE = "新しい部屋を作る"

# Set up intents
intents = discord.Intents.default()
intents.guilds = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user} (ID: {client.user.id})")

@client.event
async def on_guild_channel_create(channel: discord.abc.GuildChannel):
    # Only handle voice channel creation
    if isinstance(channel, discord.VoiceChannel):
        category = channel.category
        if category:
            # Find the target channel by name within the same category
            target = None
            for ch in category.voice_channels:
                if ch.name == CHANNEL_NAME_TO_MOVE:
                    target = ch
                    break
            if target:
                try:
                    # Move target channel to bottom position (last in category)
                    await target.edit(position=channel.position + 1)

                    print(f"Moved '{target.name}' to bottom of '{category.name}'")
                except Exception as e:
                    print(f"Failed to move channel: {e}")


def main():
    if not TOKEN:
        raise RuntimeError("Missing DISCORD_BOT_TOKEN environment variable. Set it in Replit secrets.")
    client.run(TOKEN)


if __name__ == "__main__":
    main()
