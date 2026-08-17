import os
import discord
from discord.ext import commands
import yt_dlp

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

# volume=3.0 代表 300% 音量（想更炸耳可改為 5.0）
FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn -filter:a "volume=3.0"'
}

YTDL_OPTIONS = {'format': 'bestaudio/best', 'quiet': True}

@bot.command()
async def play(ctx, url: str):
    if not ctx.author.voice:
        return await ctx.send("❌ 你必須先進入語音頻道！")
    
    vc = ctx.voice_client or await ctx.author.voice.channel.connect()
    
    with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ydl:
        info = ydl.extract_info(url, download=False)
        audio_url = info['url']
        title = info.get('title', 'YouTube 音樂')
        
    vc.play(discord.FFmpegPCMAudio(audio_url, **FFMPEG_OPTIONS))
    await ctx.send(f"📢 **超大聲播放 YouTube 中**：{title}")

# 讀取環境變數中的 Token，不在程式碼內留明文金鑰
bot.run(os.getenv("BOT_TOKEN"))
