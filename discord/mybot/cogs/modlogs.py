import discord
from discord.ext import commands

class ModLogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.modlog_channel_id = 1432573070761132155

    @commands.Cog.listener()
    async def on_message_delete(self, message: discord.Message):
        # if bot deleted via moderation command -> ignore (because moderation cog already logs)
        if message.author == self.bot.user:
            return

        # log ALL deleted messages
        channel = self.bot.get_channel(self.modlog_channel_id)
        if channel:
            content = message.content if message.content else "*No text content (possible attachment)*"

            embed = discord.Embed(
                title="🧽 Message Deleted",
                description=f"**User:** {message.author.mention}\n"
                            f"**Channel:** {message.channel.mention}\n"
                            f"**Message Content:**\n{content}",
                color=discord.Color.dark_red()
            )
            await channel.send(embed=embed)


async def setup(bot):
    await bot.add_cog(ModLogs(bot))


