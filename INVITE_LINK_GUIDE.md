# 🎀 Ai-chan Bot OAuth2 Invite Link

## Quick Setup

### Step 1: Get Your Client ID
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your Ai-chan bot application
3. Go to **OAuth2** → **General**
4. Copy the **Client ID**

### Step 2: Use This Invite Link Template

Replace `YOUR_CLIENT_ID_HERE` with your actual Client ID:

```
https://discord.com/api/oauth2/authorize?client_id=YOUR_CLIENT_ID_HERE&permissions=2147575808&scope=bot%20applications.commands
```

### Step 3: What This Link Includes

**Scopes:**
- `bot` - Adds the bot to your server
- `applications.commands` - Enables slash commands

**Permissions (Value: 2147575808):**
- ✅ Send Messages (2048)
- ✅ Embed Links (16384)
- ✅ Read Message History (65536)
- ✅ Use Application Commands (2147483648)
- ✅ Manage Messages (8192)

### Step 4: Enable Required Intents

Before inviting, enable these in the Developer Portal under **Bot** settings:

1. ✅ **Presence Intent**
2. ✅ **Server Members Intent**
3. ✅ **Message Content Intent**

⚠️ These are REQUIRED for the bot to function properly!

---

## Example Links

If your Client ID is `123456789012345678`, your link would be:

```
https://discord.com/api/oauth2/authorize?client_id=123456789012345678&permissions=2147575808&scope=bot%20applications.commands
```

---

## Alternative: Use the Permission Calculator

You can also build your link manually:

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your bot
3. Go to **OAuth2** → **URL Generator**
4. Select scopes:
   - ✅ `bot`
   - ✅ `applications.commands`
5. Select permissions:
   - ✅ Send Messages
   - ✅ Embed Links
   - ✅ Read Message History
   - ✅ Use Application Commands
   - ✅ Manage Messages (optional, for message management)
6. Copy the generated URL at the bottom

---

## Python Script

Alternatively, run the included `generate_invite.py` script:

```bash
python generate_invite.py
```

This will guide you through generating a custom invite link!

---

🎀 **Ai-chan says:** Don't forget to run your bot after inviting it, Captain! 💙
