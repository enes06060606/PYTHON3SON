import discord
from discord.ext import commands
from discord import app_commands
import os
from dotenv import load_dotenv
from database import veritabani_kur, program_getir

# Ayarlar
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
veritabani_kur()

class Bot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # Slash komutlarını senkronize eder
        await self.tree.sync()

bot = Bot()

# --- Buton Arayüzü ---
class ProgramButonlari(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None) # Butonlar bot açık kaldığı sürece çalışır

    @discord.ui.button(label="9-A Programı", style=discord.ButtonStyle.primary, custom_id="btn_9a")
    async def buton_9a(self, interaction: discord.Interaction, button: discord.ui.Button):
        veri = program_getir("9-A")
        await interaction.response.send_message(f"**9-A Sınıfı Programı:**\n{veri}", ephemeral=True)

    @discord.ui.button(label="10-B Programı", style=discord.ButtonStyle.success, custom_id="btn_10b")
    async def buton_10b(self, interaction: discord.Interaction, button: discord.ui.Button):
        veri = program_getir("10-B")
        await interaction.response.send_message(f"**10-B Sınıfı Programı:**\n{veri}", ephemeral=True)

# --- Slash Komutu ---
@bot.tree.command(name="program", description="Ders programı butonlarını getirir.")
async def program(interaction: discord.Interaction):
    view = ProgramButonlari()
    await interaction.response.send_message("Lütfen sınıfınızı seçin:", view=view)

@bot.event
async def on_ready():
    print(f'Bot {bot.user} olarak giriş yaptı!')

bot.run(TOKEN)