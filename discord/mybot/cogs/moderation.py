import discord
from discord.ext import commands
from discord.ext.commands import Context

LOG_CHANNEL_ID = 1432573070761132155  # static log channel


class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="delete")
    @commands.has_role("Moderator")
    async def delete_messages(self, ctx: Context, member: discord.Member, *args):
        # delete the command message immediately
        try:
            await ctx.message.delete()
        except:
            pass

        # ---- parse input ----
        amount = 1
        reason = "No reason provided"

        if len(args) > 0:
            if args[0].isdigit():
                amount = int(args[0])
                reason = " ".join(args[1:]) if len(args) > 1 else "No reason provided"
            else:
                reason = " ".join(args)

        # ---- fetch messages ----
        messages = []
        async for msg in ctx.channel.history(limit=100):
            if msg.id == ctx.message.id:
                continue
            if msg.author.id == member.id:
                messages.append(msg)
                if len(messages) >= amount:
                    break

        if not messages:
            return

        # store text for logging / DM
        deleted_texts = [f"• {m.content}" for m in messages]

        # delete messages
        for m in messages:
            try:
                await m.delete()
            except:
                pass

        # ---- DM user ----
        try:
            dm_text = (
                f"Hello {member.mention}\n\n"
                f"Your recent message(s) in **{ctx.guild.name}** were removed.\n\n"
                f"**Deleted message(s):**\n"
                + "\n".join(deleted_texts)
                + f"\n\n**Reason:** {reason}"
            )
            await member.send(dm_text)
        except:
            pass

        # ---- LOG ----
        log_channel = self.bot.get_channel(LOG_CHANNEL_ID)
        if log_channel:
            embed = discord.Embed(
                title="Message(s) Deleted",
                color=discord.Color.red()
            )
            embed.add_field(name="User", value=member.mention, inline=False)
            embed.add_field(name="Moderator", value=ctx.author.mention, inline=False)
            embed.add_field(
                name="Deleted message(s)",
                value="\n".join(deleted_texts),
                inline=False
            )
            embed.add_field(name="Reason", value=reason, inline=False)
            await log_channel.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Moderation(bot))
