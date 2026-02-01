# 🎀 Ai-chan Discord Bot

A fully-featured Discord bot themed around miHoYo's game universe (Genshin Impact, Honkai Impact, etc.) with Ai-chan's cheerful personality!

## ✨ Features

### 🎮 Fun Commands
- **`/hello`** - Get a warm greeting from Ai-chan!
- **`/gacha`** - Roll the miHoYo-style gacha system with realistic rates (0.6% 5-star!)
- **`/element`** - Discover your Genshin Impact element (Pyro, Hydro, Electro, etc.)
- **`/region`** - Get assigned a region from Teyvat (Mondstadt, Liyue, Inazuma, etc.)
- **`/valkyrie`** - Meet a random Honkai Impact Valkyrie
- **`/daily`** - Claim your daily login rewards
- **`/quote`** - Get inspiring quotes from miHoYo characters

### ⚙️ Utility Commands
- **`/stats`** - View detailed server statistics (Admin only)
- **`/help`** - Display all available commands

### 🌟 Special Features
- **Welcome Messages** - Greets new members with miHoYo-themed embeds
- **Beautiful Embeds** - All responses use color-coded, themed embeds
- **Ai-chan Personality** - Cheerful responses with "Captain" references
- **Realistic Gacha** - Gacha rates mirror miHoYo's actual rates
- **Auto Status** - Shows "Playing in the miHoYo Universe"

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- A Discord account
- Discord Developer Portal access

### Step 1: Create Discord Bot
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and name it "Ai-chan"
3. Go to the "Bot" tab and click "Add Bot"
4. Enable these **Privileged Gateway Intents**:
   - ✅ Presence Intent
   - ✅ Server Members Intent
   - ✅ Message Content Intent
5. Copy your bot token (keep it secret!)

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install discord.py python-dotenv
```

### Step 3: Configure Bot Token
Open `ai_chan_bot.py` and replace the token line:
```python
TOKEN = "YOUR_BOT_TOKEN_HERE"  # Replace with your actual bot token
```

**Better Option:** Use environment variables
1. Create a `.env` file:
```
DISCORD_TOKEN=your_bot_token_here
```

2. Update the bot file to use dotenv:
```python
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
```

### Step 4: Invite Bot to Server
1. Go to "OAuth2" → "URL Generator" in Discord Developer Portal
2. Select scopes:
   - ✅ `bot`
   - ✅ `applications.commands`
3. Select bot permissions:
   - ✅ Send Messages
   - ✅ Embed Links
   - ✅ Read Message History
   - ✅ Use Slash Commands
   - ✅ Manage Messages (optional)
4. Copy the generated URL and open it in your browser
5. Select your server and authorize

### Step 5: Run the Bot
```bash
python ai_chan_bot.py
```

You should see:
```
🎀 Starting Ai-chan Discord Bot...
🎀 Ai-chan is online as Ai-chan#1234!
Connected to 1 servers
Synced 9 command(s)
```

## 🎨 Customization

### Add More Quotes
Edit the `quotes` list in the `/quote` command:
```python
quotes = [
    ("Your Character", "Your custom quote here!"),
    # Add more...
]
```

### Modify Gacha Rates
Adjust rates in the `/gacha` command:
```python
if roll < 0.006:  # Change 0.6% rate
    rarity = "5_star"
```

### Add New Commands
Use the slash command decorator:
```python
@bot.tree.command(name="yourcommand", description="Description here")
async def yourcommand(interaction: discord.Interaction):
    await interaction.response.send_message("Response here!")
```

## 🎀 Commands Reference

| Command | Description | Permissions |
|---------|-------------|-------------|
| `/hello` | Ai-chan greets you | Everyone |
| `/gacha` | Roll the gacha | Everyone |
| `/element` | Get your Genshin element | Everyone |
| `/region` | Get your Teyvat region | Everyone |
| `/valkyrie` | Meet a Valkyrie | Everyone |
| `/daily` | Claim daily rewards | Everyone |
| `/quote` | miHoYo character quotes | Everyone |
| `/stats` | Server statistics | Admin |
| `/help` | Command list | Everyone |

## 🔧 Troubleshooting

### Bot doesn't respond to commands
- Make sure slash commands are synced (wait a few minutes after starting)
- Check if bot has proper permissions in your server
- Verify "Message Content Intent" is enabled

### Bot goes offline immediately
- Check your bot token is correct
- Ensure you have stable internet connection
- Look for error messages in console

### Commands don't appear
- Wait up to 1 hour for Discord to sync global commands
- Try kicking and re-inviting the bot
- Use `await bot.tree.sync()` to force sync

## 📝 License

This bot is provided as-is for educational and entertainment purposes. miHoYo, Genshin Impact, and Honkai Impact are trademarks of miHoYo/HoYoverse.

## 💙 Credits

Created with love for the miHoYo community! Ai-chan says: "Captain, thank you for using this bot! ⚡"

---

**Note:** This is a fan-made bot and is not affiliated with or endorsed by miHoYo/HoYoverse.
