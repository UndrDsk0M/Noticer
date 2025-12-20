from pyrogram import Client
import sqlite3

app = Client("my_bot")
connection = sqlite3.connect("data.db")

cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS Telegram (
    user_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    username TEXT,
    last_message_id INTEGER
)
""")

async def get_last_message(client: Client, chat_id: int):
    try:
        async for message in client.get_chat_history(chat_id, limit=1):
            return message
    except Exception as e:
        print(f"Error fetching message: {e}")
        return None

async def main():
    async with app:
        cursor.execute("SELECT * FROM Telegram")
        rows = cursor.fetchall()
        chats_number = 0
        new_messages = []
        
        # Default: do not save to database unless table is empty
        save_to_database = False
        if not rows:
            save_to_database = True
            print("No records found in the database.")

        async for d in app.get_dialogs():
            if str(d.chat.type) == "ChatType.PRIVATE" and str(d.chat.first_name) != "None":
                chats_number += 1
                last_msg = await get_last_message(app, chat_id=d.chat.id)
                theChat = (d.chat.first_name, d.chat.last_name, d.chat.username, d.chat.id, int(last_msg.id))
                
                if save_to_database:
                    print(f"Saving chat to database: {theChat}")
                    cursor.execute("INSERT OR IGNORE INTO Telegram (user_id, first_name, last_name, username, last_message_id) VALUES (?, ?, ?, ?, ?)", (theChat[3], theChat[0], theChat[1], theChat[2], theChat[4]))
                    connection.commit()
                else:
                    for r in rows:
                        if r[0] == d.chat.id:
                            if r[4] != int(last_msg.id):
                                new_messages.append((f"{d.chat.first_name} {d.chat.last_name}({d.chat.username})", last_msg.text, int(last_msg.id)))
                                print((f"{d.chat.first_name} {d.chat.last_name}({d.chat.username})", last_msg.text, int(last_msg.id)))
                                cursor.execute("UPDATE Telegram SET last_message_id = ? WHERE user_id = ?", (int(last_msg.id), d.chat.id))
                                connection.commit()

                            break
        print(chats_number)

if __name__ == "__main__":
    app.run(main())
    connection.close()