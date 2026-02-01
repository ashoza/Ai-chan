"""
Ai-chan Discord Bot - OAuth2 Invite Link Generator
Run this script to generate an invite link for your bot!
"""

def generate_invite_link(client_id):
    """Generate Discord OAuth2 invite link with proper permissions"""
    
    # Required permissions (calculated value)
    # Send Messages (2048) + Embed Links (16384) + Read Message History (65536)
    # + Use Slash Commands (2147483648) + Manage Messages (8192)
    permissions = 2048 + 16384 + 65536 + 2147483648 + 8192
    # Total: 2147575808
    
    base_url = "https://discord.com/api/oauth2/authorize"
    params = {
        "client_id": client_id,
        "permissions": permissions,
        "scope": "bot applications.commands"
    }
    
    # Build the URL
    invite_link = f"{base_url}?client_id={params['client_id']}&permissions={params['permissions']}&scope={params['scope']}"
    
    return invite_link, permissions


def main():
    print("🎀 " + "="*60)
    print("   Ai-chan Discord Bot - OAuth2 Link Generator")
    print("="*64 + "\n")
    
    print("📝 To get your Client ID:")
    print("   1. Go to https://discord.com/developers/applications")
    print("   2. Select your Ai-chan bot application")
    print("   3. Go to 'OAuth2' → 'General'")
    print("   4. Copy the 'Client ID'\n")
    
    # Get client ID from user
    client_id = input("Enter your Bot's Client ID: ").strip()
    
    if not client_id or not client_id.isdigit():
        print("\n❌ Invalid Client ID! Please enter a valid numeric Client ID.")
        return
    
    # Generate the invite link
    invite_link, permissions = generate_invite_link(client_id)
    
    print("\n✨ " + "="*60)
    print("   YOUR BOT INVITE LINK IS READY!")
    print("="*64 + "\n")
    
    print("🔗 Invite Link:")
    print(f"   {invite_link}\n")
    
    print("📋 Permissions Included (Value: {}):\n".format(permissions))
    print("   ✅ Send Messages")
    print("   ✅ Embed Links")
    print("   ✅ Read Message History")
    print("   ✅ Use Application Commands (Slash Commands)")
    print("   ✅ Manage Messages")
    
    print("\n💡 Instructions:")
    print("   1. Copy the link above")
    print("   2. Paste it in your browser")
    print("   3. Select the server you want to add Ai-chan to")
    print("   4. Click 'Authorize'")
    print("   5. Complete the captcha")
    print("   6. Ai-chan will join your server! 🎀\n")
    
    print("⚠️  Make sure you've enabled these intents in the Discord Developer Portal:")
    print("   • Server Members Intent")
    print("   • Message Content Intent")
    print("   • Presence Intent\n")
    
    # Offer to save to file
    save = input("💾 Save this link to a file? (y/n): ").strip().lower()
    if save == 'y':
        with open('ai_chan_invite_link.txt', 'w') as f:
            f.write("🎀 Ai-chan Discord Bot Invite Link\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Invite Link:\n{invite_link}\n\n")
            f.write(f"Client ID: {client_id}\n")
            f.write(f"Permissions: {permissions}\n\n")
            f.write("Permissions Included:\n")
            f.write("- Send Messages\n")
            f.write("- Embed Links\n")
            f.write("- Read Message History\n")
            f.write("- Use Application Commands\n")
            f.write("- Manage Messages\n")
        print("✅ Saved to 'ai_chan_invite_link.txt'!")
    
    print("\n🎀 Thank you for using Ai-chan! Captain, have fun! 💙\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Cancelled by user. Goodbye, Captain!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
