import asyncio
import os
import time
from aiohttp import web
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = 31044885
API_HASH = "56d4d3f253557490e28491cb45bc03cd"
STRING_SESSION = (
    "1AZWarzsBuxvJIvGCxw6GUVADDz-Uhpo9mw_XB7hIVV8x9zY9wc9dlQiQRph8_SNXon_vlC1p-"
    "7ILHAu6b0pslrkaqJ1H8X-XQZcWppZDIUgHR-A4VyLOY9dkZymRZovlK9SIOSeUFBN9Ibwb0Iu"
    "8yJN5lELXVSygn_laaX0DLWQWSh-JSghZV1nQUdLs0R-ksulvTyFIxafxNUn1o-VJuC2oSfoeK"
    "z8nOtdPj3lVjpvwM2EBl1RgrkwN90FuydIqbm8-guwrb4RMK4OZPGPagvnTa-vhLD8FwP6pgVK"
    "1kfl6hJ_2EUvKwqkhCOUUij-1YTrQO1k1I_0Dxck2g3JNBH0z86s5Pac="
)
PORT = int(os.environ.get("PORT", 8080))

REPLY_TEXT = (
    "Режим АФК активирован.\n\n"
    "Я временно отошел от дел и экранов. Сообщения дойдут, а вот ответ может прийти "
    "как через 1 минуту, так и через 1 месяц — как совпадет с моментом, когда я "
    "снова открою Telegram.\n\n"
    "Без обид, если буду молчать.\n\n"
    "Автоответчик (By Omaziv)"
)

COOLDOWN_SECONDS = 86400
last_replied = {}

client = TelegramClient(StringSession(STRING_SESSION), API_ID, API_HASH)


@client.on(events.NewMessage(incoming=True))
async def auto_reply_handler(event):
    if not event.is_private:
        return

    sender = await event.get_sender()
    if not sender or sender.bot or sender.is_self:
        return

    user_id = event.sender_id
    now = time.time()

    if user_id in last_replied and (now - last_replied[user_id]) < COOLDOWN_SECONDS:
        return

    last_replied[user_id] = now
    await event.reply(REPLY_TEXT)


async def handle_ping(request):
    return web.Response(text="Userbot is running 24/7")


async def start_web_server():
    app = web.Application()
    app.router.add_get("/", handle_ping)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", PORT)
    await site.start()


async def main():
    await start_web_server()
    await client.start()
    print("Юзербот успешно запущен и слушает сообщения...")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
