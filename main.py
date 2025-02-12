from telethon.sync import TelegramClient, events
from telethon.tl.functions.messages import (GetDialogsRequest,
                                            SendMessageRequest,
                                            SendVoteRequest)
from telethon.tl.types import (InputPeerChannel, InputPeerChat, InputPeerEmpty,
                               InputPeerSelf, InputPeerUser)

# Замените эти значения на свои
api_id = ""
api_hash = ""
phone_number = ""

# group_username = "что-то нужное и не очень"
# group_username = "TestVote"
group_username = "22919/22"

msg_id = 12345  # ID сообщения с опросом
option = (
    b"3"  # Вариант, за который вы хотите проголосовать (например, 'A', 'B', 'C' и т.д.)
)

chat = -4616766306

client = TelegramClient("session_name", api_id, api_hash)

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
        if dialog.title == group_username:
            dialog_id = dialog.id
            print(dialog_id)
            # await client(SendMessageRequest(peer=dialog_id, message="Bot Test"))
            break

    print("Dialog_Id:", dialog_id)
    print("Chat_Id:", chat)

    # Get the last message
    @client.on(events.NewMessage(chats=dialog_id))
    async def handler(event):
        await on_new_message(client, event, dialog_id)

    await client.run_until_disconnected()


async def on_new_message(client, event, dialog_id):
    print(f"Новое сообщение от {event.chat_id}: {event.message.text}")

    print(f"Сообщение в топике {event}")

    messages = await client.get_messages(dialog_id, limit=1)
    if messages:
        last_message = messages[0]
        last_message_id = last_message.id
        print(f"Last Message ID: {last_message.id}")
    else:
        print("No messages found.")

    if event.chat_id == dialog_id:
        print("Сообщение пришло нужное кароче")
        print("Dialog_Id:", dialog_id)
    try:
        await client(
            SendVoteRequest(peer=dialog_id, msg_id=last_message_id, options=[option])
        )
        # await client(
        #     SendMessageRequest(
        #         peer=dialog_id,
        #         message="4 тема: Владислав (который Долгополов), Милена, Саша",
        #     )
        # )
        await client.send_message(
            entity=dialog_id,
            reply_to=last_message_id,
            message="4 тема: Владислав (который Долгополов), Милена, Саша",
            # message="Тестовый ответ",
        )
    except:
        print("Не голосование")


# async def main():
#     client.start()
#     async for dialog in client.iter_dialogs():
#         if dialog.name == "TestVote":
#             print(dialog.id)


with client:
    client.loop.run_until_complete(main())
