import os

# Try to load .env automatically if python-dotenv is installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

try:
    import discord
    from discord import app_commands
    from discord.ext import commands
except ModuleNotFoundError:
    print("Módulo 'discord' não está instalado. Instale com: py -3 -m pip install -U -r requirements.txt")
    raise SystemExit(1)


class MeuPrimeiroBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.all()
        super().__init__(command_prefix="$", intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

    async def on_ready(self):
        print(f"o bot {self.user} foi ligado com sucesso")


def main():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        print("Variável de ambiente DISCORD_TOKEN não definida. Crie um arquivo .env com DISCORD_TOKEN ou exporte a variável.")
        raise SystemExit(1)

    bot = MeuPrimeiroBot()
    bot.run(token)


if __name__ == "__main__":
    main()