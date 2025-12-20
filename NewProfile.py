import subprocess
import sys

def run_telegram_profile():
    """Run the Telegram profile module"""
    try:
        subprocess.run([sys.executable, 'Telegram/t_profile.py'], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running Telegram profile: {e}")

def run_whatsapp_profile():
    """Run the WhatsApp profile module"""
    try:
        subprocess.run([sys.executable, 'Whatsapp/w_profile.py'], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running WhatsApp profile: {e}")

def main():
    """Main bot function to run both profiles"""
    print("Starting Telegram profile...")
    run_telegram_profile()
    
    print("Starting WhatsApp profile...")
    run_whatsapp_profile()
    
    print("All profiles completed!")

if __name__ == '__main__':
    main()