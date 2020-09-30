import discord
from discord.ext import commands, tasks
from itertools import cycle

class Events(commands.Cog):
    def __init__(self, client):
        self.client = client
    

    @commands.Cog.listener()
    async def on_ready(self):
        print('Quantum is ready')


    @commands.Cog.listener()
    async def on_member_join(self, member : discord.member):
        channel = self.client.get_channel(753818530062794802)
        embed = discord.Embed(
            title = f"{member} has joined the server!",
            description = f"Welcome to the server, {member.mention}!",
            color = discord.Color.purple()
        )

        embed.set_thumbnail(url= member.avatar_url)
        embed.set_footer(icon_url= 'https://cdn.discordapp.com/icons/753722912552517782/9154346751d9607284016b9b509a002e.webp?size=1024', text = "Ginlang Discord Server")
        await channel.send(embed=embed)
        await member.send('Thanks for joining the Guild Discord! Enjoy your stay!')

    @commands.Cog.listener()
    async def on_member_remove(self, member : discord.member):
        channel = self.client.get_channel(753818530062794802)
        embed = discord.Embed(
            title = f"Goodbye, {member}",
            description = f"It was was an honor, {member}",
            color = discord.Color.red()
        )
        embed.set_thumbnail(url = member.avatar_url)
        embed.set_footer(icon_url = 'https://cdn.discordapp.com/icons/753722912552517782/9154346751d9607284016b9b509a002e.webp?size=1024', text = "Ginlang Discord Server")
        await channel.send(embed=embed)

def setup(client):
    client.add_cog(Events(client))