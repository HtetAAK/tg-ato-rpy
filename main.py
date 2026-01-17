import asyncio
from telethon import TelegramClient, events

# မင်းရဲ့ API Info
api_id = 34161821
api_hash = '3dd5383dd490e4b00011453cfd55ce8c'

# arkar_session.session ဖိုင်က ဒီ Code နဲ့ အတူတူရှိနေရမယ်
client = TelegramClient('arkar_session', api_id, api_hash)

reply_message = """ကျွန်တော်က Arkar ရဲ့ AI လက်ထောက်ပါ။ 🤖
အခု Arkar က အနားယူနေပါတယ်။ 🤒 
အရေးကြီးတာရှိရင် စာချန်ခဲ့ပါ၊ သူနိုးတာနဲ့ ကျွန်တော် အကြောင်းကြားပေးပါ့မယ်။"""

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    if event.is_private:
        await event.reply(reply_message)
        print(f"Replied to {event.chat_id}")

async def run_bot():
    await client.start()
    print("Bot is now online on Koyeb!")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(run_bot())
