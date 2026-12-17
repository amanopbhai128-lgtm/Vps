import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot Online: {bot.user}")

@bot.command(name="commands")
async def help_command(ctx):
    await ctx.send(
        "**BOT COMMANDS**\n"
        "`!ping` - Bot latency\n"
        "`!commands` - Commands list\n"
        "`!server` - Server info\n"
        "`!userinfo` - User information\n"
        "`!avatar` - Avatar\n"
        "`!clear 5` - Clear messages\n"
        "`!say Hello` - Send message"
    )

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! {round(bot.latency * 1000)}ms")

@bot.command()
async def server(ctx):
    g = ctx.guild
    await ctx.send(
        f"Server: {g.name}\nMembers: {g.member_count}"
    )

@bot.command()
async def userinfo(ctx):
    m = ctx.author
    await ctx.send(
        f"User: {m}\nID: {m.id}\nJoined: {m.joined_at}"
    )

@bot.command()
async def avatar(ctx):
    await ctx.send(ctx.author.display_avatar.url)

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int):
    if amount < 1 or amount > 50:
        return await ctx.send("Choose 1 to 50 messages.")
    await ctx.channel.purge(limit=amount + 1)

@bot.command()
@commands.has_permissions(manage_messages=True)
async def say(ctx, *, message):
    await c
