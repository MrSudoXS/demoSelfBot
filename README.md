# Telegram Auto Reply Bot

A simple Telegram userbot built with **Pyrogram** that automatically replies to selected users with predefined messages.

## Features

- **Auto Reply:** Automatically responds to selected users.
- **Enemy Management:** Add or remove users from the auto-reply list.
- **Sequential Replies:** Sends messages from `replies.txt` in order and loops back to the beginning.
- **Auto Delete:** Deletes incoming messages from selected users after replying.
- **User Management:** Supports replying to a message or providing a username/user ID.
- **Status Command:** Check whether the bot is online.

## Requirements

- Python 3.10+
- Pyrogram
- Telegram API ID and API Hash

## Installation

Clone the repository:

```bash
git clone https://github.com/MrSudoXS/demoSelfBot.git
cd demoSelfBot
```

Install dependencies:

```bash
pip install pyrogram tgcrypto
```

## Configuration

Set your Telegram API credentials in the Python file:

##line 6 - 7 for Your api id and your api hash 

Add your desired replies, one message per line

## Commands

| Command | Description |
|---|---|
| `.status` | Check bot status |
| `.setEnemy` | Add a user to the auto-reply list |
| `.delEnemy` | Remove a user from the auto-reply list |
| `.setMute` | Enable automatic message deletion for a user |
| `.delMute` | Disable automatic message deletion for a user |

Commands support replying to a user's message or providing their username/user ID, where supported by the command.

## Usage

Start the userbot:

```bash
python main.py
```

On the first launch, Pyrogram will ask you to authenticate your Telegram account.

Once authenticated, the userbot will automatically reply to messages sent by users added to the enemy list.

## Notes

- This project uses a Telegram user account session.
- User settings and reply indexes are stored in memory and reset when the application restarts.
- `replies.txt` must contain at least one non-empty message.
- Keep your API credentials and session files private.
- Use automatic message deletion responsibly.

## License

MIT
