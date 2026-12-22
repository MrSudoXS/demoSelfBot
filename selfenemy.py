

from pyrogram import Client, filters
import json

api_id = 
api_hash = ""
def load_replies():
    with open("replies.txt", "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

replies = load_replies()

enemies = set()
reply_index = {}
mute_targets = set()

app = Client(
    "MrSudoX",
    api_id=api_id,
    api_hash=api_hash,
)


@app.on_message(filters.command("status") & filters.me)
def ping(client, message):
    message.reply('ربات آنلاینه')

@app.on_message(filters.command("setEnemy") & filters.me)
def set_enemy(client, message):
    if message.reply_to_message and message.reply_to_message.from_user:
        uid = message.reply_to_message.from_user.id
    elif len(message.command) > 1:
        user = client.get_users(message.command[1])
        uid = user.id
    else:
        message.reply(" ریپلای کن یا آیدی/یوزرنیم بده")
        return

    enemies.add(uid)
    reply_index[uid] = 0
    message.reply(f" Enemy set: {uid}")

@app.on_message(filters.command("delEnemy") & filters.me)
def del_enemy(client, message):
    if message.reply_to_message and message.reply_to_message.from_user:
        uid = message.reply_to_message.from_user.id
    elif len(message.command) > 1:
        uid = int(message.command[1])
    else:
        message.reply(" ریپلای کن یا آیدی بده")
        return

    enemies.discard(uid)
    reply_index.pop(uid, None)
    mute_targets.discard(uid)
    message.reply(f" Enemy removed: {uid}")

@app.on_message(filters.command("setMute") & filters.me)
def set_mute(client, message):
    if message.reply_to_message and message.reply_to_message.from_user:
        uid = message.reply_to_message.from_user.id
    elif len(message.command) > 1:
        user = client.get_users(message.command[1])
        uid = user.id
    else:
        message.reply(" ریپلای کن یا آیدی/یوزرنیم بده")
        return

    mute_targets.add(uid)
    message.reply(f"🔇 Mute enabled for: {uid}")

@app.on_message(filters.command("delMute") & filters.me)
def del_mute(client, message):
    if message.reply_to_message and message.reply_to_message.from_user:
        uid = message.reply_to_message.from_user.id
    elif len(message.command) > 1:
        user = client.get_users(message.command[1])
        uid = user.id
    else:
        message.reply(" ریپلای کن یا آیدی/یوزرنیم بده")
        return

    mute_targets.discard(uid)
    message.reply(f" Mute disabled for: {uid}")

@app.on_message(
    (filters.private | filters.group) &
    (filters.text | filters.caption) &
    ~filters.me
)
def auto_reply(client, message):
    if not message.from_user:
        return

    uid = message.from_user.id
    if uid not in enemies:
        return

    idx = reply_index.get(uid, 0)
    text = replies[idx]
    message.reply_text(text)

    reply_index[uid] = (idx + 1) % len(replies)

    if uid in mute_targets:
        try:
            message.delete()
        except:
            pass
app.run()
