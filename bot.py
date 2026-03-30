import discord
from discord.ext import commands
from discord.ui import View, Button

TOKEN = "8623613447:AAEps-WzErvqVw0baX8r0Y7ZuFT4jgPfLzE"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


class MainView(View):
    def __init__(self):
        super().__init__(timeout=None)

        self.add_item(Button(label="Старт / Start", style=discord.ButtonStyle.primary, custom_id="start"))
        self.add_item(Button(label="Тарифы PC", style=discord.ButtonStyle.secondary, custom_id="pc"))
        self.add_item(Button(label="PS5 Тарифы", style=discord.ButtonStyle.secondary, custom_id="ps5"))
        self.add_item(Button(label="Акции / Promoții", style=discord.ButtonStyle.success, custom_id="promo"))
        self.add_item(Button(label="Контакты / Contact", style=discord.ButtonStyle.danger, custom_id="contact"))


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command()
async def start(ctx):
    await ctx.send("Выберите опцию / Alegeți opțiunea:", view=MainView())


@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.type == discord.InteractionType.component:
        cid = interaction.data["custom_id"]

        if cid == "start":
            text = (
                "Добро пожаловать!\n"
                "Bine ați venit!\n\n"
                "Выберите нужный раздел.\n"
                "Alegeți secțiunea dorită."
            )

        elif cid == "pc":
            text = (
                "💻 Тарифы PC:\n"
                "25 лей / час\n"
                "75 лей - пакет (3+1)\n"
                "140 лей - пакет (6+2)\n"
                "110 лей - ночной пакет (23:00–07:00)\n\n"
                "💻 Tarife PC:\n"
                "25 lei / oră\n"
                "75 lei - pachet (3+1)\n"
                "140 lei - pachet (6+2)\n"
                "110 lei - pachet de noapte (23:00–07:00)"
            )

        elif cid == "ps5":
            text = (
                "🎮 Playstation 5:\n"
                "Зал - 50 лей / час\n"
                "150 лей - пакет (3+1)\n\n"
                "VIP - 60 лей / час\n"
                "180 лей - пакет (3+1)\n\n"
                "🎮 Playstation 5:\n"
                "Sală - 50 lei / oră\n"
                "150 lei - pachet (3+1)\n\n"
                "VIP - 60 lei / oră\n"
                "180 lei - pachet (3+1)"
            )

        elif cid == "promo":
            text = (
                "🔥 Акции:\n"
                "PS5 зал - 100 лей (2+1)\n"
                "PS5 VIP - 120 лей (2+1)\n"
                "110 лей - ночной пакет + напиток\n"
                "Cashback 50%: 300 лей → +150 лей\n"
                "Акция действует с 18 марта до 5 апреля!\n\n"
                "🔥 Promoții:\n"
                "PS5 sală - 100 lei (2+1)\n"
                "PS5 VIP - 120 lei (2+1)\n"
                "110 lei - noapte + băutură\n"
                "Cashback 50%: 300 lei → +150 lei\n"
                "Promoția este valabilă între 18 martie și 5 aprilie!"
            )

        elif cid == "contact":
            text = (
                "📍 Адрес: Alba Iulia 1/1\n"
                "📞 Телефон: +37378605005\n\n"
                "📍 Adresă: Alba Iulia 1/1\n"
                "📞 Telefon: +37378605005"
            )

        await interaction.response.send_message(text, ephemeral=True)


bot.run(TOKEN)
