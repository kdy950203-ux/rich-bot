import discord

from discord.ext import commands
from discord import app_commands

from database.loa_api import get_character_info


SUPPORT_CLASSES = [
    "바드",
    "도화가",
    "홀리나이트"
]


RAID_INFO = {
    "익아브": (6, 2),
    "익기르": (6, 2),
    "성당": (3, 1),
    "세르카": (3, 1),
    "종막": (3, 1),

    "4막": (3, 1),
    "3막": (3, 1)
}


party_data = {}

current_raid = "레이드"
dealer_max = 6
support_max = 2


class RaidSelectView(
    discord.ui.View
):

    @discord.ui.select(
        placeholder="레이드를 선택하세요",
        options=[
            discord.SelectOption(
                label=raid
            )
            for raid in RAID_INFO.keys()
        ]
    )
    async def select_raid(
        self,
        interaction: discord.Interaction,
        select: discord.ui.Select
    ):

        global current_raid
        global dealer_max
        global support_max


        current_raid = (
            select.values[0]
        )


        dealer_max, support_max = (
            RAID_INFO[
                current_raid
            ]
        )


        await interaction.response.send_modal(
            NicknameModal()
        )


class JoinModal(
    discord.ui.Modal,
    title="참가 캐릭터 입력"
):

    nickname = discord.ui.TextInput(
        label="닉네임 입력"
    )


    def __init__(
        self,
        party_view
    ):

        super().__init__()

        self.party_view = party_view


    async def on_submit(
        self,
        interaction: discord.Interaction
    ):

        user_id = interaction.user.id


        if user_id in party_data:

            await interaction.response.send_message(
                "이미 참가했습니다.",
                ephemeral=True
            )

            return


        info = get_character_info(
            self.nickname.value
        )


        if not info:

            await interaction.response.send_message(
                "캐릭터를 찾을 수 없습니다.",
                ephemeral=True
            )

            return


        party_data[
            user_id
        ] = info


        embed = create_party_embed()


        await interaction.response.edit_message(
            embed=embed,
            view=self.party_view
        )


class PartyView(
    discord.ui.View
):

    def __init__(
        self,
        owner_id
    ):

        super().__init__(
            timeout=None
        )

        self.owner_id = owner_id


    @discord.ui.button(
        label="⚔ 참가"
    )
    async def join_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        await interaction.response.send_modal(
            JoinModal(
                self
            )
        )


    @discord.ui.button(
        label="❌ 취소"
    )
    async def cancel_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        user_id = interaction.user.id


        if user_id in party_data:

            del party_data[
                user_id
            ]


        embed = create_party_embed()


        await interaction.response.edit_message(
            embed=embed,
            view=self
        )


    @discord.ui.button(
        label="🔒 마감"
    )
    async def close_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        if interaction.user.id != self.owner_id:

            await interaction.response.send_message(
                "공대장만 가능합니다.",
                ephemeral=True
            )

            return


        for item in self.children:

            item.disabled = True


        await interaction.response.edit_message(
            view=self
        )


def create_party_embed():

    dealer_list = []
    support_list = []


    for user in party_data.values():

        line = (
            f'{user["name"]} | '
            f'{user["job"]} | '
            f'{user["level"]}'
        )


        if user["job"] in SUPPORT_CLASSES:

            support_list.append(
                line
            )

        else:

            dealer_list.append(
                line
            )


    embed = discord.Embed(
        title=f"🔥 {current_raid} 모집"
    )


    embed.add_field(
        name=f"딜러 ({len(dealer_list)}/{dealer_max})",
        value="\n".join(
            dealer_list
        ) or "없음",
        inline=False
    )


    embed.add_field(
        name=f"서포터 ({len(support_list)}/{support_max})",
        value="\n".join(
            support_list
        ) or "없음",
        inline=False
    )


    return embed


class NicknameModal(
    discord.ui.Modal,
    title="공대장 캐릭터 입력"
):

    nickname = discord.ui.TextInput(
        label="닉네임 입력"
    )


    async def on_submit(
        self,
        interaction: discord.Interaction
    ):

        info = get_character_info(
            self.nickname.value
        )


        if not info:

            await interaction.response.send_message(
                "캐릭터를 찾을 수 없습니다.",
                ephemeral=True
            )

            return


        party_data.clear()


        party_data[
            interaction.user.id
        ] = info


        embed = create_party_embed()


        await interaction.response.send_message(
            embed=embed,
            view=PartyView(
                interaction.user.id
            )
        )


class Party(
    commands.Cog
):

    def __init__(
        self,
        bot
    ):

        self.bot = bot


    @app_commands.command(
        name="모집",
        description="레이드 모집"
    )
    async def party(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.send_message(
            "레이드를 선택해주세요.",
            view=RaidSelectView(),
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        Party(bot)
    )