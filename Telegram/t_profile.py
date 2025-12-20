from pyrogram import Client
import asyncio

async def main():
    async with Client("my_bot") as app:
        await app.set_profile_photo(photo="pp.jpg")

if __name__ == "__main__":
    asyncio.run(main())