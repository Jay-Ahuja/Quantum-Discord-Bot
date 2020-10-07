import discord
from discord.ext import commands
import random
from discord.ext.commands import clean_content
import requests
import json

class Fun(commands.Cog):
    def __init__(self, client):
        self.client = client

    # Command borrowed from Spectrum bot yes thank you 

    @commands.command()
    async def ship(self, ctx, name1 : clean_content, name2 : clean_content):
        shipnumber = random.randint(0,100)
        name1 = name1.title()
        name2 = name2.title()

        if 0 <= shipnumber <= 10:
            status = "Really low! {}".format(random.choice(["Friendzone ;(", 
                                                            'Just "friends"', 
                                                            '"Friends"', 
                                                            "Little to no love ;(", 
                                                            "There's barely any love ;("]))
        elif 10 < shipnumber <= 20:
            status = "Low! {}".format(random.choice(["Still in the friendzone", 
                                                     "Still in that friendzone ;(", 
                                                     "There's not a lot of love there... ;("]))
        elif 20 < shipnumber <= 30:
            status = "Poor! {}".format(random.choice(["But there's a small sense of romance from one person!", 
                                                     "But there's a small bit of love somewhere", 
                                                     "I sense a small bit of love!", 
                                                     "But someone has a bit of love for someone..."]))
        elif 30 < shipnumber <= 40:
            status = "Fair! {}".format(random.choice(["There's a bit of love there!", 
                                                      "There is a bit of love there...", 
                                                      "A small bit of love is in the air..."]))
        elif 40 < shipnumber <= 60:
            status = "Moderate! {}".format(random.choice(["But it's very one-sided OwO", 
                                                          "It appears one sided!", 
                                                          "There's some potential!", 
                                                          "I sense a bit of potential!", 
                                                          "There's a bit of romance going on here!", 
                                                          "I feel like there's some romance progressing!", 
                                                          "The love is getting there..."]))
        elif 60 < shipnumber <= 70:
            status = "Good! {}".format(random.choice(["I feel the romance progressing!", 
                                                      "There's some love in the air!", 
                                                      "I'm starting to feel some love!"]))
        elif 70 < shipnumber <= 80:
            status = "Great! {}".format(random.choice(["There is definitely love somewhere!", 
                                                       "I can see the love is there! Somewhere...", 
                                                       "I definitely can see that love is in the air"]))
        elif 80 < shipnumber <= 90:
            status = "Over average! {}".format(random.choice(["Love is in the air!", 
                                                              "I can definitely feel the love", 
                                                              "I feel the love! There's a sign of a match!", 
                                                              "There's a sign of a match!", 
                                                              "I sense a match!", 
                                                              "A few things can be imporved to make this a match made in heaven!"]))
        elif 90 < shipnumber <= 100:
            status = "True love! {}".format(random.choice(["It's a match!", 
                                                           "There's a match made in heaven!", 
                                                           "It's definitely a match!", 
                                                           "Love is truely in the air!", 
                                                           "Love is most definitely in the air!"]))

        if shipnumber <= 33:
            shipColor = 0xE80303
        elif 33 < shipnumber < 66:
            shipColor = 0xff6600
        else:
            shipColor = 0x3be801

        

        emb = (discord.Embed(color=shipColor, \
                             title="Love test for:", \
                             description="**{0}** and **{1}** {2}".format(name1, name2, random.choice([
                                                                                                        ":sparkling_heart:", 
                                                                                                        ":heart_decoration:", 
                                                                                                        ":heart_exclamation:", 
                                                                                                        ":heartbeat:", 
                                                                                                        ":heartpulse:", 
                                                                                                        ":hearts:", 
                                                                                                        ":blue_heart:", 
                                                                                                        ":green_heart:", 
                                                                                                        ":purple_heart:", 
                                                                                                        ":revolving_hearts:", 
                                                                                                        ":yellow_heart:", 
                                                                                                        ":two_hearts:"]))))
        emb.add_field(name="Results:", value=f"{shipnumber}%", inline=True)
        emb.add_field(name="Status:", value=(status), inline=False)
        emb.set_author(name="Shipping", icon_url="http://moziru.com/images/kopel-clipart-heart-6.png")
        await ctx.send(embed=emb)

    # We love you Spectrum bot! WhooHoo!

    @commands.command(aliases=['gay-scanner', 'gayscanner', 'gay', 'howgay'])
    async def gay_scanner(self, ctx,* ,user: clean_content=None):
        """very mature command yes haha"""
        if not user:
            user = ctx.author.name
        gayness = random.randint(0,100)
        user = user.title()

        if gayness <= 33:
            gayStatus = random.choice(["No homo", 
                                       "Wearing socks", 
                                       '"Only sometimes"', 
                                       "Straight-ish", 
                                       "No homo bro", 
                                       "Girl-kisser", 
                                       "Hella straight"])
            gayColor = 0xFFC0CB
        elif 33 < gayness < 66:
            gayStatus = random.choice(["Possible homo", 
                                       "My gay-sensor is picking something up", 
                                       "I can't tell if the socks are on or off", 
                                       "Gay-ish", 
                                       "Looking a bit homo", 
                                       "lol half  g a y", 
                                       "safely in between for now"])
            gayColor = 0xFF69B4
        else:
            gayStatus = random.choice(["LOL YOU GAY XDDD FUNNY", 
                                       "HOMO ALERT", 
                                       "MY GAY-SENSOR IS OFF THE CHARTS", 
                                       "STINKY GAY", 
                                       "BIG GEAY", 
                                       "THE SOCKS ARE OFF", 
                                       "HELLA GAY"])
            gayColor = 0xFF00FF
        emb = discord.Embed(description=f"Gayness for **{user}**", color=gayColor)
        emb.add_field(name="Gayness:", value=f"{gayness}% gay")
        emb.add_field(name="Comment:", value=f"{gayStatus} :kiss_mm:")
        emb.set_author(name="Gay-Scanner™", icon_url="https://upload.wikimedia.org/wikipedia/commons/thumb/a/a4/ICA_flag.svg/2000px-ICA_flag.svg.png")
        await ctx.send(embed=emb)

    # Spectrum bot FTW!

    @commands.command()
    async def f(self, ctx, *, text: commands.clean_content = None):
        """ Press F to pay respect """
        hearts = ['❤', '💛', '💚', '💙', '💜']
        reason = f"for **{text}** " if text else ""
        await ctx.send(f"**{ctx.author.name}** has paid their respect {reason}{random.choice(hearts)}")

    # Alexflipnote bot also good

    @commands.command()
    @commands.cooldown(rate=1, per=1.5, type=commands.BucketType.user)
    async def cat(self, ctx):
        url = f"https://api.alexflipnote.dev/cats"
        res = requests.get(url)
        catpic = res.json()
        catpic_url = catpic["file"]
        embed = discord.Embed(
            title = "Cat pic cute yes",
            color = discord.Color.gold()
        )

        embed.set_image(url=catpic_url)
        await ctx.send(embed=embed)

    @commands.command()
    @commands.cooldown(rate=1, per=1.5, type=commands.BucketType.user)
    async def dog(self, ctx):
        url = f"https://api.alexflipnote.dev/dogs"
        res = requests.get(url)
        dogpic = res.json()
        dogpic_url = dogpic["file"]
        embed = discord.Embed(
            title = "Dog pic cute yes",
            color = discord.Color.gold()
        )

        embed.set_image(url=dogpic_url)
        await ctx.send(embed=embed)

    @commands.command()
    @commands.cooldown(rate=1, per=1.5, type=commands.BucketType.user)
    async def birb(self, ctx):
        url = f"https://api.alexflipnote.dev/birb"
        res = requests.get(url)
        birbpic = res.json()
        birbpic_url = birbpic["file"]
        embed = discord.Embed(
            title = "Birb pic cute yes",
            color = discord.Color.gold()
        )

        embed.set_image(url=birbpic_url)
        await ctx.send(embed=embed)

    @commands.command()
    @commands.cooldown(rate=1, per=1.5, type=commands.BucketType.user)
    async def duck(self, ctx):
        url = f"https://random-d.uk/api/v1/random"
        res = requests.get(url)
        duckpic = res.json()
        duckpic_url = duckpic["url"]
        embed = discord.Embed(
            title = "Duck pic cute yes",
            color = discord.Color.gold()
        )

        embed.set_image(url=duckpic_url)
        await ctx.send(embed=embed)

    @commands.command()
    @commands.cooldown(rate=1, per=1.5, type=commands.BucketType.user)
    async def roast(self, ctx):
        response = requests.get(url="https://evilinsult.com/generate_insult.php?lang=en&type=json")
        roast = json.loads(response.text)
        await ctx.send(roast['insult'])

    # My own command haha I so good

    @commands.command(aliases=['nude'])
    async def nudes(self, ctx):
        embed = discord.Embed(title = 'GET STICK BUGGED LOL', color = discord.Color.green())
        embed.set_image(url='https://media4.giphy.com/media/IaWa1S6rMWzzt0Tt07/giphy.gif')
        await ctx.send(embed=embed)
        

    @commands.command(aliases=['8ball'])
    async def eightball(self, ctx, *, question):
        responses = [
            '100%!',
            'Totally!',
            'Yes!',
            'Yup!',
            'Seems like it!',
            'Maybe',
            'Focus more and try again',
            "I-I don't know...",
            "Could you repeat that for me please?",
            "Leave me alone",
            "Outcome doesn't look very reassuring",
            "lol no",
            "no",
            "sorry",
            "you really thought"
        ]

        await ctx.send(random.choice(responses))

@commands.command(aliases = ["kbad","kosh"])
async def koshal(self,ctx):
    emb = discord.Embed(title = "OmG Koshlal! BafADDAad!!", description = "KOshal Stink badDDD!!1!1!", color = discord.Color.teal())
    emb.set_image(url = 'https://cdn.discordapp.com/attachments/743660830922375308/757614777861144646/image0.png')
    await ctx.send(embe=emb)
    print("Bot has successfully shamed Koshal")

def setup(client):
    client.add_cog(Fun(client))