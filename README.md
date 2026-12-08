# Noticer

Noticer is a self-bot toolkit built using <strong>Pyrogram</strong> and web automation libraries. It lets you monitor unseen messages and update profile information across multiple social platforms (Telegram, WhatsApp, Instagram) from one place.


## 🚀 What Noticer Can Do

Noticer gives you a centralized way to:

+ Fetch unseen messages from connected messaging platforms
+ Change profile details (avatar only) across services in one action
+ Run automated monitoring tasks without needing to manually check each app

It currently supports:

### Telegram (via Pyrogram)

### WhatsApp (web-based automation)


🔧 Features

+ Noticer’s modular structure means you can plug in or customize:

+ Platform adapters for Telegram, WhatsApp, Instagram

+ Message fetching routines

+ Profile update workflows

+ Logging and output formatting

📦 Installation

Make sure you have Python 3.10+ and node installed. Then:
```
git clone https://github.com/UndrDsk0M/Noticer.git
cd Noticer
pip install -r requirements.txt
```

You might need:

+ Pyrogram (with your Telegram API keys which you can get from my telegram)

+ Web automation drivers (like Selenium or similar)

+ Valid session credentials for the platforms you intend to automate

## 🧠 Getting Started
### Telegram

1. Create a Telegram app via my.telegram.org
 to get your API ID and API Hash.

2. Put them in a config file or environment variables.

3. Run:
```
python NewMessages.py
```
## WhatsApp and Instagram

Automation uses headless or controlled browsers — make sure:

+ Browser driver (e.g., chromedriver) is installed

+ You sign in once to create a session ( when you do run the file shows you a qrcode so
  the only thin you have to do is scan the code with you cellphone 

+ Credentials are stored securely

Scripts (e.g., NewMessages.py and NewProfile.py) show how the logic works; adapt them to your flows.

## 📌 Usage

Typical workflows look like:
```
# Monitor new/unseen messages
python NewMessages.py --platform telegram

# Apply a profile update across platforms
python NewProfile.py --name "New Name" --avatar "path/to/avatar.jpg"
```

Actual arguments and flags depend on your implementation — adjust accordingly.

## 🧪 Contributing

Pull requests are welcome! If you build new platform adapters or refine automation approaches, please document them clearly and include tests where possible.

## ⚠️ Warning

Social platforms generally have strict rules against bots and automated accounts, especially actions performed without user interaction. Running self-bots on services like WhatsApp or Instagram:

Can lead to permanent bans

Violates Terms of Service

May expose your account data

Use Noticer responsibly — primarily for education, security research, or self-hosted systems.

## 📄 License

Include your license here (MIT, GPL, etc.). If none yet, consider adding one so others know how they’re allowed to use your code.

## License

This project is licensed under the [MIT License](LICENSE).
