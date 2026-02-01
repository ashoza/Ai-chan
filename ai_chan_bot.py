import discord
from discord.ext import commands
from discord import app_commands
import random
import asyncio
from datetime import datetime
import json

# Bot setup with intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Ai-chan's personality responses
AI_CHAN_GREETINGS = [
    "Ai-chan is here, Captain! ⚡",
    "Ara ara~ Looking for Ai-chan? Here I am! 💙",
    "Captain! Ready for adventure? ✨",
    "Honkai energy detected! Oh wait, it's just you, Captain~ 🎀"
]

AI_CHAN_FAREWELLS = [
    "See you soon, Captain! Don't forget to do your dailies! 💫",
    "Ai-chan will be waiting! Take care~ 💙",
    "Until next time! May the gacha gods bless you! 🌟",
    "Bye bye Captain! Remember to rest too! ⚡"
]

# miHoYo game data
GENSHIN_ELEMENTS = ["Pyro", "Hydro", "Electro", "Cryo", "Anemo", "Geo", "Dendro"]
GENSHIN_REGIONS = ["Mondstadt", "Liyue", "Inazuma", "Sumeru", "Fontaine", "Natlan", "Snezhnaya"]
HONKAI_VALKYRIES = ["Kiana", "Mei", "Bronya", "Himeko", "Seele", "Fu Hua", "Durandal", "Elysia"]

GACHA_ITEMS = {
    "5_star": ["✨ Legendary Character", "⭐ Limited 5-Star Weapon", "🌟 Exclusive Outfit"],
    "4_star": ["💎 4-Star Character", "⚔️ 4-Star Weapon", "🎨 Character Skin"],
    "3_star": ["🗡️ 3-Star Weapon", "📖 Enhancement Material", "💰 Mora Bundle"]
}

@bot.event
async def on_ready():
    print(f'🎀 Ai-chan is online as {bot.user}!')
    print(f'Connected to {len(bot.guilds)} servers')
    
    # Sync slash commands
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(f"Failed to sync commands: {e}")
    
    # Set bot status
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.playing,
            name="in the miHoYo Universe | /help"
        )
    )

@bot.event
async def on_member_join(member):
    """Welcome new members with miHoYo flair"""
    channel = member.guild.system_channel
    if channel:
        embed = discord.Embed(
            title="🎀 Welcome, New Captain!",
            description=f"Ai-chan welcomes **{member.mention}** to **{member.guild.name}**!",
            color=discord.Color.blue(),
            timestamp=datetime.utcnow()
        )
        if member.display_avatar:
            embed.set_thumbnail(url=member.display_avatar.url)
        embed.add_field(
            name="✨ Getting Started",
            value="Use `/help` to see what Ai-chan can do!\nMay your gacha luck be blessed! 🌟",
            inline=False
        )
        embed.set_footer(text="Brought to you by Ai-chan 💙")
        await channel.send(embed=embed)

# SLASH COMMANDS

@bot.tree.command(name="hello", description="Ai-chan greets you!")
async def hello(interaction: discord.Interaction):
    greeting = random.choice(AI_CHAN_GREETINGS)
    embed = discord.Embed(
        title="💙 Ai-chan Says Hello!",
        description=greeting,
        color=discord.Color.blue()
    )
    embed.set_thumbnail(url=bot.user.display_avatar.url) # type: ignore
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="gacha", description="Roll the miHoYo gacha! Test your luck!")
async def gacha(interaction: discord.Interaction):
    await interaction.response.defer()
    
    # Gacha rates (miHoYo style)
    roll = random.random()
    
    if roll < 0.006:  # 0.6% for 5-star
        rarity = "5_star"
        color = discord.Color.gold()
        rarity_name = "⭐⭐⭐⭐⭐ LEGENDARY"
    elif roll < 0.057:  # 5.1% for 4-star
        rarity = "4_star"
        color = discord.Color.purple()
        rarity_name = "⭐⭐⭐⭐ RARE"
    else:  # 94.3% for 3-star
        rarity = "3_star"
        color = discord.Color.light_gray()
        rarity_name = "⭐⭐⭐ COMMON"
    
    item = random.choice(GACHA_ITEMS[rarity])
    
    # Create dramatic reveal
    embed = discord.Embed(
        title="🎰 Gacha Roll!",
        description="*Ai-chan is pulling your wish...*",
        color=discord.Color.blue()
    )
    message = await interaction.followup.send(embed=embed)
    
    await asyncio.sleep(2)
    
    # Reveal result
    result_embed = discord.Embed(
        title="✨ Gacha Result!",
        description=f"**{interaction.user.mention}** obtained:",
        color=color
    )
    result_embed.add_field(name=rarity_name, value=f"# {item}", inline=False)
    result_embed.set_footer(text="Ai-chan's Gacha System 💙 | May the gacha gods bless you!")
    
    if message:
        await message.edit(embed=result_embed) # type: ignore

@bot.tree.command(name="element", description="Discover your Genshin Impact element!")
async def element(interaction: discord.Interaction):
    user_element = random.choice(GENSHIN_ELEMENTS)
    
    element_colors = {
        "Pyro": discord.Color.red(),
        "Hydro": discord.Color.blue(),
        "Electro": discord.Color.purple(),
        "Cryo": discord.Color.from_rgb(150, 200, 255),
        "Anemo": discord.Color.teal(),
        "Geo": discord.Color.gold(),
        "Dendro": discord.Color.green()
    }
    
    element_emojis = {
        "Pyro": "🔥",
        "Hydro": "💧",
        "Electro": "⚡",
        "Cryo": "❄️",
        "Anemo": "🌪️",
        "Geo": "🪨",
        "Dendro": "🌿"
    }
    
    embed = discord.Embed(
        title=f"{element_emojis[user_element]} Your Genshin Element!",
        description=f"**{interaction.user.mention}**, Ai-chan has determined your element is **{user_element}**!",
        color=element_colors[user_element]
    )
    embed.set_thumbnail(url=interaction.user.display_avatar.url)
    embed.set_footer(text="Powered by Ai-chan's Vision Analysis 💙")
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="region", description="Get assigned a Genshin Impact region!")
async def region(interaction: discord.Interaction):
    user_region = random.choice(GENSHIN_REGIONS)
    
    embed = discord.Embed(
        title="🗺️ Your Teyvat Region!",
        description=f"**{interaction.user.mention}** belongs to **{user_region}**!",
        color=discord.Color.blue()
    )
    embed.add_field(
        name="Welcome Home!",
        value=f"You are now a proud citizen of {user_region}! ✨",
        inline=False
    )
    embed.set_thumbnail(url=interaction.user.display_avatar.url)
    embed.set_footer(text="Ai-chan's Regional Assignment System 💙")
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="valkyrie", description="Meet a random Honkai Impact Valkyrie!")
async def valkyrie(interaction: discord.Interaction):
    valkyrie = random.choice(HONKAI_VALKYRIES)
    
    embed = discord.Embed(
        title="⚔️ Honkai Impact Valkyrie",
        description=f"Ai-chan introduces you to **{valkyrie}**!",
        color=discord.Color.red()
    )
    embed.add_field(
        name="✨ Valkyrie Info",
        value=f"{valkyrie} is ready for battle against the Honkai!",
        inline=False
    )
    embed.set_footer(text="Hyperion Database | Ai-chan 💙")
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="daily", description="Check your daily login rewards!")
async def daily(interaction: discord.Interaction):
    rewards = [
        "60 Primogems 💎",
        "10,000 Mora 💰",
        "5 Hero's Wit 📖",
        "3 Mystic Enhancement Ore ⚔️",
        "1 Fragile Resin ⚡",
        "2 Intertwined Fate 🎫"
    ]
    
    daily_reward = random.choice(rewards)
    
    embed = discord.Embed(
        title="📅 Daily Login Reward!",
        description=f"**{interaction.user.mention}** claimed today's reward!",
        color=discord.Color.gold()
    )
    embed.add_field(name="🎁 Today's Reward", value=f"# {daily_reward}", inline=False)
    embed.add_field(
        name="✨ Come back tomorrow!",
        value="Don't forget to claim your daily rewards with Ai-chan!",
        inline=False
    )
    embed.set_footer(text="Ai-chan's Daily Reward System 💙")
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="quote", description="Get an inspiring miHoYo quote!")
async def quote(interaction: discord.Interaction):
    quotes = [
        ("Kiana Kaslana", "I'll never give up, no matter what!"),
        ("Zhongli", "Osmanthus wine tastes the same as I remember..."),
        ("Raiden Shogun", "Eternity stretches time into infinity."),
        ("Venti", "Wouldn't gliding be faster?"),
        ("Elysia", "All the lovely things in this world are for you~"),
        ("Nahida", "Knowledge is the great equalizer."),
        ("Ai-chan", "Captain! Let's do our best together! 💙"),
        ("Paimon", "Emergency food?! Paimon is NOT emergency food!"),
        ("Diluc", "Justice is a word that only the strong can define."),
        ("Seele", "The butterfly will spread its wings soon...")
    ]
    
    character, quote_text = random.choice(quotes)
    
    embed = discord.Embed(
        title="💬 miHoYo Quote",
        description=f"*\"{quote_text}\"*",
        color=discord.Color.blue()
    )
    embed.set_author(name=f"— {character}")
    embed.set_footer(text="Ai-chan's Quote Collection 💙")
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="stats", description="View server statistics!")
@app_commands.checks.has_permissions(manage_guild=True)
async def stats(interaction: discord.Interaction):
    guild = interaction.guild
    
    if not guild:
        await interaction.response.send_message("❌ This command can only be used in a server!", ephemeral=True)
        return
    
    embed = discord.Embed(
        title=f"📊 {guild.name} Statistics",
        description="Ai-chan's server analysis!",
        color=discord.Color.blue(),
        timestamp=datetime.utcnow()
    )
    
    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
    
    embed.add_field(name="👥 Total Members", value=str(guild.member_count), inline=True)
    embed.add_field(name="📝 Text Channels", value=str(len(guild.text_channels)), inline=True)
    embed.add_field(name="🔊 Voice Channels", value=str(len(guild.voice_channels)), inline=True)
    embed.add_field(name="🎭 Roles", value=str(len(guild.roles)), inline=True)
    embed.add_field(name="😊 Emojis", value=str(len(guild.emojis)), inline=True)
    embed.add_field(name="🎨 Server Boost", value=f"Level {guild.premium_tier}", inline=True)
    embed.add_field(name="👑 Owner", value=guild.owner.mention if guild.owner else "Unknown", inline=True)
    embed.add_field(name="📅 Created", value=guild.created_at.strftime("%B %d, %Y"), inline=True)
    
    embed.set_footer(text="Ai-chan's Analytics 💙")
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="help", description="See all of Ai-chan's commands!")
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🎀 Ai-chan's Command Guide",
        description="Here are all the commands Ai-chan can help you with, Captain!",
        color=discord.Color.blue()
    )
    
    embed.add_field(
        name="🎮 Fun Commands",
        value=(
            "`/hello` - Get a greeting from Ai-chan!\n"
            "`/gacha` - Roll the miHoYo gacha!\n"
            "`/element` - Discover your Genshin element\n"
            "`/region` - Get your Teyvat region\n"
            "`/valkyrie` - Meet a Honkai Valkyrie\n"
            "`/daily` - Claim daily rewards\n"
            "`/quote` - Get inspiring quotes"
        ),
        inline=False
    )
    
    embed.add_field(
        name="⚙️ Utility Commands",
        value=(
            "`/stats` - View server statistics (Admin)\n"
            "`/help` - Show this help message"
        ),
        inline=False
    )
    
    embed.set_footer(text="Ai-chan is here to help! 💙 | Made with love from miHoYo Universe")
    if bot.user and bot.user.display_avatar:
        embed.set_thumbnail(url=bot.user.display_avatar.url)
    
    await interaction.response.send_message(embed=embed)

# ERROR HANDLING

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("❌ Ai-chan doesn't recognize that command! Try `/help` to see available commands!")
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Captain, you don't have permission to use that command!")
    else:
        await ctx.send(f"❌ Oops! An error occurred: {str(error)}")

# RUN BOT

if __name__ == "__main__":
    print("🎀 Starting Ai-chan Discord Bot...")
    print("⚠️  Make sure to replace 'YOUR_BOT_TOKEN_HERE' with your actual Discord bot token!")
    
    TOKEN = "INSERT_YA_TOKEN_HERE"
    
    try:
        bot.run(TOKEN)
    except Exception as e:
        print(f"❌ Error starting bot: {e}")
        print("Make sure you've set your bot token correctly!")