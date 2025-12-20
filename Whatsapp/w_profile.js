const { Client, LocalAuth } = require('whatsapp-web.js');
const fs = require('fs');
const path = require('path');
const qrcode = require('qrcode-terminal');

const client = new Client({
    authStrategy: new LocalAuth({
        dataPath: './whatsapp-session'
    }),
    puppeteer: {
        args: ['--no-sandbox', '--disable-setuid-sandbox']
    }
});

client.on('ready', async () => {
    try {
        const imagePath = path.join(__dirname, '../pp.jpg');

        if (!fs.existsSync(imagePath)) {
            throw new Error(`Profile image not found at ${imagePath}`);
        }

        // Use MessageMedia so the client receives the expected structure
        const { MessageMedia } = require('whatsapp-web.js');
        const media = MessageMedia.fromFilePath(imagePath);

        const success = await client.setProfilePicture(media);
        
        if (success) {
            console.log('Profile picture updated successfully');
        } else {
            console.log('Failed to update profile picture');
        }
    } catch (error) {
        console.error('Error:', error);
    }

    process.exit(0);
});

client.on('auth_failure', () => {
    console.log('Authentication failed');
});

client.initialize();