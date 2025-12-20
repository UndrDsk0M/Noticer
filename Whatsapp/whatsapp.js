// export NVM_DIR="$HOME/.var/app/com.visualstudio.code/config/nvm"
// [ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"


console.log("Starting Whatsapp Client...");

const { Client, LocalAuth } = require('whatsapp-web.js');
const qrcode = require('qrcode-terminal');

const client = new Client({
    authStrategy: new LocalAuth({
        dataPath: './whatsapp-session'
    }),
    puppeteer: {
        args: ['--no-sandbox', '--disable-setuid-sandbox']
    }
});

client.on('qr', qr => {
    qrcode.generate(qr, { small: true });
});

// Get all chats and filter for unread ones
client.on('ready', async () => {
    const chats = await client.getChats();
    const unreadChats = chats.filter(chat => chat.unreadCount > 0);
    
    let newMessages = [];
    for (const chat of unreadChats) {
        // Get last message in each unread chat
        const messages = await chat.fetchMessages({ limit: 1 });
        if (messages.length > 0) {
            const msg = messages[0];
            newMessages.push([chat.name, msg.body]);
            console.log(`${chat.name} ${msg.body} `);
        }
    }
    process.exit(0);
});

client.initialize();
