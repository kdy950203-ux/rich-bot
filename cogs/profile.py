import discord

from discord.ext import commands
from discord import app_commands

from database.database import get_user


class Profile(commands.Cog):

    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(
        name="프로필",
        description="내 정보를 확인합니다"
    )
    async def profile(
        self,
        interaction: discord.Interaction
    ):

        user = get_user(
            interaction.user.id
        )

        embed = discord.Embed(
            title="🌱 리치 프로필"
        )

        embed.add_field(
            name="레벨",
            value=user[1]
        )

        embed.add_field(
            name="경험치",
            value=user[2]
        )

        embed.add_field(
            name="골드",
            value=user[3]
        )

        await interaction.response.send_message(
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(
        Profile(bot)
    )