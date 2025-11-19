import asyncio
import time
from random import randint

from telethon.sync import TelegramClient, events
from telethon.tl.functions.messages import (GetDialogsRequest,
                                            GetStickerSetRequest,
                                            SendMessageRequest,
                                            SendVoteRequest)
from telethon.tl.types import (InputPeerChannel, InputPeerChat, InputPeerEmpty,
                               InputPeerSelf, InputPeerUser)
from telethon.types import InputStickerSetID

from sercets import settings

# Замените эти значения на свои
api_id = settings.API_ID
api_hash = settings.API_HASH
phone_number = settings.PHONE_NUMBER

# group_username = "что-то нужное и не очень"
# group_username = "TestVote"
chat_username = settings.CHAT_USERNAME

msg_id = 12345  # ID сообщения с опросом

chat = 1232076882

client = TelegramClient('session_name', api_id, api_hash)

dialog_id = None


async def main():
    client.start()

    result = await client(
        GetDialogsRequest(
            offset_date=None,
            offset_id=0,
            offset_peer=InputPeerEmpty(),
            limit=100,
            hash=0,
        )
    )

    for dialog in result.chats:
        if dialog.title == chat_username:
            dialog_id = dialog.id
            print(dialog_id)
            # await client(SendMessageRequest(peer=dialog_id, message="Bot Test"))
            break

    # Get the last message
    @client.on(events.NewMessage(chats=1232076882))
    async def handler(event):
        await on_new_message(client, event, dialog_id)

    # await get_last_message(chat_id=1232076882)
    # await spam_xuilu(chat_id=1232076882)
    await spamovaya_bomba(chat_id=8155260556, speed=1)


async def spam_xuilu(chat_id: int):
    try:
        sticker_set = await client(
            GetStickerSetRequest(
                stickerset=InputStickerSetID(
                    id=1985518270899290119, access_hash=4466817708931364701
                ),
                hash=0,
            )
        )
        for i in range(10):
            await client.send_file(
                chat_id,
                sticker_set.documents[randint(0, len(sticker_set.documents) - 1)],
            )
            time.sleep(0.5)
    except Exception as ex:
        print(ex)


async def spamovaya_bomba(chat_id: int, speed: int):
    try:
        sticker_set = await client(
            GetStickerSetRequest(
                stickerset=InputStickerSetID(
                    id=1985518270899290119, access_hash=4466817708931364701
                ),
                hash=0,
            )
        )
        sent_messages = []
        for i in range(20):
            message = await client.send_file(
                chat_id,
                sticker_set.documents[randint(0, len(sticker_set.documents) - 1)],
            )
            sent_messages.append(message)

        time.sleep(2)
        n = len(sent_messages)
        middle = n // 2
        delay = speed * 0.05

        await sent_messages[middle].delete()
        await asyncio.sleep(delay)

        for offset in range(1, middle + 1):
            # Справа от центра
            if middle + offset < n:
                await sent_messages[middle + offset].delete()
                await asyncio.sleep(delay)

            # Слева от центра
            if middle - offset >= 0:
                await sent_messages[middle - offset].delete()
                await asyncio.sleep(delay)

    except Exception as ex:
        print(ex)


async def get_last_message(chat_id: int):
    """Получает последнее сообщение из чата при запуске"""

    try:
        # Получаем последнее сообщение
        async for message in client.iter_messages(chat_id, limit=1):
            if message:
                print('=' * 20)
                # print(f'{message.text or "sticker" if message.sticker else "хз"}')
                print(f'{message.text or message.sticker or "хз"}')
                print(f'sender: {message.sender.first_name}')
            else:
                print('В чате нет сообщений')

        return None

    except Exception as e:
        print(f'Ошибка при получении последнего сообщения: {e}')
        return None


async def on_new_message(client, event, dialog_id):
    print(f'Новое сообщение от {event.chat_id}: {event.message.text}')

    print(f'Сообщение в топике {event}')

    messages = await client.get_messages(dialog_id, limit=1)
    if messages:
        last_message = messages[0]
        last_message_id = last_message.id
        print(f'Last Message ID: {last_message.id}')
    else:
        print('No messages found.')

    return


with client:
    client.loop.run_until_complete(main())
