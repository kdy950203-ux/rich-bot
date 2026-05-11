import discord
from discord.ext import commands
from dotenv import load_dotenv

import os

from database.database import init_db


load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

intents = discord.Intents.all()


class RichBot(commands.Bot):

    def __init__(self):

        super().__init__(
            command_prefix="!",
            intents=intents
        )


    async def setup_hook(self):

        init_db()

        await self.load_extension(
            "cogs.profile"
        )

        await self.load_extension(
            "cogs.party"
        )

        await self.tree.sync()

        print("슬래시 동기화 완료")


bot = RichBot()


@bot.event
async def on_ready():

    print(
        f"{bot.user} 로그인 완료!"
    )


bot.run(TOKEN)