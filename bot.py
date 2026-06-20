# -*- coding: utf-8 -*-
# ═══════════════════════════════════════════════════════════════════════════
# 💿 SOURCE_ASYUTI - COMPLETE BOT (ALL IN ONE FILE)
# ═══════════════════════════════════════════════════════════════════════════
# 👑 DEVELOPER: ASU_7M
# 🆔 ID: 8047857757
# 📅 SOURCE: Source_Asyuti
# 🔒 ALL RIGHTS RESERVED © 2026
# ═══════════════════════════════════════════════════════════════════════════

import asyncio
import os
import sys
import json
import time
import random
import re
import shutil
import logging
from datetime import datetime, timedelta
from typing import Union, List, Iterable
from pathlib import Path
from io import BytesIO

# ============================================================
# TELEGRAM LIBRARIES
# ============================================================
from pyrogram import Client, filters, enums
from pyrogram.types import (
    InlineKeyboardMarkup, InlineKeyboardButton, 
    ReplyKeyboardMarkup, Message, ChatPrivileges,
    CallbackQuery, ChatPermissions, ForceReply
)
from pyrogram.errors import (
    FloodWait, PeerIdInvalid, ChatAdminRequired,
    UserAlreadyParticipant, UserNotParticipant,
    MessageNotModified, SessionPasswordNeeded, RPCError
)
from pyrogram.enums import ChatType, ChatMemberStatus, ParseMode
from pyrogram.raw.functions.phone import CreateGroupCall

# ============================================================
# PYTGCALLS
# ============================================================
from pytgcalls import PyTgCalls, StreamType, idle
from pytgcalls.exceptions import (
    AlreadyJoinedError, NoActiveGroupCall, TelegramServerError
)
from pytgcalls.types import (
    JoinedGroupCallParticipant, LeftGroupCallParticipant, Update
)
from pytgcalls.types.input_stream import AudioPiped, AudioVideoPiped
from pytgcalls.types.input_stream.quality import (
    HighQualityAudio, HighQualityVideo,
    LowQualityAudio, LowQualityVideo,
    MediumQualityAudio, MediumQualityVideo
)
from pytgcalls.types.stream import StreamAudioEnded

# ============================================================
# OTHER LIBRARIES
# ============================================================
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient
from pyromod import listen
from youtube_search import YoutubeSearch
from youtubesearchpython.__future__ import VideosSearch
import yt_dlp
import aiohttp
import aiofiles
import requests
from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
import textwrap
import hashlib
import string
import httpx
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import concurrent.futures

# ============================================================
# ═══════════════════════════════════════════════════════════
# 👑 DEVELOPER CONFIGURATION
# ═══════════════════════════════════════════════════════════

OWNER = ["ASU_7M"]
OWNER_ID = [8047857757]
OWNER_NAME = "𝐀𝐒𝐔_𝟕𝐌 - مصنع اسيوطي"
SOURCE_NAME = "Source_Asyuti"
SOURCE_VERSION = "5.0"
COPYRIGHT = "© 2026 Source_Asyuti. All Rights Reserved."

# ============================================================
# ═══════════════════════════════════════════════════════════
# 📋 CONFIGURATION - EDIT THESE
# ═══════════════════════════════════════════════════════════

API_ID = 123456  # ضع الـ API ID بتاعك
API_HASH = 'your_api_hash_here'  # ضع الـ API HASH
BOT_TOKEN = 'your_bot_token_here'  # ضع توكن البوت

DATABASE = "mongodb+srv://your_username:your_password@cluster.mongodb.net/?retryWrites=true&w=majority"

infophoto = "Source_Asyuti Playing"
PHOTO = "https://t.me/source_Asyuti/photo"  # رابط صورة السورس
CHANNEL = "https://t.me/source_Asyuti"
GROUP = "https://t.me/your_group"
VIDEO = "https://t.me/source_Asyuti/video"
LOGS = "your_logs_channel"

# ============================================================
# ═══════════════════════════════════════════════════════════
# 📂 DATA MANAGEMENT
# ═══════════════════════════════════════════════════════════

admins = {}
user = {}
appp = {}
call = {}
logger = {}
logger_mode = {}
botname = {}
helper = {}
dev = {}
devname = {}
group = {}
channel = {}
GROUPsr = {}
CHANNELsr = {}
must = {}

# ============================================================
# DATABASE CONNECTION
# ============================================================
mo = AsyncIOMotorClient(DATABASE)
moo = mo["data"]
Bots = moo["yousef"]
botdb = moo["botdb"]
blockdb = moo["blocked"]
db = moo

# ============================================================
# GLOBAL VARIABLES
# ============================================================
Done = []
OFF = True
developers = set()
activecall = {}
active = []
activevideo = []
OFFPV = set()
promotion_lock = []
id_enabled = []
wenru = []
caes = []
user_waiting = {}
temp_storage = {}
admin_edit_cache = {}
active_progress_tasks = {}

# ============================================================
# ═══════════════════════════════════════════════════════════
# 📂 DATA CLASSES
# ═══════════════════════════════════════════════════════════

class DataManager:
    @staticmethod
    def load_file(filename, default_data):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(default_data, f, indent=4, ensure_ascii=False)
            return default_data
    
    @staticmethod
    def save_file(filename, data):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

# ============================================================
# ═══════════════════════════════════════════════════════════
# 🛠️ UTILITY FUNCTIONS
# ═══════════════════════════════════════════════════════════

async def setup_indexes(client):
    await Bots.create_index([("bot_username", 1)], unique=True)
    await blockdb.create_index([("user_id", 1)])
    userdb = await get_data(client)
    await userdb.users.create_index([("user_id", 1)], unique=True)
    chatsdb = await get_data(client)
    await chatsdb.chats.create_index([("chat_id", 1)], unique=True)

async def get_data(client):
    global mo
    if not mo:
        mo = AsyncIOMotorClient(DATABASE)
    bot_username = client.me.username
    return mo[bot_username]

async def get_dev(bot_username: str):
    if bot_username in dev:
        return dev[bot_username]
    bot_data = await Bots.find_one({"bot_username": bot_username}, {"dev": 1})
    if bot_data:
        dev_id = bot_data["dev"]
        dev[bot_username] = dev_id
        return dev_id
    return None

async def get_dev_id(bot_username):
    if bot_username in dev:
        return str(dev[bot_username])
    bot_data = await Bots.find_one({"bot_username": bot_username})
    if bot_data:
        dev_id = bot_data.get("dev_id", "")
        dev[bot_username] = dev_id
        return str(dev_id)

async def get_dev_name(client, bot_username: str):
    if bot_username in devname:
        return devname[bot_username]
    bot_data = await Bots.find_one({"bot_username": bot_username}, {"dev": 1})
    if not bot_data:
        return None
    dev_id = bot_data["dev"]
    try:
        user_info = await client.get_chat(dev_id)
        first_name = user_info.first_name
        devname[bot_username] = first_name
        return first_name
    except:
        return None

async def get_bot_name(bot_username: str):
    if bot_username in botname:
        return botname[bot_username]
    bot_data = await db.bot_name.find_one({"bot_username": bot_username}, {"bot_name": 1})
    if bot_data:
        bot_name_value = bot_data.get("bot_name", SOURCE_NAME)
        botname[bot_username] = bot_name_value
        return bot_name_value
    return SOURCE_NAME

async def set_bot_name(bot_username: str, BOT_NAME: str):
    botname[bot_username] = BOT_NAME
    await db.bot_name.update_one({"bot_username": bot_username}, {"$set": {"bot_name": BOT_NAME}}, upsert=True)

async def get_group(bot_username: str):
    if bot_username in group:
        return group[bot_username]
    bot_data = await db.gr.find_one({"bot_username": bot_username}, {"group": 1})
    if bot_data:
        group_value = bot_data.get("group", GROUP)
        group[bot_username] = group_value
        return group_value
    return GROUP

async def get_channel(bot_username: str):
    if bot_username in channel:
        return channel[bot_username]
    bot_data = await db.ch.find_one({"bot_username": bot_username}, {"channel": 1})
    if bot_data:
        channel_value = bot_data.get("channel", CHANNEL)
        channel[bot_username] = channel_value
        return channel_value
    return CHANNEL

async def get_groupsr(bot_username: str):
    if bot_username in GROUPsr:
        return GROUPsr[bot_username]
    bot_data = await db.grsr.find_one({"bot_username": bot_username}, {"groupsr": 1})
    if bot_data:
        groupsr = bot_data.get("groupsr", GROUP)
        GROUPsr[bot_username] = groupsr
        return groupsr
    return GROUP

async def get_channelsr(bot_username: str):
    if bot_username in CHANNELsr:
        return CHANNELsr[bot_username]
    bot_data = await db.chsr.find_one({"bot_username": bot_username}, {"channelsr": 1})
    if bot_data:
        channelsr = bot_data.get("channelsr", CHANNEL)
        CHANNELsr[bot_username] = channelsr
        return channelsr
    return CHANNEL

async def get_userbot(bot_username: str):
    if bot_username in user:
        userbot = user[bot_username]
        try:
            await userbot.get_me()
            return userbot
        except:
            del user[bot_username]
    bot_data = await Bots.find_one({"bot_username": bot_username})
    if bot_data:
        session = bot_data["session"]
        try:
            userbot = Client("Source_Asyuti", api_id=API_ID, api_hash=API_HASH, session_string=session)
            await userbot.get_me()
            user[bot_username] = userbot
            return userbot
        except:
            return None
    return None

async def get_call(bot_username: str):
    if bot_username in call:
        return call[bot_username]
    userbot = await get_userbot(bot_username)
    if userbot:
        callo = PyTgCalls(userbot, cache_duration=100)
        await callo.start()
        call[bot_username] = callo
        return callo
    return None

async def get_bot_token(bot_username: str):
    bot_data = await Bots.find_one({"bot_username": bot_username}, {"token": 1})
    if bot_data:
        return bot_data.get("token")
    return None

async def get_logger(bot_username: str):
    if bot_username in logger:
        return logger[bot_username]
    bot_data = await Bots.find_one({"bot_username": bot_username})
    if bot_data:
        logger_value = bot_data.get("logger", None)
        logger[bot_username] = logger_value
        return logger_value
    return None

async def get_logger_mode(bot_username: str):
    if bot_username in logger_mode:
        return logger_mode[bot_username]
    bot_data = await Bots.find_one({"bot_username": bot_username})
    if bot_data:
        logger_mode_value = bot_data.get("logger_mode", None)
        logger_mode[bot_username] = logger_mode_value
        return logger_mode_value
    return None

async def must_join(bot_username: str):
    if bot_username in must:
        return must[bot_username]
    bot_data = await db.must.find_one({"bot_username": bot_username})
    if bot_data:
        must_value = bot_data.get("getmust", "معطل")
        must[bot_username] = must_value
        return must_value
    return "معطل"

async def set_must(bot_username: str, m: str):
    must_value = "مفعل" if m != "❲ تعطيل الاشتراك الإجباري ❳" else "معطل"
    must[bot_username] = must_value
    await db.must.update_one({"bot_username": bot_username}, {"$set": {"getmust": must_value}}, upsert=True)

# ============================================================
# ═══════════════════════════════════════════════════════════
# 🎵 MUSIC PLAYBACK FUNCTIONS
# ═══════════════════════════════════════════════════════════

db_play = {}
BASE = "https://batbin.me/"
API_URL = "http://82.112.241.247:5000"
DOWNLOAD_FOLDER = "downloads"

if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

class VideoDownloader:
    def __init__(self):
        self.semaphore = asyncio.Semaphore(10)
        self.api_base = API_URL
    
    def extract_video_id(self, url: str) -> str:
        if "youtu.be" in url:
            return url.split("/")[-1].split("?")[0]
        if "v=" in url:
            return url.split("v=")[-1].split("&")[0]
        return url
    
    async def get_info(self, video_url: str):
        async with self.semaphore:
            try:
                async with httpx.AsyncClient(timeout=10.0) as client:
                    response = await client.get(
                        f"{self.api_base}/info",
                        params={"url": video_url}
                    )
                    if response.status_code == 200:
                        return response.json()
                    return None
            except Exception:
                return None
    
    async def download(self, video_id: str, video: bool = False):
        async with self.semaphore:
            ext = "mp4" if video else "mp3"
            file_path = os.path.join(DOWNLOAD_FOLDER, f"{video_id}.{ext}")
            
            if os.path.exists(file_path) and os.path.getsize(file_path) > 5000:
                return file_path
            
            video_url = f"https://www.youtube.com/watch?v={video_id}"
            endpoint = f"{self.api_base}/download/video" if video else f"{self.api_base}/download/audio"
            
            try:
                async with httpx.AsyncClient(timeout=120.0, follow_redirects=True) as client:
                    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
                    response = await client.get(endpoint, params={"url": video_url}, headers=headers)
                    
                    if response.status_code == 200 and len(response.content) > 5000:
                        with open(file_path, "wb") as f:
                            f.write(response.content)
                        return file_path
                    return None
            except Exception:
                return None

downloader = VideoDownloader()

async def download(video_id: str, video: bool = False):
    return await downloader.download(video_id, video)

def get_ydl_opts(video=False, outtmpl=None):
    opts = {
        'quiet': True,
        'no_warnings': True,
        'ignoreerrors': True,
        'no_check_certificate': True,
        'concurrent_fragment_downloads': 5,
        'buffersize': 1024 * 1024 * 8,
        'retries': 5,
        'fragment_retries': 5,
    }
    if outtmpl:
        opts['outtmpl'] = outtmpl
    if video:
        opts['format'] = 'bestvideo+bestaudio/best'
        opts['merge_output_format'] = 'mp4'
    else:
        opts['format'] = 'bestaudio/best'
        opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]
    return opts

async def get_video_info(video_id: str):
    try:
        url = f"https://www.youtube.com/watch?v={video_id}"
        resp = requests.get(f"{API_URL}/info", params={"url": url}, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            if data.get('title'):
                duration = data.get('duration', 0)
                if duration:
                    minutes = duration // 60
                    seconds = duration % 60
                    duration_str = f"{minutes}:{seconds:02d}"
                else:
                    duration_str = "Unknown"
                return {
                    'title': data.get('title', 'Unknown Title'),
                    'duration': duration_str,
                    'views': data.get('views', 'Unknown'),
                    'channel': data.get('uploader', 'Unknown'),
                    'thumbnail': data.get('thumbnail', ''),
                    'video_id': video_id,
                }
    except Exception:
        pass
    
    url = f"https://www.youtube.com/watch?v={video_id}"
    ydl_opts = get_ydl_opts(video=False)
    try:
        def run_extract():
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                return ydl.extract_info(url, download=False)
        executor = concurrent.futures.ThreadPoolExecutor(max_workers=3)
        info = await asyncio.get_event_loop().run_in_executor(executor, run_extract)
        if info is None:
            return None
        title = info.get('title', 'Unsupported Title')
        duration = info.get('duration', 0)
        if duration:
            minutes = duration // 60
            seconds = duration % 60
            duration_str = f"{minutes}:{seconds:02d}"
        else:
            duration_str = "Unknown"
        views = info.get('view_count', 'Unknown Views')
        channel = info.get('channel', 'Unknown Channel')
        thumbnail = info.get('thumbnail', '')
        return {
            'title': title,
            'duration': duration_str,
            'views': views,
            'channel': channel,
            'thumbnail': thumbnail,
            'video_id': video_id,
        }
    except Exception:
        return None

def change_image_size(maxWidth, maxHeight, image):
    widthRatio = maxWidth / image.size[0]
    heightRatio = maxHeight / image.size[1]
    newWidth = int(widthRatio * image.size[0])
    newHeight = int(heightRatio * image.size[1])
    newImage = image.resize((newWidth, newHeight))
    return newImage

async def get_user_image(user_id, client):
    try:
        user = await client.get_users(user_id)
        if user.photo:
            image_file = await client.download_media(user.photo.big_file_id)
            return Image.open(image_file)
        else:
            return await get_user_image(6094238403, client)
    except Exception:
        async with aiohttp.ClientSession() as session:
            async with session.get(PHOTO) as response:
                if response.status == 200:
                    image_data = await response.read()
                    return Image.open(BytesIO(image_data))
                else:
                    return Image.new('RGB', (1280, 720), color=(255, 255, 255))

async def gen_thumb(videoid, photo, bot_username, client):
    downloads_path = Path("./downloads")
    downloads_path.mkdir(parents=True, exist_ok=True)
    output_file = downloads_path / f"{photo}.png"

    if output_file.is_file():  
        return str(output_file)  

    try:  
        userbot = await get_userbot(bot_username)  
        mongodb = await get_data(client)  
        dev_id = await get_dev_id(bot_username)  
        dev_image = await get_user_image(dev_id, client)  

        if dev_image is None:  
            dev_image = await get_user_image(6094238403, client)  

        video_info = await get_video_info(videoid)
        if not video_info:
            return PHOTO

        title = video_info['title']
        title = re.sub(r"\W+", " ", title)
        title = title.title()
        duration = video_info['duration']
        views = video_info['views']
        channel = video_info['channel']
        thumbnail = video_info['thumbnail']

        if not thumbnail:
            return PHOTO

        async with aiohttp.ClientSession() as session:  
            async with session.get(thumbnail) as resp:  
                if resp.status == 200:  
                    image_data = await resp.read()  
                    thumbnail_image = Image.open(BytesIO(image_data))  
                else:  
                    return PHOTO  

        youtube_image = thumbnail_image  
        youtube_image = change_image_size(1280, 720, youtube_image)  

        background = youtube_image.filter(ImageFilter.BoxBlur(5))  
        enhancer = ImageEnhance.Brightness(background)  
        background = enhancer.enhance(0.6)  
        Xcenter = dev_image.width / 2  
        Ycenter = dev_image.height / 2  
        x1 = Xcenter - 250  
        y1 = Ycenter - 250  
        x2 = Xcenter + 250  
        y2 = Ycenter + 250  
        logo = dev_image.crop((x1, y1, x2, y2))  
        logo.thumbnail((520, 520), Image.Resampling.LANCZOS)  
        logo = ImageOps.expand(logo, border=15, fill="white")  
        background.paste(logo, (50, 100))  

        draw = ImageDraw.Draw(background)  
        font_path = None
        try:
            font = ImageFont.truetype("./alqaid/font2.ttf", 40)  
            font2 = ImageFont.truetype("./alqaid/font2.ttf", 70)  
            arial = ImageFont.truetype("./alqaid/font2.ttf", 30)  
        except:
            font = ImageFont.load_default()
            font2 = ImageFont.load_default()
            arial = ImageFont.load_default()
            
        para = textwrap.wrap(title, width=32)  
        j = 0  
        draw.text(  
            (600, 150),  
            infophoto,  
            fill="white",  
            stroke_width=2,  
            stroke_fill="white",  
            font=font2,  
        )  
        for line in para:  
            if j == 1:  
                j += 1  
                draw.text(  
                    (600, 340),  
                    f"{line}",  
                    fill="white",  
                    stroke_width=1,  
                    stroke_fill="white",  
                    font=font,  
                )  
            if j == 0:  
                j += 1  
                draw.text(  
                    (600, 280),  
                    f"{line}",  
                    fill="white",  
                    stroke_width=1,  
                    stroke_fill="white",  
                    font=font,  
                )  

        views = str(views)  
        duration = str(duration)  
        channel = str(channel)  

        draw.text(  
            (600, 450),  
            f"Views : {views[:23]}",  
            (255, 255, 255),  
            font=arial,  
        )  
        draw.text(  
            (600, 500),  
            f"Duration : {duration[:23]} Mins",  
            (255, 255, 255),  
            font=arial,  
        )  
        draw.text(  
            (600, 550),  
            f"Channel : {channel}",  
            (255, 255, 255),  
            font=arial,  
        )  

        background.save(output_file)  
        return str(output_file)  
    except Exception:
        return PHOTO

def seconds_to_min(seconds):
    if seconds is not None:
        seconds = int(seconds)
        d, h, m, s = (
            seconds // (3600 * 24),
            seconds // 3600 % 24,
            seconds % 3600 // 60,
            seconds % 3600 % 60,
        )
        if d > 0:
            return "{:02d}:{:02d}:{:02d}:{:02d}".format(d, h, m, s)
        elif h > 0:
            return "{:02d}:{:02d}:{:02d}".format(h, m, s)
        elif m > 0:
            return "{:02d}:{:02d}".format(m, s)
        elif s > 0:
            return "00:{:02d}".format(s)
    return "-"

def panel_buttons(progress_bar="00:00 ──○────── 00:00"):
    return [
        [
            InlineKeyboardButton(progress_bar, callback_data="none")
        ],
        [
            InlineKeyboardButton("▷", callback_data="resume"),
            InlineKeyboardButton("Ⅱ", callback_data="pause"),
            InlineKeyboardButton("▷▷", callback_data="skip"),
            InlineKeyboardButton("■", callback_data="stop"),
        ],
        [
            InlineKeyboardButton("↻ -10s", callback_data="seek_back"),
            InlineKeyboardButton("⟳ +10s", callback_data="seek_forward"),
        ],
        [
            InlineKeyboardButton("⨁ Close", callback_data="close_panel")
        ]
    ]

# ============================================================
# ═══════════════════════════════════════════════════════════
# 🎮 GAME FUNCTIONS
# ═══════════════════════════════════════════════════════════

class XOGame:
    def __init__(self):
        self.games = {}
        self.waiting = {}
        
    def new_game(self, chat_id, player1_id, player2_id):
        self.games[chat_id] = {
            'board': [' ' for _ in range(9)],
            'current_player': 'X',
            'players': {'X': player1_id, 'O': player2_id},
            'winner': None,
            'moves': 0
        }
        return self.games[chat_id]
    
    def make_move(self, chat_id, player_id, position):
        game = self.games.get(chat_id)
        if not game:
            return False, "❌ لا توجد لعبة نشطة!"
        if player_id == game['players']['X']:
            symbol = 'X'
        elif player_id == game['players']['O']:
            symbol = 'O'
        else:
            return False, "❌ أنت لست لاعباً!"
        if symbol != game['current_player']:
            return False, f"⏳ دور اللاعب {game['current_player']}!"
        if position < 0 or position > 8:
            return False, "❌ خانة غير صحيحة (1-9)"
        if game['board'][position] != ' ':
            return False, "❌ هذه الخانة مشغولة!"
        game['board'][position] = symbol
        game['moves'] += 1
        if self.check_winner(game['board'], symbol):
            game['winner'] = symbol
            return True, f"🎉 فاز اللاعب {symbol}!"
        if game['moves'] >= 9:
            game['winner'] = 'tie'
            return True, "🤝 تعادل!"
        game['current_player'] = 'O' if symbol == 'X' else 'X'
        return True, self.display_board(game['board'])
    
    def check_winner(self, board, symbol):
        win_combinations = [
            [0,1,2], [3,4,5], [6,7,8],
            [0,3,6], [1,4,7], [2,5,8],
            [0,4,8], [2,4,6]
        ]
        for combo in win_combinations:
            if all(board[i] == symbol for i in combo):
                return True
        return False
    
    def display_board(self, board):
        return (
            f"┌───┬───┬───┐\n"
            f"│ {board[0]} │ {board[1]} │ {board[2]} │\n"
            f"├───┼───┼───┤\n"
            f"│ {board[3]} │ {board[4]} │ {board[5]} │\n"
            f"├───┼───┼───┤\n"
            f"│ {board[6]} │ {board[7]} │ {board[8]} │\n"
            f"└───┴───┴───┘"
        )

xo_game = XOGame()
waiting_players = {}

class BankSystem:
    def __init__(self):
        self.bank_data = DataManager.load_file('Source_Asyuti_bank.json', {})
        
    def get_balance(self, user_id):
        user_id = str(user_id)
        if user_id not in self.bank_data:
            self.bank_data[user_id] = {
                'balance': 1000,
                'last_daily': 0,
                'total_earned': 0,
                'total_spent': 0,
                'level': 1,
                'xp': 0
            }
            DataManager.save_file('Source_Asyuti_bank.json', self.bank_data)
        return self.bank_data[user_id]['balance']
    
    def add_balance(self, user_id, amount, reason=''):
        user_id = str(user_id)
        if user_id not in self.bank_data:
            self.get_balance(int(user_id))
        self.bank_data[user_id]['balance'] += amount
        self.bank_data[user_id]['total_earned'] += amount
        self._update_level(user_id)
        DataManager.save_file('Source_Asyuti_bank.json', self.bank_data)
        return self.bank_data[user_id]['balance']
    
    def subtract_balance(self, user_id, amount, reason=''):
        user_id = str(user_id)
        if user_id not in self.bank_data:
            self.get_balance(int(user_id))
        if self.bank_data[user_id]['balance'] < amount:
            return False
        self.bank_data[user_id]['balance'] -= amount
        self.bank_data[user_id]['total_spent'] += amount
        DataManager.save_file('Source_Asyuti_bank.json', self.bank_data)
        return True
    
    def get_user_data(self, user_id):
        user_id = str(user_id)
        if user_id not in self.bank_data:
            self.get_balance(int(user_id))
        return self.bank_data[user_id]
    
    def _update_level(self, user_id):
        user_id = str(user_id)
        xp = self.bank_data[user_id]['total_earned'] // 100
        level = 1
        while xp >= level * 100:
            xp -= level * 100
            level += 1
        self.bank_data[user_id]['level'] = level
        self.bank_data[user_id]['xp'] = xp
    
    def daily_bonus(self, user_id):
        user_id = str(user_id)
        if user_id not in self.bank_data:
            self.get_balance(int(user_id))
        last_daily = self.bank_data[user_id]['last_daily']
        now = time.time()
        if now - last_daily < 86400:
            remaining = 86400 - (now - last_daily)
            hours = int(remaining // 3600)
            minutes = int((remaining % 3600) // 60)
            return False, f"⏰ انتظر {hours}س {minutes}د"
        bonus = 500 + (self.bank_data[user_id]['level'] * 50)
        self.bank_data[user_id]['balance'] += bonus
        self.bank_data[user_id]['last_daily'] = now
        self.bank_data[user_id]['total_earned'] += bonus
        DataManager.save_file('Source_Asyuti_bank.json', self.bank_data)
        return True, f"💰 تم استلام {bonus} جنيه يومياً!"

bank_system = BankSystem()

class InventorySystem:
    def __init__(self):
        self.inventory_data = DataManager.load_file('Source_Asyuti_inventory.json', {})
        
    def get_inventory(self, user_id):
        user_id = str(user_id)
        if user_id not in self.inventory_data:
            self.inventory_data[user_id] = {
                'resources': {'خشب': 0, 'حديد': 0, 'فحم': 0, 'ذهب': 0, 'ألماس': 0, 'لحم': 0, 'جلد': 0, 'حجر': 0, 'قمح': 0},
                'tools': {'سيف حجري': 0, 'سيف حديدي': 0, 'فأس حديدي': 0, 'معول حديدي': 0},
                'armor': {'درع حديدي': 0, 'درع ذهبي': 0},
                'food': {'خبز': 0, 'لحم مشوي': 0}
            }
            DataManager.save_file('Source_Asyuti_inventory.json', self.inventory_data)
        return self.inventory_data[user_id]
    
    def add_item(self, user_id, category, item, amount=1):
        user_id = str(user_id)
        if user_id not in self.inventory_data:
            self.get_inventory(int(user_id))
        if category in self.inventory_data[user_id]:
            if item in self.inventory_data[user_id][category]:
                self.inventory_data[user_id][category][item] += amount
            else:
                self.inventory_data[user_id][category][item] = amount
        DataManager.save_file('Source_Asyuti_inventory.json', self.inventory_data)
    
    def remove_item(self, user_id, category, item, amount=1):
        user_id = str(user_id)
        if user_id not in self.inventory_data:
            return False
        if category in self.inventory_data[user_id]:
            if item in self.inventory_data[user_id][category]:
                if self.inventory_data[user_id][category][item] >= amount:
                    self.inventory_data[user_id][category][item] -= amount
                    DataManager.save_file('Source_Asyuti_inventory.json', self.inventory_data)
                    return True
        return False
    
    def get_item_count(self, user_id, category, item):
        user_id = str(user_id)
        if user_id not in self.inventory_data:
            return 0
        if category in self.inventory_data[user_id]:
            if item in self.inventory_data[user_id][category]:
                return self.inventory_data[user_id][category][item]
        return 0

inventory_system = InventorySystem()

class MinecraftGame:
    def __init__(self, bank, inventory):
        self.bank = bank
        self.inventory = inventory
        
    async def mine(self, user_id):
        resources = [
            {'name': 'فحم', 'chance': 0.30, 'amount': random.randint(1, 3)},
            {'name': 'حديد', 'chance': 0.20, 'amount': random.randint(1, 2)},
            {'name': 'ذهب', 'chance': 0.10, 'amount': 1},
            {'name': 'ألماس', 'chance': 0.03, 'amount': 1},
            {'name': 'حجر', 'chance': 0.20, 'amount': random.randint(2, 4)},
            {'name': 'خشب', 'chance': 0.10, 'amount': random.randint(1, 3)},
            {'name': 'قمح', 'chance': 0.07, 'amount': random.randint(1, 2)}
        ]
        r = random.choices(
            population=[res['name'] for res in resources],
            weights=[res['chance'] for res in resources]
        )[0]
        for res in resources:
            if res['name'] == r:
                amount = res['amount']
                break
        self.inventory.add_item(user_id, 'resources', r, amount)
        xp = random.randint(5, 15)
        money = random.randint(10, 50)
        self.bank.add_balance(user_id, money, f'تعدين {r}')
        return {'resource': r, 'amount': amount, 'xp': xp, 'money': money}
    
    async def hunt(self, user_id):
        results = [
            {'name': 'لحم', 'chance': 0.45, 'amount': random.randint(1, 3)},
            {'name': 'جلد', 'chance': 0.30, 'amount': random.randint(1, 2)},
            {'name': 'ريش', 'chance': 0.15, 'amount': random.randint(1, 2)},
            {'name': 'صوف', 'chance': 0.10, 'amount': random.randint(1, 2)}
        ]
        r = random.choices(
            population=[res['name'] for res in results],
            weights=[res['chance'] for res in results]
        )[0]
        for res in results:
            if res['name'] == r:
                amount = res['amount']
                break
        self.inventory.add_item(user_id, 'resources', r, amount)
        xp = random.randint(8, 20)
        money = random.randint(15, 60)
        self.bank.add_balance(user_id, money, f'صيد {r}')
        return {'item': r, 'amount': amount, 'xp': xp, 'money': money}
    
    async def craft(self, user_id, item):
        recipes = {
            'سيف حجري': {'resources': {'حجر': 3, 'خشب': 2}, 'xp': 10},
            'سيف حديدي': {'resources': {'حديد': 3, 'خشب': 2}, 'xp': 15},
            'فأس حديدي': {'resources': {'حديد': 2, 'خشب': 3}, 'xp': 12},
            'معول حديدي': {'resources': {'حديد': 2, 'خشب': 2}, 'xp': 12},
            'درع حديدي': {'resources': {'حديد': 5}, 'xp': 20},
            'درع ذهبي': {'resources': {'ذهب': 5}, 'xp': 25},
            'خبز': {'resources': {'قمح': 3}, 'xp': 5},
            'لحم مشوي': {'resources': {'لحم': 2, 'فحم': 1}, 'xp': 8}
        }
        if item not in recipes:
            return False, "❌ هذه الوصفة غير موجودة!"
        recipe = recipes[item]
        for res, amount in recipe['resources'].items():
            if self.inventory.get_item_count(user_id, 'resources', res) < amount:
                return False, f"❌ لا يوجد لديك {amount} من {res}"
        for res, amount in recipe['resources'].items():
            self.inventory.remove_item(user_id, 'resources', res, amount)
        category = 'tools'
        if 'درع' in item:
            category = 'armor'
        elif 'خبز' in item or 'لحم' in item:
            category = 'food'
        self.inventory.add_item(user_id, category, item, 1)
        xp = recipe['xp']
        self.bank.add_balance(user_id, xp * 2, f'صياغة {item}')
        return True, f"✅ تم صياغة {item}!\n📈 خبرة: +{xp}"
    
    async def fight(self, user_id):
        monsters = [
            {'name': 'زومبي', 'health': 20, 'xp': 15, 'money': 20},
            {'name': 'هيكل عظمي', 'health': 15, 'xp': 20, 'money': 25},
            {'name': 'عنكبوت', 'health': 12, 'xp': 18, 'money': 22},
            {'name': 'زاحف', 'health': 25, 'xp': 25, 'money': 30},
            {'name': 'إندرمان', 'health': 30, 'xp': 35, 'money': 50}
        ]
        monster = random.choice(monsters)
        user_data = self.bank.get_user_data(user_id)
        level = user_data['level']
        attack = 5 + (level * 2)
        player_health = 50 + (level * 5)
        monster_health = monster['health']
        while player_health > 0 and monster_health > 0:
            player_damage = random.randint(max(1, attack - 3), attack + 3)
            monster_health -= player_damage
            if monster_health <= 0:
                break
            monster_damage = random.randint(3, 8)
            player_health -= monster_damage
        if player_health > 0:
            xp = monster['xp'] + random.randint(0, 10)
            money = monster['money'] + random.randint(0, 20)
            self.bank.add_balance(user_id, money, f'قتل {monster["name"]}')
            reward_msg = ""
            if random.random() < 0.3:
                items = ['حديد', 'ذهب', 'ألماس', 'لحم', 'جلد']
                item = random.choice(items)
                amount = random.randint(1, 2)
                self.inventory.add_item(user_id, 'resources', item, amount)
                reward_msg = f"\n🎁 حصلت على {amount} {item}"
            return True, f"⚔️ **قتلت {monster['name']}!**\n\n❤️ صحتك: {player_health}\n💰 ربحت: {money} جنيه\n📈 خبرة: +{xp}{reward_msg}"
        else:
            self.bank.subtract_balance(user_id, 20, 'موت في القتال')
            return False, f"💀 **ماتت!**\n\n⚔️ {monster['name']} قتلك\n💸 خسرت 20 جنيه"

minecraft_game = MinecraftGame(bank_system, inventory_system)

# ============================================================
# ═══════════════════════════════════════════════════════════
# 🤖 MAIN BOT
# ═══════════════════════════════════════════════════════════

class Source_Asyuti:
    def __init__(self):
        self.client = None
        self.start_time = time.time()
        self.version = SOURCE_VERSION
        self.bot_name = SOURCE_NAME
        self.developer = OWNER[0]
        self.developer_id = OWNER_ID[0]
        
    async def start(self):
        self.client = Client(
            "Source_Asyuti",
            api_id=API_ID,
            api_hash=API_HASH,
            bot_token=BOT_TOKEN,
            plugins=dict(root="Maker")
        )
        await self.client.start()
        await setup_indexes(self.client)
        self.register_handlers()
        
        bot_info = await self.client.get_me()
        print("╔═══════════════════════════════════════════════╗")
        print("║  💿 SOURCE_ASYUTI - COMPLETE BOT           ║")
        print("║  👑 DEVELOPER: ASU_7M                      ║")
        print("║  🆔 ID: 8047857757                         ║")
        print("║  📅 Version: 5.0                           ║")
        print(f"║  🤖 @{bot_info.username}                    ║")
        print("║  🔒 ALL RIGHTS RESERVED © 2026             ║")
        print("╚═══════════════════════════════════════════════╝")
        
        try:
            await self.client.send_message(
                self.developer_id,
                f"✅ **{self.bot_name} شغال الآن!**\n\n"
                f"👑 المطور: @{self.developer}\n"
                f"🆔 ID: `{self.developer_id}`\n"
                f"📅 الإصدار: {self.version}\n"
                f"🔒 {COPYRIGHT}\n"
                f"⏰ بدء التشغيل: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            )
        except:
            pass
        
        await self.client.run_until_disconnected()
    
    def register_handlers(self):
        
        # ============================================================
        # 🎮 START & HELP
        # ============================================================
        
        @self.client.on_message(filters.command(["start", "ابدأ"]))
        async def start_command(client, message):
            if message.chat.type != ChatType.PRIVATE:
                return
            
            buttons = [
                [InlineKeyboardButton("🎵 تشغيل", callback_data="play_help"),
                 InlineKeyboardButton("💰 بنك", callback_data="bank_help")],
                [InlineKeyboardButton("🎮 ألعاب", callback_data="games_help"),
                 InlineKeyboardButton("🛡️ حماية", callback_data="protection_help")],
                [InlineKeyboardButton("👑 المطور", callback_data="developer_info"),
                 InlineKeyboardButton("📋 السورس", callback_data="source_info")]
            ]
            
            await message.reply(
                f"🎮 **مرحباً بك في {SOURCE_NAME}!**\n\n"
                f"👑 المطور: @{self.developer}\n"
                f"📅 الإصدار: {self.version}\n"
                f"🔒 {COPYRIGHT}\n\n"
                f"📌 اضغط على الأزرار للبدء",
                reply_markup=InlineKeyboardMarkup(buttons)
            )
        
        # ============================================================
        # 🔘 CALLBACK HANDLERS
        # ============================================================
        
        @self.client.on_callback_query()
        async def callback_handler(client, query):
            data = query.data
            user_id = query.from_user.id
            
            # Source Info
            if data == "source_info":
                await query.edit_message_text(
                    f"💿 **{SOURCE_NAME}**\n\n"
                    f"👑 المطور: @{self.developer}\n"
                    f"🆔 ID: `{self.developer_id}`\n"
                    f"📅 الإصدار: {self.version}\n"
                    f"🔒 {COPYRIGHT}",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
                    ])
                )
            
            # Developer Info
            elif data == "developer_info":
                await query.edit_message_text(
                    f"👑 **المطور:**\n\n"
                    f"📌 الاسم: @{self.developer}\n"
                    f"🆔 ID: `{self.developer_id}`\n"
                    f"💿 السورس: {SOURCE_NAME}\n"
                    f"🔒 {COPYRIGHT}",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
                    ])
                )
            
            # Play Help
            elif data == "play_help":
                await query.edit_message_text(
                    f"🎵 **أوامر التشغيل:**\n\n"
                    f"/play - تشغيل أغنية 🎵\n"
                    f"/pause - إيقاف مؤقت ⏸️\n"
                    f"/resume - استئناف ▶️\n"
                    f"/skip - تخطي ⏭️\n"
                    f"/stop - إيقاف ⏹️\n"
                    f"/queue - قائمة التشغيل 📋",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
                    ])
                )
            
            # Bank Help
            elif data == "bank_help":
                await query.edit_message_text(
                    f"💰 **نظام البنك:**\n\n"
                    f"/balance - عرض الرصيد 💵\n"
                    f"/daily - الراتب اليومي 💰\n"
                    f"/transfer - تحويل فلوس 📤\n"
                    f"/top - قائمة الأثرياء 🏆",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
                    ])
                )
            
            # Games Help
            elif data == "games_help":
                await query.edit_message_text(
                    f"🎮 **الألعاب:**\n\n"
                    f"/mine - تعدين ⛏️\n"
                    f"/hunt - صيد 🏹\n"
                    f"/fight - قتال ⚔️\n"
                    f"/craft - صياغة 🛠️\n"
                    f"/inventory - مخزوني 🎒\n"
                    f"/xo - اكس او (بالأزرار) ❌⭕",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
                    ])
                )
            
            # Protection Help
            elif data == "protection_help":
                await query.edit_message_text(
                    f"🛡️ **الحماية:**\n\n"
                    f"/mute - كتم مستخدم 🔇\n"
                    f"/ban - حظر مستخدم 🚫\n"
                    f"/unban - رفع الحظر ✅\n"
                    f"/warn - تحذير مستخدم ⚠️\n"
                    f"/warnings - عرض التحذيرات 📊\n"
                    f"/kick - طرد مستخدم 👢",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
                    ])
                )
            
            # Back to main
            elif data == "back_main":
                buttons = [
                    [InlineKeyboardButton("🎵 تشغيل", callback_data="play_help"),
                     InlineKeyboardButton("💰 بنك", callback_data="bank_help")],
                    [InlineKeyboardButton("🎮 ألعاب", callback_data="games_help"),
                     InlineKeyboardButton("🛡️ حماية", callback_data="protection_help")],
                    [InlineKeyboardButton("👑 المطور", callback_data="developer_info"),
                     InlineKeyboardButton("📋 السورس", callback_data="source_info")]
                ]
                await query.edit_message_text(
                    f"🎮 **مرحباً بك في {SOURCE_NAME}!**\n\n"
                    f"👑 المطور: @{self.developer}\n"
                    f"📅 الإصدار: {self.version}\n"
                    f"🔒 {COPYRIGHT}\n\n"
                    f"📌 اضغط على الأزرار للبدء",
                    reply_markup=InlineKeyboardMarkup(buttons)
                )
            
            # XO Game Callbacks
            elif data.startswith('xo_accept_'):
                waiting_id = int(data.split('_')[2])
                chat_id = query.message.chat.id
                if chat_id not in waiting_players:
                    await query.answer('⏰ انتهت الفرصة!', alert=True)
                    return
                waiting = waiting_players[chat_id]
                player1_id = waiting['player_id']
                if user_id == player1_id:
                    await query.answer('❌ لا يمكنك اللعب مع نفسك!', alert=True)
                    return
                if chat_id in xo_game.games:
                    await query.answer('⚠️ توجد لعبة نشطة!', alert=True)
                    return
                game = xo_game.new_game(chat_id, player1_id, user_id)
                del waiting_players[chat_id]
                await query.delete()
                board_buttons = self.create_board_buttons(game['board'], game['current_player'])
                await query.message.reply(
                    f"🎮 **بدء لعبة إكس أو!**\n\n"
                    f"❌ X: {waiting['player_name']}\n"
                    f"⭕ O: {query.from_user.first_name}\n\n"
                    f"{xo_game.display_board(game['board'])}\n\n"
                    f"⏳ دور {game['current_player']}",
                    reply_markup=InlineKeyboardMarkup(board_buttons)
                )
            
            elif data.startswith('xo_cancel_'):
                chat_id = query.message.chat.id
                if chat_id not in waiting_players:
                    await query.answer('⏰ انتهت الفرصة!', alert=True)
                    return
                if user_id != waiting_players[chat_id]['player_id']:
                    await query.answer('❌ هذا ليس طلبك!', alert=True)
                    return
                del waiting_players[chat_id]
                await query.delete()
            
            elif data.startswith('xo_move_'):
                position = int(data.split('_')[2])
                chat_id = query.message.chat.id
                success, msg = xo_game.make_move(chat_id, user_id, position)
                if success:
                    game = xo_game.games.get(chat_id)
                    if game and game['winner']:
                        await query.edit_message_text(
                            f"🎮 **انتهت اللعبة!**\n\n"
                            f"{msg}\n\n"
                            f"{xo_game.display_board(game['board'])}",
                            reply_markup=None
                        )
                        del xo_game.games[chat_id]
                    else:
                        board_buttons = self.create_board_buttons(game['board'], game['current_player'])
                        await query.edit_message_text(
                            f"🎮 **استمرار اللعب**\n\n"
                            f"{xo_game.display_board(game['board'])}\n\n"
                            f"⏳ دور {game['current_player']}",
                            reply_markup=InlineKeyboardMarkup(board_buttons)
                        )
                else:
                    await query.answer(msg, alert=True)
            
            elif data == "xo_end_game":
                chat_id = query.message.chat.id
                if chat_id in xo_game.games:
                    del xo_game.games[chat_id]
                    await query.edit_message_text("✅ تم إنهاء اللعبة", reply_markup=None)
            
            # Playback controls
            elif data in ["pause", "resume", "skip", "stop"]:
                await query.answer(f"✅ {data}", alert=True)
            
            elif data == "close_panel":
                await query.message.delete()
            
            elif data == "none":
                await query.answer("⏳ جاري التشغيل...")
            
            elif data == "seek_back":
                await query.answer("⏪ رجوع 10 ثواني", alert=True)
            elif data == "seek_forward":
                await query.answer("⏩ تقدم 10 ثواني", alert=True)
    
    def create_board_buttons(self, board, current_player):
        buttons = []
        for i in range(0, 9, 3):
            row = []
            for j in range(3):
                index = i + j
                symbol = board[index]
                if symbol == ' ':
                    row.append(InlineKeyboardButton(f"⬜ {index+1}", callback_data=f"xo_move_{index}"))
                else:
                    row.append(InlineKeyboardButton(f" {symbol} ", callback_data=f"xo_move_{index}"))
            buttons.append(row)
        buttons.append([InlineKeyboardButton("❌ إنهاء اللعبة", callback_data="xo_end_game")])
        return buttons
    
    def _get_uptime(self):
        uptime = time.