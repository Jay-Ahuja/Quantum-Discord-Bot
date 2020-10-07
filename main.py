from mcuuid.api import GetPlayerData
import json
import os
import requests
import discord
from discord.ext import commands, tasks
import sys
import time

from hypixelapi import hypixelapi
hypixelapi = hypixelapi.HypixelAPI('e7e39236-d544-4c3b-b43c-7ba21a353bab')
client = commands.Bot(command_prefix = '/')
client.remove_command('help')
# Returns a players Hypixel Stats

gitignorethis = json.load(open('gitignorethis.json'))
token = gitignorethis['token']



@client.command()
async def stats(ctx, name):
    def get_rank(playername):
        url = f"https://api.hypixel.net/player?key=e7e39236-d544-4c3b-b43c-7ba21a353bab&name={name}"
        res = requests.get(url)
        data = res.json()
        if data["player"] is None:
            return None
        if "newPackageRank" in data["player"]:
            rank = (data["player"]["newPackageRank"])  # A player's rank (excluding MVP++) is stored under"rank" in "newPackageRank".
            if rank == 'MVP_PLUS':
                if "monthlyPackageRank" in data["player"]:  # This category only exists for users who have bought MVP++ at least once
                    mvp_plus_plus = (
                    data["player"]["monthlyPackageRank"])  # MVP++ is stored separately under "monthlyPackageRank"
                    if mvp_plus_plus == "NONE":
                        return ('[MVP+]')
                    else:
                        return ("[MVP++]")
                else:
                    return ("[MVP+]")
            elif rank == 'MVP':
                return ('[MVP]')
            elif rank == 'VIP_PLUS':
                return ('VIP+')
            elif rank == 'VIP':
                return ('[VIP]')
        else:

            return ('Default')
    def get_status():
        player = GetPlayerData(name)
        if player.valid is True:
            uuid = player.uuid
        response = requests.get(f'https://api.hypixel.net/status?key=e7e39236-d544-4c3b-b43c-7ba21a353bab&uuid={uuid}')
        datap = response.json()
        if datap['session']['online'] == False:
            return "Offline"
        else:
            return "Online"


    embed = discord.Embed(
        title = f"{name}'s stats",
        description = f"Here are {name}'s stats:\nhttps://plancke.io/hypixel/player/stats/{name}",
        color = discord.Color.blue()
    )

    embed.set_thumbnail(url = f'https://minotar.net/helm/{name}/100.png')
    embed.set_footer(icon_url = ctx.author.avatar_url, text = f"Requested by {ctx.author.name}")
    embed.add_field(name = 'Rank', value = get_rank(name) , inline=True)
    embed.add_field(name = 'Status', value = get_status(), inline=True)
    await ctx.send(embed=embed)


@client.command()
async def skin(ctx, username : str):
    emb = discord.Embed(name = f"{username}'s Skin", color = discord.Color.blue())
    emb.set_image(url = f'https://minotar.net/body/{username}/100.png')
    emb.add_field(name = "Download Skin", value = f'https://minotar.net/download/{username}')
    await ctx.send(embed=emb)
# HI THER
# @client.command()
# async def guild(ctx, name : str):
#     player = GetPlayerData(name)
#     if player.valid is True:
#         fuuid = player.uuid
#         name = player.username
    
#     url = f"https://api.hypixel.net/guild?key=e7e39236-d544-4c3b-b43c-7ba21a353bab&player={fuuid}"
#     res = requests.get(url)
#     gdata = res.json()
#     gname = gdata["guild"]["name"]
#     gtag = gdata["guild"]["tag"]
#     gexp = gdata["guild"]["exp"]

#     for member in gdata["guild"]["members"]:
#         if member["uuid"] == fuuid:
#             print(member["uuid"])

    
@client.command()
async def hypixel(ctx):
    emb = discord.Embed(
        name = "Hypixel Info",
        color = discord.Color.blue()
    )

    emb.add_field(name = "Player Count", value = hypixelapi.get_player_count(), inline = True)
    emb.add_field(name = "More coming soon", value = 'yeS')

    await ctx.send(embed=emb)



@client.command()
async def help(ctx, category='default'):
    category = category.title()
    """Pulls up the help menu"""
    if category == "Default":
        embed = discord.Embed(
            
        title = "Quantum's command list",
        description = "Bot is still in the making! More commands will be added!",
        color = discord.Color.green()
    )
        
        embed.set_thumbnail(url = 'https://cdn.discordapp.com/avatars/753717566349901895/ae608261348f5b9bdd12503af93ac06f.png?size=128')
        embed.set_footer(icon_url = ctx.author.avatar_url, text = f"Requested by {ctx.author.name}")
        embed.add_field(name = ':balloon: Fun', value = '`/help Fun`', inline=True)
        embed.add_field(name = ':crossed_swords: Moderation', value = '`/help Moderation`', inline=True)
        embed.add_field(name = ':smile: Member', value = '`/help Member`', inline=True)
        embed.add_field(name = ':computer: Developer', value = '`/help Developer`', inline=True)
        embed.add_field(name = ':robot: Reddit', value = '`/help Reddit`', inline=True)
        embed.add_field(name = ':camera: Picture', value = '`/help Picture`', inline=True)
        embed.add_field(name = ':flushed: Nudes', value = '**DO NOT USE THIS COMMAND UNDER ANY CIRCUMSTANCES! THIS IS FOR OWNERS ONLY**\n`Usage: /nudes`', inline=True)
        await ctx.send(embed=embed)

    elif category == "Fun":
        embed = discord.Embed(
            title = ':balloon: Fun Commands',
            description = 'All commands of the "Fun" category',
            color = discord.Color.teal()
        )

        embed.set_thumbnail(url = 'https://cdn.discordapp.com/avatars/753717566349901895/ae608261348f5b9bdd12503af93ac06f.png?size=128')
        embed.set_footer(icon_url = ctx.author.avatar_url, text = f"Requested by {ctx.author.name}")
        embed.add_field(name = 'Ship', value = 'Ship 2 people together and see how they do!\n`Usage: /ship <person1> <person2>`\n', inline = True)
        embed.add_field(name = 'Gay Scanner', value = 'Scan a person on how gay they are!\n`Usage: /gay <person>\naliases: gay-scanner, gayscanner, gay, howgay`', inline = False )
        await ctx.send(embed=embed)

    elif category == "Moderation":
        embed = discord.Embed(
            title = ':crossed_swords: Moderation',
            description = 'All commands for server Moderators',
            color = discord.Color.red()
        )

        embed.set_thumbnail(url = 'https://cdn.discordapp.com/avatars/753717566349901895/ae608261348f5b9bdd12503af93ac06f.png?size=128')
        embed.set_footer(icon_url = ctx.author.avatar_url, text = f"Requested by {ctx.author.name}")
        embed.add_field(name = 'Ban', value = 'Ban a person from the server\n`Usage: /ban <person> <reason>`', inline = True)
        embed.add_field(name = 'Kick', value = 'Kick a person from the server\n`Usage: /kick <person> <reason>`', inline = False)
        embed.add_field(name = 'Clear', value = 'Clear a certain amount of message from a channel\n`Usage: /clear <amount>`', inline = False)
        await ctx.send(embed=embed)
    elif category == "Member":
        embed = discord.Embed(
            title = ':smile: Member',
            description = 'All commands for server Members',
            color = discord.Color.blue()
        )

        embed.set_thumbnail(url = 'https://cdn.discordapp.com/avatars/753717566349901895/ae608261348f5b9bdd12503af93ac06f.png?size=128')
        embed.set_footer(icon_url = ctx.author.avatar_url, text = f"Requested by {ctx.author.name}")
        embed.add_field(name = 'Stats', value = 'Returns a players Hypixel Stats and their status\n`Usage: /stats <minecraft username>`', inline = True)
        embed.add_field(name = '**More Coming Soon!**', value = 'New commands for members coming soon!', inline = False)
        await ctx.send(embed=embed)
    elif category == "Developer":
        embed = discord.Embed(
            title = ':computer: Developer',
            description = 'All developer commands for this bot',
            color = discord.Color.dark_purple()
        )

        embed.set_thumbnail(url = 'https://cdn.discordapp.com/avatars/753717566349901895/ae608261348f5b9bdd12503af93ac06f.png?size=128')
        embed.set_footer(icon_url = ctx.author.avatar_url, text = f"Requested by {ctx.author.name}")
        embed.add_field(name = 'Get_Server_Icon_Url', value = "Sends a link of the server's icon url\n`Usuage: /get_server_icon_url`", inline = True)
        embed.add_field(name = 'Load', value = 'Loads a cog from the cogs folder\n`Usage: /load <cog>`', inline = False)
        embed.add_field(name = 'Unload', value = 'Unloads a cog from the cogs folder\n`Usage: /unload <cog>`', inline = False)
        await ctx.send(embed=embed)
    elif category == "Reddit":
        embed = discord.Embed(
            title = ':robot: Reddit',
            description = 'All Reddit commands for this bot',
            color = discord.Color.orange()
        )

        embed.set_thumbnail(url = 'https://cdn.discordapp.com/avatars/753717566349901895/ae608261348f5b9bdd12503af93ac06f.png?size=128')
        embed.set_footer(icon_url = ctx.author.avatar_url, text = f"Requested by {ctx.author.name}")
        embed.add_field(name = 'Meme', value = "Picks and shows a meme from **r/memes**\n`Usuage: /meme`", inline = True)
        embed.add_field(name = 'Shower Thoughts', value = 'Picks and shows a showerthought from **r/showerthoughts**\n`Usage: /showerthought`', inline = False)
        embed.add_field(name = 'Cursed Images', value = 'Picks and shows a cursed image from **r/cursedimages**\n`Usage: /cursedimg`', inline = False)
        embed.add_field(name = 'Blessed Images', value = 'Picks and shows a blessed image from **r/blessed_images**\n`Usage: /blessedimg`')
        await ctx.send(embed=embed)
    elif category == "Picture" or category == "Pictures":
        embed = discord.Embed(



        )


# Loads a cog from the 'cogs' folder

@client.command()
async def load(ctx, extension):
    if ctx.message.author.id == 408387953233100810:
        await ctx.send('Loading the cog.')
        client.load_extension(f'cogs.{extension}')
        await ctx.send('Loaded the cog!')
    else:
        embed = discord.Embed(title = 'GET STICK BUGGED LOL', color = discord.Color.green())
        embed.set_image(url='https://media4.giphy.com/media/IaWa1S6rMWzzt0Tt07/giphy.gif')
        await ctx.send(embed=embed)

# Unloads a cog from the 'cogs' folder

@client.command()
async def unload(ctx, extension):
    if ctx.message.author.id == 408387953233100810:
        await ctx.send('Unloading the cog.')
        client.unload_extension(f'cogs.{extension}')
        await ctx.send('Unloaded the cog!')
    else:
        embed = discord.Embed(title = 'GET STICK BUGGED LOL', color = discord.Color.green())
        embed.set_image(url='https://media4.giphy.com/media/IaWa1S6rMWzzt0Tt07/giphy.gif')
        await ctx.send(embed=embed)


@client.command()
async def stop(ctx):
    if ctx.message.author.id == 408387953233100810:
        await ctx.send('Stopping Bot!')
        sys.exit()
    else:
        embed = discord.Embed(title = 'GET STICK BUGGED LOL', color = discord.Color.green())
        embed.set_image(url='https://media4.giphy.com/media/IaWa1S6rMWzzt0Tt07/giphy.gif')
        await ctx.send(embed=embed)
        

# Automatically loads all cogs from the 'cogs' folder

for filename in os.listdir('./cogs'):
    if filename.endswith('.py'):
        client.load_extension(f'cogs.{filename[:-3]}')

client.run(token)