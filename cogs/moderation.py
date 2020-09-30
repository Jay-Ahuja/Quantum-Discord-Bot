import discord
from discord.ext import commands, tasks

class Moderation(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    @commands.has_role('Guild Moderator')
    async def ban(self, ctx, member: discord.Member, reason=None):
        await member.ban(reason=reason)
        print(f'Banning user {member} from server {ctx.message.guild.name}')

    @commands.command()
    @commands.has_role('Guild Moderator')
    async def kick(self, ctx, member: discord.Member, reason=None):
        await member.kick(reason=reason)
        print(f'Kicking user {member} from server {ctx.message.guild.name}')

    @commands.command()
    @commands.has_role('Guild Moderator')
    async def clear(self, ctx, amount=5):
        await ctx.channel.purge(limit=amount)

    @commands.command()
    @commands.has_role('Guild Moderator')
    async def get_server_icon_url(self, ctx):
        icon_url = ctx.guild.icon_url
        await ctx.send(f"The icon url is: {icon_url}")


def setup(client):
    client.add_cog(Moderation(client))