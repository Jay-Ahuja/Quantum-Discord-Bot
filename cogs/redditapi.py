import discord
from discord.ext import commands, tasks
from itertools import cycle
import random
import json
from random import choices
import praw

rc = json.load(open('redditinfo.json'))
client_id = rc['client_id']
client_secret = rc['client_secret']
username = rc['username']
password = rc['password']
user_agent = rc['user_agent']

reddit = praw.Reddit(client_id = client_id, 
                    client_secret = client_secret,
                    username = username,
                    password = password,
                    user_agent = user_agent)

class Reddit(commands.Cog):
    def __init__(self, client):
        self.client = client
    reddit = praw.Reddit(client_id = "ZXhGoHWdX4RD0w", 
                    client_secret = "85PMZxn5JYZph6idc_LAit3PPUU",
                    username = "Efficient-Images",
                    password = "Keshuahuja123",
                    user_agent = "pythonpraw1")
    
    @commands.command()
    async def meme(self,ctx):
        subreddit = reddit.subreddit('memes')
        all_subs = []

        top = subreddit.top(limit=200)

        for submission in top:
            all_subs.append(submission)

        random_sub = random.choice(all_subs)
        name = random_sub.title
        url = random_sub.url
        
        embed = discord.Embed(title=name)
        embed.set_image(url = url)
        await ctx.send(embed=embed)
        print("meme sent")
        all_subs.clear()

    @commands.command(aliases=['showerthought','showerthoughts'])
    async def shth(self,ctx):
        subreddit = reddit.subreddit('showerthoughts')
        all_subs = []

        top = subreddit.top(limit=200)

        for submission in top:
            all_subs.append(submission)

        random_sub = random.choice(all_subs)
        name = random_sub.title
        
        embed = discord.Embed(title=name)
        await ctx.send(embed=embed)
        print("shth sent")
        all_subs.clear()

    @commands.command()
    async def cursedimg(self,ctx):
        subreddit = reddit.subreddit('cursedimages')
        all_subs = []

        top = subreddit.top(limit=200)

        for submission in top:
            all_subs.append(submission)

        random_sub = random.choice(all_subs)
        name = random_sub.title
        url = random_sub.url
        
        embed = discord.Embed(title=name)
        embed.set_image(url = url)
        await ctx.send(embed=embed)
        print("cursed img sent")
        all_subs.clear()
    @commands.command()
    async def blessedimg(self,ctx):
        subreddit = reddit.subreddit('blessed_images')
        all_subs = []

        top = subreddit.top(limit=200)

        for submission in top:
            all_subs.append(submission)

        random_sub = random.choice(all_subs)
        name = random_sub.title
        url = random_sub.url
        
        embed = discord.Embed(title=name)
        embed.set_image(url = url)
        await ctx.send(embed=embed)
        print("blessed img sent")
        all_subs.clear()
    @commands.command()
    async def blursedimg(self,ctx):
        subreddit = reddit.subreddit('blursedimages')
        all_subs = []

        top = subreddit.top(limit=200)

        for submission in top:
            all_subs.append(submission)

        random_sub = random.choice(all_subs)
        name = random_sub.title
        url = random_sub.url
        
        embed = discord.Embed(title=name)
        embed.set_image(url = url)
        await ctx.send(embed=embed)
        print("blursed img sent")
        all_subs.clear()
    @commands.command()
    async def okbr(self,ctx):
        subreddit = reddit.subreddit('okbuddyretard')
        all_subs = []

        top = subreddit.top(limit=200)

        for submission in top:
            all_subs.append(submission)

        random_sub = random.choice(all_subs)
        name = random_sub.title
        url = random_sub.url

        embed = discord.Embed(title=name)
        embed.set_image(url=url)
        await ctx.send(embed=embed)
        print("okbr sub sent")
        all_subs.clear()
    




def setup(client):
    client.add_cog(Reddit(client))