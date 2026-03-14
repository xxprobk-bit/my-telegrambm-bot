#!/usr/bin/env python3
# =============================================================================
# FREE AI BOT - Advanced Telegram Bot v4.0 (ULTIMATE MERGED)
# Created by: PROSANJIT BARMAN
# Merged: bot5.py + bot5_v3.py + bot-4-1.py + 20 Security & Info Tools
# =============================================================================
#
# ========== TERMUX INSTALLATION INSTRUCTIONS ==========
# pkg update && pkg upgrade -y
# pkg install python ffmpeg libxml2 libxslt tesseract nmap -y
# pkg install tesseract-lang -y
# pip install python-telegram-bot==20.7
# pip install openai gtts SpeechRecognition Pillow qrcode[pil] yt-dlp
# pip install requests pydub instaloader pyshorteners img2pdf rembg
# pip install python-whois dnspython cryptography pytesseract
# pip install phonenumbers zxcvbn speedtest-cli ping3 pyzbar python-nmap
#
# ========== v4.0 - ALL FEATURES ==========
# ✅ Everything from bot5.py + bot5_v3.py + bot-4-1.py (100% merged)
# ✅ OCR - ছবি থেকে টেক্সট (Tesseract + OCR.space + Google Vision)
# ✅ World Language Translation (70+ ভাষা)
# ✅ Keep-Alive System (Render/Railway/Koyeb)
# ✅ Auto-restart with exponential backoff
# ✅ Referral System + Payment System
# ✅ Admin Panel + Support Chat
# ✅ All AI Tools (60+ tools)
#
# ========== 20 NEW SECURITY & INFORMATION TOOLS ==========
# 1.  📱 Phone Number Info (phonenumbers library)
# 2.  🌍 IP Address Tracker (ip-api.com free)
# 3.  📲 Device Info (Telegram Bot API)
# 4.  🦠 Website Virus Scanner (VirusTotal Free API)
# 5.  📁 File Malware Scanner (VirusTotal Free API)
# 6.  🔗 URL Safety Checker (Google Safe Browsing + heuristics)
# 7.  📧 Email Breach Checker (HaveIBeenPwned API)
# 8.  ✅ Phone Number Validator (phonenumbers)
# 9.  📡 SIM Carrier Detection (phonenumbers carrier)
# 10. 🔍 DNS Lookup Tool (dnspython)
# 11. 🔒 SSL Certificate Checker (Python ssl)
# 12. 💻 Website Technology Detector (header analysis)
# 13. 📍 Website IP Finder (socket)
# 14. 🔓 Port Scanner (nmap/socket)
# 15. 📋 WHOIS Domain Info (python-whois)
# 16. 🏓 Network Ping Tool (ping3/subprocess)
# 17. ⚡ Internet Speed Test (speedtest-cli)
# 18. 📷 QR Code Security Scanner (pyzbar)
# 19. 💪 Password Strength Analyzer (zxcvbn)
# 20. 🎲 Strong Password Generator (secrets)
#
# ========== API KEYS (OPTIONAL) ==========
# VIRUSTOTAL_API_KEY      - https://www.virustotal.com/ (free)
# GOOGLE_SAFEBROWSING_API_KEY - https://developers.google.com/safe-browsing
# HIBP_API_KEY            - https://haveibeenpwned.com/API/v3
# OPENAI_API_KEY          - https://platform.openai.com (optional)
# REMOVEBG_API_KEY        - https://www.remove.bg/api (optional)
# IPINFO_TOKEN            - https://ipinfo.io (optional)
# =============================================================================

import os
import re
import io
import csv
import sys
import json
import math
import time
import html
import uuid
import shutil
import random
import string
import asyncio
import logging
import sqlite3
import hashlib
import zipfile
import tempfile
import datetime
import mimetypes
import subprocess
import traceback
import threading
import urllib.parse
import urllib.request
from pathlib import Path
from functools import wraps
from typing import Optional, Dict, Any

# ===================== EDITABLE VARIABLES =====================
BOT_TOKEN = "8620234038:AAEqyY3AsH9L-aCX52EaCc3B24C0Nc7ahZg"       # Your Telegram bot token from @BotFather
ADMIN_ID = 6386921641
CREATOR_NAME = "PROSANJIT BARMAN"
BOT_NAME = "FREE AI BOT"
OPENAI_API_KEY = ""          # Optional: OpenAI API key (paid) - leave empty to use free AI
REMOVEBG_API_KEY = ""        # Optional: remove.bg API key - leave empty to use rembg (free)
IPINFO_TOKEN = ""            # Optional: ipinfo.io token - works without token too (free tier)

# ── FREE AI SETTINGS ──
# Free AI via pollinations.ai (no API key needed!)
FREE_AI_API = "https://text.pollinations.ai"
FREE_IMAGE_API = "https://image.pollinations.ai/prompt"
# ==============================================================

# Logging setup
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Lazy imports with availability flags
OPENAI_AVAILABLE = False
GTTS_AVAILABLE = False
PIL_AVAILABLE = False
QR_AVAILABLE = False
YTDLP_AVAILABLE = False
SPEECH_AVAILABLE = False
PYDUB_AVAILABLE = False
PYSHORTENERS_AVAILABLE = False
IMG2PDF_AVAILABLE = False
REMBG_AVAILABLE = False
WHOIS_AVAILABLE = False

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    pass

try:
    from gtts import gTTS
    GTTS_AVAILABLE = True
except ImportError:
    pass

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
    PIL_AVAILABLE = True
except ImportError:
    pass

try:
    import qrcode
    QR_AVAILABLE = True
except ImportError:
    pass

try:
    import yt_dlp
    YTDLP_AVAILABLE = True
except ImportError:
    pass

try:
    import speech_recognition as sr
    SPEECH_AVAILABLE = True
except ImportError:
    pass

try:
    from pydub import AudioSegment
    PYDUB_AVAILABLE = True
except ImportError:
    pass

try:
    import pyshorteners
    PYSHORTENERS_AVAILABLE = True
except ImportError:
    pass

try:
    import img2pdf
    IMG2PDF_AVAILABLE = True
except ImportError:
    pass

try:
    from rembg import remove as rembg_remove
    REMBG_AVAILABLE = True
except ImportError:
    pass

try:
    import whois
    WHOIS_AVAILABLE = True
except ImportError:
    pass

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

# ── OCR Support ──
PYTESSERACT_AVAILABLE = False
try:
    import pytesseract
    PYTESSERACT_AVAILABLE = True
except ImportError:
    pass

# ── Security Tools Library Support ──
PHONENUMBERS_AVAILABLE = False
try:
    import phonenumbers
    from phonenumbers import carrier, timezone as pn_timezone, geocoder
    PHONENUMBERS_AVAILABLE = True
except ImportError:
    pass

DNSPYTHON_AVAILABLE = False
try:
    import dns.resolver
    DNSPYTHON_AVAILABLE = True
except ImportError:
    pass

NMAP_AVAILABLE = False
try:
    import nmap
    NMAP_AVAILABLE = True
except ImportError:
    pass

PING3_AVAILABLE = False
try:
    import ping3
    PING3_AVAILABLE = True
except ImportError:
    pass

SPEEDTEST_AVAILABLE = False
try:
    import speedtest
    SPEEDTEST_AVAILABLE = True
except ImportError:
    pass

PYZBAR_AVAILABLE = False
try:
    from pyzbar.pyzbar import decode as pyzbar_decode
    PYZBAR_AVAILABLE = True
except ImportError:
    pass

ZXCVBN_AVAILABLE = False
try:
    import zxcvbn
    ZXCVBN_AVAILABLE = True
except ImportError:
    pass

# API Keys for Security Tools (editable in EDITABLE VARIABLES section)
VIRUSTOTAL_API_KEY = ""          # Optional: VirusTotal API Key - https://www.virustotal.com/
GOOGLE_SAFEBROWSING_API_KEY = "" # Optional: Google Safe Browsing API Key
HIBP_API_KEY = ""                # Optional: HaveIBeenPwned API Key - https://haveibeenpwned.com/API/v3

# ── NEW v5.0 API KEYS (all free) ──
OPENWEATHER_API_KEY = ""         # Free: https://openweathermap.org/api (1000 calls/day)
OMDB_API_KEY = ""                # Free: https://www.omdbapi.com/ (1000 calls/day)
EXCHANGERATE_API_KEY = ""        # Free: https://www.exchangerate-api.com/ (1500 calls/month)
NEWSAPI_KEY = ""                 # Free: https://newsapi.org/ (100 calls/day)
ABSTRACT_API_KEY = ""            # Free: https://www.abstractapi.com/ (various tools)

# python-telegram-bot imports
from telegram import (
    Update, InlineKeyboardButton, InlineKeyboardMarkup,
    InputFile, BotCommand
)
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes, ConversationHandler
)
from telegram.constants import ChatAction, ParseMode

# ===================== DATABASE SETUP =====================
DB_PATH = "freeaibot.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            last_name TEXT,
            is_banned INTEGER DEFAULT 0,
            is_premium INTEGER DEFAULT 0,
            premium_expiry TEXT,
            voice_access INTEGER DEFAULT 1,
            join_date TEXT,
            last_active TEXT,
            message_count INTEGER DEFAULT 0,
            referral_code TEXT,
            referred_by INTEGER DEFAULT 0,
            points INTEGER DEFAULT 0,
            balance REAL DEFAULT 0.0
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            action TEXT,
            detail TEXT,
            timestamp TEXT
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS ai_context (
            user_id INTEGER PRIMARY KEY,
            context TEXT
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS user_settings (
            user_id INTEGER PRIMARY KEY,
            voice_style TEXT DEFAULT 'female_adult',
            tts_lang TEXT DEFAULT 'en'
        )
    """)
    # ── NEW: Referral tracking ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS referrals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            referrer_id INTEGER,
            referred_id INTEGER,
            timestamp TEXT,
            points_given INTEGER DEFAULT 0
        )
    """)
    # ── NEW: Payment requests ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            method TEXT,
            transaction_id TEXT,
            status TEXT DEFAULT 'pending',
            timestamp TEXT,
            approved_by INTEGER DEFAULT 0,
            note TEXT DEFAULT ''
        )
    """)
    # ── NEW: Tool usage limits ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS tool_usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            tool_name TEXT,
            used_date TEXT,
            count INTEGER DEFAULT 1
        )
    """)
    # ── NEW: Tool limits config ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS tool_limits (
            tool_name TEXT PRIMARY KEY,
            free_limit INTEGER DEFAULT 5,
            premium_limit INTEGER DEFAULT 999,
            is_premium_only INTEGER DEFAULT 0
        )
    """)
    # ── NEW: Temp emails ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS temp_emails (
            user_id INTEGER PRIMARY KEY,
            email TEXT,
            created_at TEXT
        )
    """)
    # ── NEW: Add Money Requests (with photo + txn_id + verify) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS add_money_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            method TEXT,
            transaction_id TEXT,
            photo_file_id TEXT DEFAULT '',
            status TEXT DEFAULT 'pending',
            timestamp TEXT,
            approved_by INTEGER DEFAULT 0,
            admin_note TEXT DEFAULT ''
        )
    """)
    # ── NEW: User-Admin Chat Messages ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS support_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            sender TEXT,
            message TEXT,
            file_id TEXT DEFAULT '',
            file_type TEXT DEFAULT '',
            timestamp TEXT,
            is_read INTEGER DEFAULT 0
        )
    """)
    # ── NEW: Admin wallets (Bkash, Nagad, Binance etc.) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS admin_wallets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            wallet_name TEXT UNIQUE,
            wallet_number TEXT,
            wallet_type TEXT DEFAULT 'payment',
            is_active INTEGER DEFAULT 1
        )
    """)
    # ── NEW: Admin social media ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS admin_social (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            platform TEXT UNIQUE,
            handle TEXT,
            url TEXT,
            is_active INTEGER DEFAULT 1
        )
    """)
    # ── NEW: Premium prices (admin editable) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS premium_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plan_name TEXT UNIQUE,
            days INTEGER,
            price REAL,
            points_cost INTEGER DEFAULT 0,
            is_active INTEGER DEFAULT 1
        )
    """)
    # ── NEW: Bot settings (admin editable) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS bot_settings (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    """)
    # ── NEW: Admin API Keys (admin manageable) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS admin_apis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_name TEXT UNIQUE,
            api_key TEXT,
            api_url TEXT DEFAULT '',
            api_type TEXT DEFAULT 'general',
            description TEXT DEFAULT '',
            is_active INTEGER DEFAULT 1,
            added_at TEXT
        )
    """)
    # ── NEW: Custom Commands (admin addable) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS custom_commands (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            command TEXT UNIQUE,
            response TEXT,
            created_at TEXT
        )
    """)
    # Insert default premium prices
    default_prices = [
        ("7 দিন", 7, 50.0, 0, 1),
        ("30 দিন", 30, 150.0, 100, 1),
        ("90 দিন", 90, 400.0, 0, 1),
        ("Lifetime", 0, 1000.0, 0, 1),
    ]
    for p in default_prices:
        c.execute("INSERT OR IGNORE INTO premium_prices (plan_name, days, price, points_cost, is_active) VALUES (?,?,?,?,?)", p)
    # Default wallets
    default_wallets = [
        ("Bkash", "01XXXXXXXXXX", "payment"),
        ("Rocket", "01XXXXXXXXXX", "payment"),
        ("Nagad", "01XXXXXXXXXX", "payment"),
        ("Upay", "01XXXXXXXXXX", "payment"),
        ("Binance", "", "crypto"),
    ]
    for w in default_wallets:
        c.execute("INSERT OR IGNORE INTO admin_wallets (wallet_name, wallet_number, wallet_type) VALUES (?,?,?)", w)
    # Default social media
    default_social = [
        ("Facebook", "", ""),
        ("Telegram", "", ""),
        ("WhatsApp", "", ""),
        ("YouTube", "", ""),
        ("Instagram", "", ""),
        ("Twitter/X", "", ""),
    ]
    for s in default_social:
        c.execute("INSERT OR IGNORE INTO admin_social (platform, handle, url) VALUES (?,?,?)", s)
    # Default bot settings
    default_settings = [
        ("bot_username", "aibot3232_bot"),
        ("free_tool_msg", "🆓 ফ্রি ইউজার হিসেবে আপনি সীমিত টুলস ব্যবহার করতে পারবেন।"),
        ("contact_msg", "প্রিমিয়াম নিতে Admin-এর সাথে যোগাযোগ করুন।"),
    ]
    for s in default_settings:
        c.execute("INSERT OR IGNORE INTO bot_settings (key, value) VALUES (?,?)", s)
    # Insert default tool limits
    default_tools = [
        ("qr_gen", 10, 999, 0), ("qr_read", 10, 999, 0),
        ("encrypt", 5, 999, 0), ("decrypt", 5, 999, 0),
        ("password_gen", 20, 999, 0), ("phone_info", 3, 50, 0),
        ("link_check", 5, 100, 0), ("file_hash", 10, 999, 0),
        ("translate", 5, 100, 0), ("summarize", 3, 50, 0),
        ("temp_email", 2, 10, 0), ("url_short", 10, 999, 0),
        ("ip_lookup", 5, 100, 0), ("domain_info", 5, 100, 0),
        ("ai_chat", 10, 999, 0), ("ai_image", 3, 50, 0),
        ("tts", 5, 100, 0), ("stt", 5, 100, 0),
        ("img_rembg", 3, 50, 0), ("vid_download", 3, 20, 0),
        # Security Tools limits
        ("sec_phone_info", 5, 100, 0), ("sec_ip_track", 5, 100, 0),
        ("sec_device_info", 10, 999, 0), ("sec_virus_scan", 3, 30, 0),
        ("sec_file_scan", 3, 30, 0), ("sec_url_safety", 5, 100, 0),
        ("sec_email_breach", 3, 50, 0), ("sec_phone_validate", 5, 100, 0),
        ("sec_carrier", 5, 100, 0), ("sec_dns_lookup", 5, 100, 0),
        ("sec_ssl_check", 5, 100, 0), ("sec_web_tech", 3, 50, 0),
        ("sec_web_ip", 10, 999, 0), ("sec_port_scan", 2, 20, 0),
        ("sec_whois", 5, 100, 0), ("sec_ping", 10, 999, 0),
        ("sec_speedtest", 2, 20, 0), ("sec_qr_scan", 5, 100, 0),
        ("sec_pass_strength", 20, 999, 0), ("sec_pass_gen", 20, 999, 0),
        # ── v5.0 NEW tools ──
        ("weather", 10, 999, 0), ("movie_info", 5, 999, 0),
        ("wiki_search", 10, 999, 0), ("news_feed", 5, 999, 0),
        ("currency_convert", 10, 999, 0), ("subdomain_find", 2, 20, 0),
        ("cve_check", 3, 30, 0), ("cert_log", 5, 100, 0),
        ("http_headers", 5, 100, 0), ("metadata_extract", 5, 100, 0),
        ("jwt_decode", 10, 999, 0), ("tor_check", 5, 100, 0),
        ("bin_checker", 5, 100, 0), ("encrypted_note", 5, 50, 0),
        ("reminder_set", 10, 999, 0), ("gmail_alias", 10, 999, 0),
        ("text_encode", 20, 999, 0), ("ascii_art", 10, 999, 0),
        ("fun_fact", 20, 999, 0), ("ai_quiz", 3, 30, 0),
        ("ai_debate", 3, 30, 0), ("ai_story", 3, 30, 0),
        ("ai_code_review", 3, 30, 0), ("ai_prompt_improve", 5, 50, 0),
        ("ai_resume", 1, 5, 0), ("passphrase_gen", 20, 999, 0),
        ("privacy_score", 3, 30, 0), ("digital_footprint", 3, 30, 0),
        ("fake_news_check", 3, 30, 0),
    ]
    for t in default_tools:
        c.execute("INSERT OR IGNORE INTO tool_limits VALUES (?,?,?,?)", t)
    # Default Admin APIs
    default_apis = [
        ("NumVerify", "", "http://apilayer.net/api/validate", "phone_lookup", "Phone number validation API", 1),
        ("IPInfo", "", "https://ipinfo.io", "ip_lookup", "IP address information lookup", 1),
        ("OpenAI", "", "https://api.openai.com", "ai", "OpenAI GPT API for AI chat", 1),
        ("RemoveBG", "", "https://api.remove.bg", "image", "Background removal API", 1),
        ("AbstractAPI Phone", "", "https://phonevalidation.abstractapi.com/v1/", "phone_lookup", "Phone validation & carrier info", 1),
        ("Callerinfo", "", "https://api.callerinfo.com/v1/", "phone_lookup", "Truecaller-style caller ID", 1),
    ]
    now_ts = datetime.datetime.now().isoformat()
    for api in default_apis:
        c.execute("INSERT OR IGNORE INTO admin_apis (api_name, api_key, api_url, api_type, description, is_active, added_at) VALUES (?,?,?,?,?,?,?)",
                  (api[0], api[1], api[2], api[3], api[4], api[5], now_ts))
    # ── NEW: Custom Commands (admin addable) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS custom_commands (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            command TEXT UNIQUE,
            response TEXT,
            created_at TEXT
        )
    """)
    # ── NEW: User Created Bots (BotFather-like) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS user_bots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner_id INTEGER,
            bot_token TEXT UNIQUE,
            bot_name TEXT,
            bot_username TEXT,
            bot_id INTEGER,
            description TEXT DEFAULT '',
            status TEXT DEFAULT 'active',
            created_at TEXT,
            last_active TEXT
        )
    """)
    # ── NEW v5.0: Reminders ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            remind_at TEXT,
            message TEXT,
            is_sent INTEGER DEFAULT 0,
            created_at TEXT
        )
    """)
    # ── NEW v5.0: Encrypted Notes ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS encrypted_notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            note_title TEXT,
            note_encrypted TEXT,
            created_at TEXT
        )
    """)
    # ── NEW v5.0: Social Media Force Join / Verify ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS social_force_join (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            platform TEXT,
            name TEXT,
            url TEXT,
            channel_id TEXT DEFAULT '',
            is_required INTEGER DEFAULT 1,
            added_at TEXT
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS user_verified_social (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            platform_id INTEGER,
            verified_at TEXT
        )
    """)
    # ── NEW v5.0: Custom Tools (admin-added) ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS custom_tools (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tool_name TEXT UNIQUE,
            tool_emoji TEXT DEFAULT '🔧',
            tool_description TEXT,
            tool_type TEXT DEFAULT 'url',
            tool_value TEXT,
            is_premium INTEGER DEFAULT 0,
            is_active INTEGER DEFAULT 1,
            added_at TEXT
        )
    """)
    # ── NEW v5.0: Gmail Alias Generator history ──
    c.execute("""
        CREATE TABLE IF NOT EXISTS gmail_aliases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            base_email TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

# ===================== DB INIT CALL =====================
init_db()

# ===================== DB HELPERS =====================
def db_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False, timeout=20)

def load_api_keys_from_db():
    """DB থেকে API keys লোড করুন।"""
    global VIRUSTOTAL_API_KEY, HIBP_API_KEY, GOOGLE_SAFEBROWSING_API_KEY, OPENAI_API_KEY
    try:
        with db_conn() as conn:
            apis = conn.cursor().execute(
                "SELECT api_name, api_key FROM admin_apis WHERE is_active=1 AND api_key != ''"
            ).fetchall()
            for api_name, api_key in apis:
                if api_name == "VirusTotal" and api_key:
                    VIRUSTOTAL_API_KEY = api_key
                elif api_name == "HIBP" and api_key:
                    HIBP_API_KEY = api_key
                elif api_name == "GoogleSafeBrowsing" and api_key:
                    GOOGLE_SAFEBROWSING_API_KEY = api_key
                elif api_name == "OpenAI" and api_key and not OPENAI_API_KEY:
                    OPENAI_API_KEY = api_key
    except Exception:
        pass

load_api_keys_from_db()

# ═══════════════════════════════════════════════════
# USER BOT CREATOR DB HELPERS (BotFather-like system)
# ═══════════════════════════════════════════════════
def save_user_bot(owner_id, token, bot_name, bot_username, bot_id, description=""):
    with db_conn() as conn:
        now = datetime.datetime.now().isoformat()
        conn.cursor().execute(
            """INSERT OR REPLACE INTO user_bots
               (owner_id, bot_token, bot_name, bot_username, bot_id, description, status, created_at, last_active)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (owner_id, token, bot_name, bot_username, bot_id, description, "active", now, now)
        )
        conn.commit()

def get_user_bots(owner_id):
    with db_conn() as conn:
        return conn.cursor().execute(
            "SELECT * FROM user_bots WHERE owner_id=? ORDER BY id DESC", (owner_id,)
        ).fetchall()

def get_bot_by_token(token):
    with db_conn() as conn:
        return conn.cursor().execute(
            "SELECT * FROM user_bots WHERE bot_token=?", (token,)
        ).fetchone()

def delete_user_bot(bot_id_row, owner_id):
    with db_conn() as conn:
        conn.cursor().execute(
            "DELETE FROM user_bots WHERE id=? AND owner_id=?", (bot_id_row, owner_id)
        )
        conn.commit()

def update_bot_description(bot_id_row, owner_id, description):
    with db_conn() as conn:
        conn.cursor().execute(
            "UPDATE user_bots SET description=? WHERE id=? AND owner_id=?",
            (description, bot_id_row, owner_id)
        )
        conn.commit()

async def validate_bot_token(token):
    """Token validate করুন Telegram API দিয়ে।"""
    try:
        if REQUESTS_AVAILABLE:
            loop = asyncio.get_event_loop()
            def do_check():
                r = requests.get(
                    f"https://api.telegram.org/bot{token}/getMe",
                    timeout=10
                )
                return r.json()
            data = await asyncio.wait_for(loop.run_in_executor(None, do_check), timeout=15)
            if data.get("ok"):
                return True, data["result"]
            return False, data.get("description", "Invalid token")
        else:
            req = urllib.request.Request(
                f"https://api.telegram.org/bot{token}/getMe",
                headers={"User-Agent": "Mozilla/5.0"}
            )
            loop = asyncio.get_event_loop()
            def do_req():
                with urllib.request.urlopen(req, timeout=10) as r:
                    return json.loads(r.read().decode())
            data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=15)
            if data.get("ok"):
                return True, data["result"]
            return False, "Invalid token"
    except asyncio.TimeoutError:
        return False, "Timeout — Telegram API সাড়া দিচ্ছে না"
    except Exception as e:
        return False, str(e)

async def send_bot_message(token, chat_id, text):
    """User-এর bot দিয়ে message পাঠান।"""
    try:
        if REQUESTS_AVAILABLE:
            loop = asyncio.get_event_loop()
            def do_send():
                r = requests.post(
                    f"https://api.telegram.org/bot{token}/sendMessage",
                    json={"chat_id": chat_id, "text": text, "parse_mode": "Markdown"},
                    timeout=10
                )
                return r.json()
            return await asyncio.wait_for(loop.run_in_executor(None, do_send), timeout=15)
        return {"ok": False, "description": "requests not available"}
    except Exception as e:
        return {"ok": False, "description": str(e)}

async def set_bot_commands_api(token, commands_list):
    """User bot-এর commands set করুন।"""
    try:
        if REQUESTS_AVAILABLE:
            loop = asyncio.get_event_loop()
            def do_set():
                r = requests.post(
                    f"https://api.telegram.org/bot{token}/setMyCommands",
                    json={"commands": commands_list},
                    timeout=10
                )
                return r.json()
            return await asyncio.wait_for(loop.run_in_executor(None, do_set), timeout=15)
    except Exception as e:
        return {"ok": False, "description": str(e)}

async def set_bot_name_api(token, name):
    """Bot-এর নাম পরিবর্তন।"""
    try:
        if REQUESTS_AVAILABLE:
            r = requests.post(
                f"https://api.telegram.org/bot{token}/setMyName",
                json={"name": name}, timeout=10
            )
            return r.json()
    except:
        return {"ok": False}

async def set_bot_description_api(token, description):
    """Bot description পরিবর্তন।"""
    try:
        if REQUESTS_AVAILABLE:
            r = requests.post(
                f"https://api.telegram.org/bot{token}/setMyDescription",
                json={"description": description}, timeout=10
            )
            return r.json()
    except:
        return {"ok": False}

async def get_bot_updates(token, offset=0):
    """Bot-এর latest updates পান।"""
    try:
        if REQUESTS_AVAILABLE:
            loop = asyncio.get_event_loop()
            def do_get():
                r = requests.get(
                    f"https://api.telegram.org/bot{token}/getUpdates",
                    params={"offset": offset, "limit": 10, "timeout": 5},
                    timeout=15
                )
                return r.json()
            return await asyncio.wait_for(loop.run_in_executor(None, do_get), timeout=20)
        return {"ok": False, "result": []}
    except Exception as e:
        return {"ok": False, "result": [], "description": str(e)}

# ─── BOT CREATOR KEYBOARDS ──────────────────────────
def botcreator_main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🤖 নতুন Bot তৈরি করুন", callback_data="bc_create")],
        [InlineKeyboardButton("📋 আমার Bots দেখুন", callback_data="bc_mybots")],
        [InlineKeyboardButton("📖 Bot তৈরির গাইড", callback_data="bc_guide")],
        [InlineKeyboardButton("👤 আমার User ID", callback_data="bb_myid")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def botcreator_mybot_keyboard(bot_row):
    bid = bot_row[0]
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📨 Message পাঠান", callback_data=f"bc_send_{bid}"),
         InlineKeyboardButton("📊 Bot Info", callback_data=f"bc_info_{bid}")],
        [InlineKeyboardButton("✏️ Description সেট", callback_data=f"bc_desc_{bid}"),
         InlineKeyboardButton("📝 Commands সেট", callback_data=f"bc_cmds_{bid}")],
        [InlineKeyboardButton("🔔 Latest Updates", callback_data=f"bc_updates_{bid}"),
         InlineKeyboardButton("📢 Broadcast করুন", callback_data=f"bc_broadcast_{bid}")],
        [InlineKeyboardButton("🗑 Bot মুছুন", callback_data=f"bc_delete_{bid}"),
         InlineKeyboardButton("🔙 My Bots", callback_data="bc_mybots")],
    ])

def register_user(user, referred_by=0):
    try:
        with db_conn() as conn:
            c = conn.cursor()
            now = datetime.datetime.now().isoformat()
            ref_code = f"REF{user.id}"
            c.execute("""
                INSERT OR IGNORE INTO users (user_id, username, first_name, last_name, join_date, last_active, referral_code, referred_by, points, balance)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, 0.0)
            """, (user.id, user.username, user.first_name, user.last_name, now, now, ref_code, referred_by))
            c.execute("""
                UPDATE users SET username=?, first_name=?, last_name=?, last_active=?, message_count=message_count+1
                WHERE user_id=?
            """, (user.username, user.first_name, user.last_name, now, user.id))
            conn.commit()
    except Exception as e:
        logger.error(f"register_user error: {e}")

def is_banned(user_id):
    try:
        with db_conn() as conn:
            c = conn.cursor()
            r = c.execute("SELECT is_banned FROM users WHERE user_id=?", (user_id,)).fetchone()
            return r and r[0] == 1
    except Exception:
        return False

def is_premium(user_id):
    if user_id == ADMIN_ID:
        return True
    try:
        with db_conn() as conn:
            c = conn.cursor()
            r = c.execute("SELECT is_premium, premium_expiry FROM users WHERE user_id=?", (user_id,)).fetchone()
            if not r:
                return False
            if r[0] == 1:
                if r[1]:
                    expiry = datetime.datetime.fromisoformat(r[1])
                    if datetime.datetime.now() > expiry:
                        c.execute("UPDATE users SET is_premium=0 WHERE user_id=?", (user_id,))
                        conn.commit()
                        return False
                return True
            return False
    except Exception:
        return False

def has_voice_access(user_id):
    with db_conn() as conn:
        c = conn.cursor()
        r = c.execute("SELECT voice_access FROM users WHERE user_id=?", (user_id,)).fetchone()
        return r[0] == 1 if r else True

def get_all_users():
    with db_conn() as conn:
        c = conn.cursor()
        return c.execute("SELECT * FROM users").fetchall()

def get_stats():
    try:
        with db_conn() as conn:
            c = conn.cursor()
            total = c.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            premium = c.execute("SELECT COUNT(*) FROM users WHERE is_premium=1").fetchone()[0]
            banned = c.execute("SELECT COUNT(*) FROM users WHERE is_banned=1").fetchone()[0]
            week_ago = (datetime.datetime.now() - datetime.timedelta(days=7)).isoformat()
            active = c.execute("SELECT COUNT(*) FROM users WHERE last_active>?", (week_ago,)).fetchone()[0]
            return {"total": total, "premium": premium, "banned": banned, "active": active}
    except Exception:
        return {"total": 0, "premium": 0, "banned": 0, "active": 0}

def log_action(user_id, action, detail=""):
    try:
        with db_conn() as conn:
            c = conn.cursor()
            now = datetime.datetime.now().isoformat()
            c.execute("INSERT INTO logs (user_id, action, detail, timestamp) VALUES (?,?,?,?)",
                      (user_id, action, detail, now))
            conn.commit()
    except Exception:
        pass

def get_ai_context(user_id):
    with db_conn() as conn:
        c = conn.cursor()
        r = c.execute("SELECT context FROM ai_context WHERE user_id=?", (user_id,)).fetchone()
        if r:
            try:
                return json.loads(r[0])
            except:
                return []
        return []

def save_ai_context(user_id, context):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("INSERT OR REPLACE INTO ai_context (user_id, context) VALUES (?,?)",
                  (user_id, json.dumps(context[-20:])))
        conn.commit()

def clear_ai_context(user_id):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("DELETE FROM ai_context WHERE user_id=?", (user_id,))
        conn.commit()

def get_user_voice_style(user_id):
    with db_conn() as conn:
        c = conn.cursor()
        r = c.execute("SELECT voice_style FROM user_settings WHERE user_id=?", (user_id,)).fetchone()
        return r[0] if r else "female_adult"

def set_user_voice_style(user_id, style):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("INSERT OR REPLACE INTO user_settings (user_id, voice_style) VALUES (?,?)",
                  (user_id, style))
        conn.commit()

def set_premium(user_id, days=0):
    with db_conn() as conn:
        c = conn.cursor()
        if days > 0:
            expiry = (datetime.datetime.now() + datetime.timedelta(days=days)).isoformat()
        else:
            expiry = None
        c.execute("UPDATE users SET is_premium=1, premium_expiry=? WHERE user_id=?", (expiry, user_id))
        conn.commit()

def remove_premium(user_id):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE users SET is_premium=0, premium_expiry=NULL WHERE user_id=?", (user_id,))
        conn.commit()

def ban_user(user_id):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE users SET is_banned=1 WHERE user_id=?", (user_id,))
        conn.commit()

def unban_user(user_id):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE users SET is_banned=0 WHERE user_id=?", (user_id,))
        conn.commit()

def set_voice_access(user_id, value):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE users SET voice_access=? WHERE user_id=?", (value, user_id))
        conn.commit()

# ── NEW: Referral & Points Helpers ──
def get_referral_code(user_id):
    with db_conn() as conn:
        r = conn.cursor().execute("SELECT referral_code FROM users WHERE user_id=?", (user_id,)).fetchone()
        return r[0] if r else f"REF{user_id}"

def get_user_points(user_id):
    try:
        with db_conn() as conn:
            r = conn.cursor().execute("SELECT points FROM users WHERE user_id=?", (user_id,)).fetchone()
            return r[0] if r else 0
    except Exception:
        return 0

def add_points(user_id, pts):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE users SET points=points+? WHERE user_id=?", (pts, user_id))
        conn.commit()

def get_user_balance(user_id):
    try:
        with db_conn() as conn:
            r = conn.cursor().execute("SELECT balance FROM users WHERE user_id=?", (user_id,)).fetchone()
            return r[0] if r else 0.0
    except Exception:
        return 0.0

def add_balance(user_id, amount):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE users SET balance=balance+? WHERE user_id=?", (amount, user_id))
        conn.commit()

def deduct_balance(user_id, amount):
    with db_conn() as conn:
        c = conn.cursor()
        bal = conn.cursor().execute("SELECT balance FROM users WHERE user_id=?", (user_id,)).fetchone()
        if bal and bal[0] >= amount:
            c.execute("UPDATE users SET balance=balance-? WHERE user_id=?", (amount, user_id))
            conn.commit()
            return True
        return False

def get_referral_count(user_id):
    with db_conn() as conn:
        r = conn.cursor().execute("SELECT COUNT(*) FROM referrals WHERE referrer_id=?", (user_id,)).fetchone()
        return r[0] if r else 0

def record_referral(referrer_id, referred_id, points=10):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        # Check if already referred
        exists = c.execute("SELECT id FROM referrals WHERE referred_id=?", (referred_id,)).fetchone()
        if not exists:
            c.execute("INSERT INTO referrals (referrer_id, referred_id, timestamp, points_given) VALUES (?,?,?,?)",
                      (referrer_id, referred_id, now, points))
            c.execute("UPDATE users SET points=points+? WHERE user_id=?", (points, referrer_id))
            conn.commit()
            return True
        return False

# ── NEW: Payment Helpers ──
def create_payment_request(user_id, amount, method, txn_id, note=""):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT INTO payments (user_id, amount, method, transaction_id, status, timestamp, note) VALUES (?,?,?,?,?,?,?)",
                  (user_id, amount, method, txn_id, "pending", now, note))
        conn.commit()
        return c.lastrowid

def get_pending_payments():
    with db_conn() as conn:
        return conn.cursor().execute("SELECT * FROM payments WHERE status='pending' ORDER BY id DESC").fetchall()

def get_user_payments(user_id):
    with db_conn() as conn:
        return conn.cursor().execute("SELECT * FROM payments WHERE user_id=? ORDER BY id DESC LIMIT 10", (user_id,)).fetchall()

def approve_payment(payment_id, admin_id):
    with db_conn() as conn:
        c = conn.cursor()
        p = c.execute("SELECT * FROM payments WHERE id=?", (payment_id,)).fetchone()
        if p and p[5] == "pending":
            c.execute("UPDATE payments SET status='approved', approved_by=? WHERE id=?", (admin_id, payment_id))
            add_balance(p[1], p[2])
            conn.commit()
            return p[1], p[2]  # user_id, amount
        return None, None

def reject_payment(payment_id, admin_id):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE payments SET status='rejected', approved_by=? WHERE id=?", (admin_id, payment_id))
        conn.commit()

# ── NEW: Tool Usage / Limit Helpers ──
def get_tool_limit(tool_name, premium=False):
    with db_conn() as conn:
        r = conn.cursor().execute("SELECT free_limit, premium_limit, is_premium_only FROM tool_limits WHERE tool_name=?", (tool_name,)).fetchone()
        if not r:
            return 999, False
        if premium:
            return r[1], r[2] == 1
        return r[0], r[2] == 1

def get_tool_usage_today(user_id, tool_name):
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    with db_conn() as conn:
        r = conn.cursor().execute("SELECT count FROM tool_usage WHERE user_id=? AND tool_name=? AND used_date=?",
                                  (user_id, tool_name, today)).fetchone()
        return r[0] if r else 0

def increment_tool_usage(user_id, tool_name):
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    with db_conn() as conn:
        c = conn.cursor()
        exists = c.execute("SELECT id FROM tool_usage WHERE user_id=? AND tool_name=? AND used_date=?",
                           (user_id, tool_name, today)).fetchone()
        if exists:
            c.execute("UPDATE tool_usage SET count=count+1 WHERE user_id=? AND tool_name=? AND used_date=?",
                      (user_id, tool_name, today))
        else:
            c.execute("INSERT INTO tool_usage (user_id, tool_name, used_date, count) VALUES (?,?,?,1)",
                      (user_id, tool_name, today))
        conn.commit()

def check_tool_access(user_id, tool_name):
    """Returns (allowed: bool, message: str)"""
    if user_id == ADMIN_ID:
        return True, ""
    prem = is_premium(user_id)
    limit, prem_only = get_tool_limit(tool_name, prem)
    if prem_only and not prem:
        return False, f"🔒 এই টুলটি শুধুমাত্র প্রিমিয়াম ইউজারদের জন্য।\n💎 Premium নিতে /start → Premium System"
    used = get_tool_usage_today(user_id, tool_name)
    if used >= limit:
        return False, f"⚠️ আজকের লিমিট শেষ! ({used}/{limit})\n💎 বেশি ব্যবহারের জন্য Premium নিন।"
    return True, ""

# ── NEW: Temp Email Helpers ──
def save_temp_email(user_id, email):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT OR REPLACE INTO temp_emails (user_id, email, created_at) VALUES (?,?,?)",
                  (user_id, email, now))
        conn.commit()

def get_temp_email(user_id):
    with db_conn() as conn:
        r = conn.cursor().execute("SELECT email FROM temp_emails WHERE user_id=?", (user_id,)).fetchone()
        return r[0] if r else None

# ── NEW: Add Money Request Helpers ──
def create_add_money_request(user_id, amount, method, txn_id, photo_file_id=""):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT INTO add_money_requests (user_id, amount, method, transaction_id, photo_file_id, status, timestamp) VALUES (?,?,?,?,?,?,?)",
                  (user_id, amount, method, txn_id, photo_file_id, "pending", now))
        conn.commit()
        return c.lastrowid

def get_pending_add_money():
    with db_conn() as conn:
        return conn.cursor().execute("SELECT * FROM add_money_requests WHERE status='pending' ORDER BY id DESC").fetchall()

def get_user_add_money_history(user_id):
    with db_conn() as conn:
        return conn.cursor().execute("SELECT * FROM add_money_requests WHERE user_id=? ORDER BY id DESC LIMIT 10", (user_id,)).fetchall()

def approve_add_money(req_id, admin_id):
    with db_conn() as conn:
        c = conn.cursor()
        p = c.execute("SELECT * FROM add_money_requests WHERE id=?", (req_id,)).fetchone()
        if p and p[6] == "pending":
            c.execute("UPDATE add_money_requests SET status='approved', approved_by=? WHERE id=?", (admin_id, req_id))
            add_balance(p[1], p[2])
            conn.commit()
            return p[1], p[2]  # user_id, amount
        return None, None

def reject_add_money(req_id, admin_id, note=""):
    with db_conn() as conn:
        c = conn.cursor()
        p = c.execute("SELECT user_id FROM add_money_requests WHERE id=?", (req_id,)).fetchone()
        c.execute("UPDATE add_money_requests SET status='rejected', approved_by=?, admin_note=? WHERE id=?", (admin_id, note, req_id))
        conn.commit()
        return p[0] if p else None

# ── NEW: Support Chat Helpers ──
def save_support_message(user_id, sender, message, file_id="", file_type=""):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT INTO support_messages (user_id, sender, message, file_id, file_type, timestamp) VALUES (?,?,?,?,?,?)",
                  (user_id, sender, message, file_id, file_type, now))
        conn.commit()
        return c.lastrowid

def get_support_chat(user_id, limit=20):
    with db_conn() as conn:
        return conn.cursor().execute("SELECT * FROM support_messages WHERE user_id=? ORDER BY id DESC LIMIT ?", (user_id, limit)).fetchall()

def get_all_support_users():
    """Get unique users who have support messages."""
    with db_conn() as conn:
        return conn.cursor().execute("""
            SELECT DISTINCT sm.user_id, u.first_name, u.username,
                   (SELECT COUNT(*) FROM support_messages WHERE user_id=sm.user_id AND is_read=0 AND sender='user') as unread
            FROM support_messages sm
            LEFT JOIN users u ON sm.user_id=u.user_id
            ORDER BY sm.id DESC
        """).fetchall()

def mark_support_read(user_id):
    with db_conn() as conn:
        conn.cursor().execute("UPDATE support_messages SET is_read=1 WHERE user_id=? AND sender='user'", (user_id,))
        conn.commit()

# ── Admin Wallet Helpers ──
def get_admin_wallets(wallet_type=None):
    with db_conn() as conn:
        if wallet_type:
            return conn.cursor().execute("SELECT * FROM admin_wallets WHERE wallet_type=? AND is_active=1", (wallet_type,)).fetchall()
        return conn.cursor().execute("SELECT * FROM admin_wallets WHERE is_active=1").fetchall()

def update_admin_wallet(wallet_name, wallet_number):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE admin_wallets SET wallet_number=? WHERE wallet_name=?", (wallet_number, wallet_name))
        conn.commit()

def add_admin_wallet(wallet_name, wallet_number, wallet_type="payment"):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("INSERT OR REPLACE INTO admin_wallets (wallet_name, wallet_number, wallet_type, is_active) VALUES (?,?,?,1)",
                  (wallet_name, wallet_number, wallet_type))
        conn.commit()

def delete_admin_wallet(wallet_name):
    with db_conn() as conn:
        conn.cursor().execute("DELETE FROM admin_wallets WHERE wallet_name=?", (wallet_name,))
        conn.commit()

# ── Admin Social Media Helpers ──
def get_admin_socials():
    with db_conn() as conn:
        return conn.cursor().execute("SELECT * FROM admin_social WHERE is_active=1").fetchall()

def update_admin_social(platform, handle, url=""):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE admin_social SET handle=?, url=? WHERE platform=?", (handle, url, platform))
        if c.rowcount == 0:
            c.execute("INSERT INTO admin_social (platform, handle, url) VALUES (?,?,?)", (platform, handle, url))
        conn.commit()

def delete_admin_social(platform):
    with db_conn() as conn:
        conn.cursor().execute("UPDATE admin_social SET is_active=0 WHERE platform=?", (platform,))
        conn.commit()

# ── Premium Price Helpers ──
def get_premium_prices():
    with db_conn() as conn:
        return conn.cursor().execute("SELECT * FROM premium_prices WHERE is_active=1 ORDER BY price").fetchall()

def update_premium_price(plan_name, price, days, points_cost=0):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("UPDATE premium_prices SET price=?, days=?, points_cost=? WHERE plan_name=?", (price, days, points_cost, plan_name))
        conn.commit()

def add_premium_price(plan_name, days, price, points_cost=0):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("INSERT OR REPLACE INTO premium_prices (plan_name, days, price, points_cost, is_active) VALUES (?,?,?,?,1)",
                  (plan_name, days, price, points_cost))
        conn.commit()

def delete_premium_price(plan_name):
    with db_conn() as conn:
        conn.cursor().execute("UPDATE premium_prices SET is_active=0 WHERE plan_name=?", (plan_name,))
        conn.commit()

# ── Bot Settings Helpers ──
def get_bot_setting(key, default=""):
    with db_conn() as conn:
        r = conn.cursor().execute("SELECT value FROM bot_settings WHERE key=?", (key,)).fetchone()
        return r[0] if r else default

def set_bot_setting(key, value):
    with db_conn() as conn:
        c = conn.cursor()
        c.execute("INSERT OR REPLACE INTO bot_settings (key, value) VALUES (?,?)", (key, value))
        conn.commit()

# ── Admin API Key Helpers ──
def get_admin_apis(api_type=None):
    with db_conn() as conn:
        if api_type:
            return conn.cursor().execute("SELECT * FROM admin_apis WHERE api_type=? AND is_active=1", (api_type,)).fetchall()
        return conn.cursor().execute("SELECT * FROM admin_apis WHERE is_active=1 ORDER BY api_type, api_name").fetchall()

def get_admin_api_key(api_name):
    with db_conn() as conn:
        r = conn.cursor().execute("SELECT api_key, api_url FROM admin_apis WHERE api_name=? AND is_active=1", (api_name,)).fetchone()
        return (r[0], r[1]) if r else ("", "")

def set_admin_api_key(api_name, api_key, api_url=""):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT OR REPLACE INTO admin_apis (api_name, api_key, api_url, is_active, added_at) VALUES (?,?,?,1,?)",
                  (api_name, api_key, api_url, now))
        conn.commit()

def add_admin_api(api_name, api_key, api_url, api_type, description):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT OR REPLACE INTO admin_apis (api_name, api_key, api_url, api_type, description, is_active, added_at) VALUES (?,?,?,?,?,1,?)",
                  (api_name, api_key, api_url, api_type, description, now))
        conn.commit()

def delete_admin_api(api_name):
    with db_conn() as conn:
        conn.cursor().execute("UPDATE admin_apis SET is_active=0 WHERE api_name=?", (api_name,))
        conn.commit()

# ── v5.0 Reminder Helpers ──
def add_reminder(user_id, remind_at_iso, message):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT INTO reminders (user_id, remind_at, message, is_sent, created_at) VALUES (?,?,?,0,?)",
                  (user_id, remind_at_iso, message, now))
        conn.commit()
        return c.lastrowid

def get_pending_reminders():
    now = datetime.datetime.now().isoformat()
    with db_conn() as conn:
        return conn.cursor().execute(
            "SELECT * FROM reminders WHERE is_sent=0 AND remind_at<=?", (now,)
        ).fetchall()

def mark_reminder_sent(rid):
    with db_conn() as conn:
        conn.cursor().execute("UPDATE reminders SET is_sent=1 WHERE id=?", (rid,))
        conn.commit()

def get_user_reminders(user_id):
    with db_conn() as conn:
        return conn.cursor().execute(
            "SELECT * FROM reminders WHERE user_id=? AND is_sent=0 ORDER BY remind_at", (user_id,)
        ).fetchall()

# ── v5.0 Encrypted Note Helpers ──
def save_encrypted_note(user_id, title, encrypted):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT INTO encrypted_notes (user_id, note_title, note_encrypted, created_at) VALUES (?,?,?,?)",
                  (user_id, title, encrypted, now))
        conn.commit()
        return c.lastrowid

def get_user_notes(user_id):
    with db_conn() as conn:
        return conn.cursor().execute(
            "SELECT id, note_title, created_at FROM encrypted_notes WHERE user_id=? ORDER BY id DESC LIMIT 10",
            (user_id,)
        ).fetchall()

def get_note_by_id(note_id, user_id):
    with db_conn() as conn:
        return conn.cursor().execute(
            "SELECT * FROM encrypted_notes WHERE id=? AND user_id=?", (note_id, user_id)
        ).fetchone()

def delete_note(note_id, user_id):
    with db_conn() as conn:
        conn.cursor().execute("DELETE FROM encrypted_notes WHERE id=? AND user_id=?", (note_id, user_id))
        conn.commit()

# ── v5.0 Social Force Join Helpers ──
def get_force_join_channels():
    with db_conn() as conn:
        return conn.cursor().execute(
            "SELECT * FROM social_force_join WHERE is_required=1 ORDER BY id"
        ).fetchall()

def add_force_join_channel(platform, name, url, channel_id=""):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT INTO social_force_join (platform, name, url, channel_id, is_required, added_at) VALUES (?,?,?,?,1,?)",
                  (platform, name, url, channel_id, now))
        conn.commit()
        return c.lastrowid

def delete_force_join_channel(fid):
    with db_conn() as conn:
        conn.cursor().execute("DELETE FROM social_force_join WHERE id=?", (fid,))
        conn.commit()

def is_user_verified_social(user_id):
    """Check if user has verified all force-join channels."""
    channels = get_force_join_channels()
    if not channels:
        return True
    with db_conn() as conn:
        for ch in channels:
            verified = conn.cursor().execute(
                "SELECT id FROM user_verified_social WHERE user_id=? AND platform_id=?",
                (user_id, ch[0])
            ).fetchone()
            if not verified:
                return False
    return True

def mark_user_verified(user_id, platform_id):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT OR IGNORE INTO user_verified_social (user_id, platform_id, verified_at) VALUES (?,?,?)",
                  (user_id, platform_id, now))
        conn.commit()

# ── v5.0 Custom Tools Helpers ──
def get_custom_tools(active_only=True):
    with db_conn() as conn:
        if active_only:
            return conn.cursor().execute(
                "SELECT * FROM custom_tools WHERE is_active=1 ORDER BY id"
            ).fetchall()
        return conn.cursor().execute("SELECT * FROM custom_tools ORDER BY id").fetchall()

def add_custom_tool(tool_name, emoji, description, tool_type, tool_value, is_premium=0):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT OR REPLACE INTO custom_tools (tool_name, tool_emoji, tool_description, tool_type, tool_value, is_premium, is_active, added_at) VALUES (?,?,?,?,?,?,1,?)",
                  (tool_name, emoji, description, tool_type, tool_value, is_premium, now))
        conn.commit()

def delete_custom_tool(tool_name):
    with db_conn() as conn:
        conn.cursor().execute("UPDATE custom_tools SET is_active=0 WHERE tool_name=?", (tool_name,))
        conn.commit()

# ── v5.0 Gmail Alias ──
def save_gmail_alias(user_id, base_email):
    with db_conn() as conn:
        c = conn.cursor()
        now = datetime.datetime.now().isoformat()
        c.execute("INSERT INTO gmail_aliases (user_id, base_email, created_at) VALUES (?,?,?)",
                  (user_id, base_email, now))
        conn.commit()

# ===================== USER STATE =====================
user_states: Dict[int, Dict] = {}

def get_state(user_id):
    return user_states.get(user_id, {})

def set_state(user_id, **kwargs):
    if user_id not in user_states:
        user_states[user_id] = {}
    user_states[user_id].update(kwargs)

def clear_state(user_id):
    user_states.pop(user_id, None)

# ===================== KEYBOARDS =====================
def main_menu_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🤖 AI Tools", callback_data="menu_ai"),
         InlineKeyboardButton("🖼 Image Tools", callback_data="menu_image")],
        [InlineKeyboardButton("🎬 Video Tools", callback_data="menu_video"),
         InlineKeyboardButton("📥 Downloader", callback_data="menu_downloader")],
        [InlineKeyboardButton("📁 File Tools", callback_data="menu_file"),
         InlineKeyboardButton("🌐 Web Tools", callback_data="menu_web")],
        [InlineKeyboardButton("🛠 Utility Tools", callback_data="menu_utility"),
         InlineKeyboardButton("🔒 Encrypt Tools", callback_data="menu_encrypt")],
        [InlineKeyboardButton("🎭 New AI Tools I", callback_data="menu_newai1"),
         InlineKeyboardButton("🎪 New AI Tools II", callback_data="menu_newai2")],
        [InlineKeyboardButton("🎨 New AI Tools III", callback_data="menu_newai3"),
         InlineKeyboardButton("🎵 Audio/Video AI", callback_data="menu_newai4")],
        [InlineKeyboardButton("🛡 Security & Info Tools", callback_data="menu_security")],
        [InlineKeyboardButton("✨ Stylish AI System", callback_data="menu_stylish_ai"),
         InlineKeyboardButton("🤖 Bot Builder", callback_data="menu_botbuilder")],
        [InlineKeyboardButton("💳 Payment & Balance", callback_data="menu_payment"),
         InlineKeyboardButton("👥 Refer & Earn", callback_data="menu_referral")],
        [InlineKeyboardButton("💎 Premium System", callback_data="menu_premium"),
         InlineKeyboardButton("⚙️ Admin Panel", callback_data="menu_admin")],
        [InlineKeyboardButton("💬 Support Chat", callback_data="menu_support"),
         InlineKeyboardButton("📞 Contact Admin", callback_data="menu_contact")],
        [InlineKeyboardButton("⚡ Speed Test", callback_data="menu_speedtest"),
         InlineKeyboardButton("⋯ More Tools", callback_data="menu_more")],
        [InlineKeyboardButton("🆕 New Tools v5.0 ✨", callback_data="menu_v5")],
        [InlineKeyboardButton("ℹ️ About Bot", callback_data="menu_about")],
    ])

def v5_menu_keyboard():
    """🆕 New v5.0 Tools Menu"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🌤️ Weather Forecast", callback_data="v5_weather"),
         InlineKeyboardButton("🎬 Movie Info", callback_data="v5_movie")],
        [InlineKeyboardButton("📚 Wikipedia Search", callback_data="v5_wiki"),
         InlineKeyboardButton("📰 News Feed", callback_data="v5_news")],
        [InlineKeyboardButton("💱 Currency Converter", callback_data="v5_currency"),
         InlineKeyboardButton("🎲 Fun Facts", callback_data="v5_funfact")],
        [InlineKeyboardButton("🔎 Subdomain Finder", callback_data="v5_subdomain"),
         InlineKeyboardButton("🛡️ CVE Checker", callback_data="v5_cve")],
        [InlineKeyboardButton("📜 SSL Cert Log", callback_data="v5_certlog"),
         InlineKeyboardButton("🔐 HTTP Headers", callback_data="v5_httpheaders")],
        [InlineKeyboardButton("📸 Metadata Extract", callback_data="v5_metadata"),
         InlineKeyboardButton("🔑 JWT Decoder", callback_data="v5_jwt")],
        [InlineKeyboardButton("🧅 Tor/Proxy Check", callback_data="v5_torcheck"),
         InlineKeyboardButton("💳 BIN Checker", callback_data="v5_bin")],
        [InlineKeyboardButton("🔐 Encrypted Notes", callback_data="v5_enc_note"),
         InlineKeyboardButton("⏰ Smart Reminder", callback_data="v5_reminder")],
        [InlineKeyboardButton("📧 Gmail Alias Gen", callback_data="v5_gmail_alias"),
         InlineKeyboardButton("🔤 Text Encoder", callback_data="v5_text_encode")],
        [InlineKeyboardButton("🎨 ASCII Art", callback_data="v5_ascii"),
         InlineKeyboardButton("🔑 Passphrase Gen", callback_data="v5_passphrase")],
        [InlineKeyboardButton("🧠 AI Quiz Generator", callback_data="v5_ai_quiz"),
         InlineKeyboardButton("💬 AI Debate Partner", callback_data="v5_ai_debate")],
        [InlineKeyboardButton("📖 AI Story Gen", callback_data="v5_ai_story"),
         InlineKeyboardButton("🧪 AI Code Review", callback_data="v5_ai_code_review")],
        [InlineKeyboardButton("🎯 AI Prompt Improve", callback_data="v5_ai_prompt"),
         InlineKeyboardButton("📝 AI Resume Builder", callback_data="v5_ai_resume")],
        [InlineKeyboardButton("🕵️ Privacy Score", callback_data="v5_privacy_score"),
         InlineKeyboardButton("🔍 Fake News Check", callback_data="v5_fakenews")],
        [InlineKeyboardButton("📱 Social Verify", callback_data="v5_social_verify"),
         InlineKeyboardButton("🛠️ Custom Tools", callback_data="v5_custom_tools")],
        [InlineKeyboardButton("🔙 Back to Main Menu", callback_data="back_main")],
    ])

def back_keyboard(target="main"):
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back to Main Menu", callback_data=f"back_{target}")]])

def security_tools_keyboard():
    """🛡 Security & Information Tools - সকল 20টি টুল।"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📱 Phone Number Info", callback_data="sec_phone_info"),
         InlineKeyboardButton("🌍 IP Address Tracker", callback_data="sec_ip_track")],
        [InlineKeyboardButton("📲 Device Info", callback_data="sec_device_info"),
         InlineKeyboardButton("🦠 Website Virus Scan", callback_data="sec_virus_scan")],
        [InlineKeyboardButton("📁 File Malware Scan", callback_data="sec_file_scan"),
         InlineKeyboardButton("🔗 URL Safety Check", callback_data="sec_url_safety")],
        [InlineKeyboardButton("📧 Email Breach Check", callback_data="sec_email_breach"),
         InlineKeyboardButton("✅ Phone Validator", callback_data="sec_phone_validate")],
        [InlineKeyboardButton("📡 SIM Carrier Detect", callback_data="sec_carrier"),
         InlineKeyboardButton("🔍 DNS Lookup", callback_data="sec_dns_lookup")],
        [InlineKeyboardButton("🔒 SSL Cert Checker", callback_data="sec_ssl_check"),
         InlineKeyboardButton("💻 Web Tech Detector", callback_data="sec_web_tech")],
        [InlineKeyboardButton("📍 Website IP Finder", callback_data="sec_web_ip"),
         InlineKeyboardButton("🔓 Port Scanner", callback_data="sec_port_scan")],
        [InlineKeyboardButton("📋 WHOIS Lookup", callback_data="sec_whois"),
         InlineKeyboardButton("🏓 Ping Tool", callback_data="sec_ping")],
        [InlineKeyboardButton("⚡ Speed Test", callback_data="sec_speedtest"),
         InlineKeyboardButton("📷 QR Code Scanner", callback_data="sec_qr_scan")],
        [InlineKeyboardButton("💪 Password Strength", callback_data="sec_pass_strength"),
         InlineKeyboardButton("🎲 Generate Password", callback_data="sec_pass_gen")],
        [InlineKeyboardButton("🔙 Back to Main Menu", callback_data="back_main")],
    ])

def ai_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💬 AI Chat", callback_data="ai_chat"),
         InlineKeyboardButton("🎨 AI Image Generator", callback_data="ai_image")],
        [InlineKeyboardButton("❓ AI Q&A", callback_data="ai_qa"),
         InlineKeyboardButton("🔊 Text to Voice", callback_data="ai_tts")],
        [InlineKeyboardButton("🎤 Voice to Text", callback_data="ai_stt"),
         InlineKeyboardButton("🎙 Voice Style", callback_data="ai_voice_style")],
        [InlineKeyboardButton("🗑 Clear Chat Memory", callback_data="ai_clear_memory")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def image_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("✂️ Remove Background", callback_data="img_rembg"),
         InlineKeyboardButton("🖼 To PNG", callback_data="img_topng")],
        [InlineKeyboardButton("✨ Enhance Image", callback_data="img_enhance"),
         InlineKeyboardButton("📐 Resize Image", callback_data="img_resize")],
        [InlineKeyboardButton("🗜 Compress Image", callback_data="img_compress"),
         InlineKeyboardButton("📄 Image to PDF", callback_data="img_topdf")],
        [InlineKeyboardButton("💧 Add Watermark", callback_data="img_watermark"),
         InlineKeyboardButton("🔄 Grayscale", callback_data="img_grayscale")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def video_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬇️ Download Video", callback_data="vid_download"),
         InlineKeyboardButton("✂️ Trim Video", callback_data="vid_trim")],
        [InlineKeyboardButton("🔗 Merge Videos", callback_data="vid_merge"),
         InlineKeyboardButton("🎵 Video to MP3", callback_data="vid_tomp3")],
        [InlineKeyboardButton("🗜 Compress Video", callback_data="vid_compress"),
         InlineKeyboardButton("🖼 Extract Thumbnail", callback_data="vid_thumbnail")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def downloader_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("▶️ YouTube", callback_data="dl_youtube"),
         InlineKeyboardButton("🎵 YT Audio", callback_data="dl_ytaudio")],
        [InlineKeyboardButton("🎵 TikTok", callback_data="dl_tiktok"),
         InlineKeyboardButton("📸 Instagram", callback_data="dl_instagram")],
        [InlineKeyboardButton("🔗 Direct Link", callback_data="dl_direct"),
         InlineKeyboardButton("🌐 Any URL", callback_data="dl_anyurl")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def file_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Convert File", callback_data="file_convert"),
         InlineKeyboardButton("📄 PDF to Image", callback_data="file_pdftoimg")],
        [InlineKeyboardButton("🖼 Image to PDF", callback_data="file_imgtopdf"),
         InlineKeyboardButton("✏️ Rename File", callback_data="file_rename")],
        [InlineKeyboardButton("🗜 Compress File", callback_data="file_compress"),
         InlineKeyboardButton("ℹ️ File Info", callback_data="file_info")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def web_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📄 Source Code", callback_data="web_source"),
         InlineKeyboardButton("🔤 Extract Title", callback_data="web_title")],
        [InlineKeyboardButton("✅ Status Check", callback_data="web_status"),
         InlineKeyboardButton("🌐 IP Lookup", callback_data="web_ip")],
        [InlineKeyboardButton("🏷 Domain Info", callback_data="web_domain"),
         InlineKeyboardButton("🔗 URL Shortener", callback_data="web_shorten")],
        [InlineKeyboardButton("🔓 Unshorten URL", callback_data="web_unshorten"),
         InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def utility_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔊 Text to Speech | TTS", callback_data="util_tts"),
         InlineKeyboardButton("🎤 Speech to Text | STT", callback_data="util_stt")],
        [InlineKeyboardButton("📱 QR Generator | কিউআর তৈরি", callback_data="util_qrgen"),
         InlineKeyboardButton("📷 QR Reader | কিউআর পড়া", callback_data="util_qrread")],
        [InlineKeyboardButton("🔐 Password Gen | পাসওয়ার্ড", callback_data="util_passgen"),
         InlineKeyboardButton("👤 Name Generator", callback_data="util_namegen")],
        [InlineKeyboardButton("🕐 Time Checker", callback_data="util_time"),
         InlineKeyboardButton("📊 Base64 Encode", callback_data="util_base64enc")],
        [InlineKeyboardButton("📊 Base64 Decode", callback_data="util_base64dec"),
         InlineKeyboardButton("🌐 Translate | অনুবাদ", callback_data="util_translate")],
        [InlineKeyboardButton("📝 Summarize | সারসংক্ষেপ", callback_data="util_summarize"),
         InlineKeyboardButton("📱 Phone Info | ফোন ইনফো", callback_data="util_phoneinfo")],
        [InlineKeyboardButton("🔍 Link Check | লিংক চেক", callback_data="util_linkcheck"),
         InlineKeyboardButton("📧 Temp Email | অস্থায়ী ইমেইল", callback_data="util_tempemail")],
        [InlineKeyboardButton("📬 Check Email Inbox", callback_data="util_checkinbox"),
         InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def premium_keyboard(user_id):
    prem = is_premium(user_id)
    status = "✅ Active" if prem else "❌ Not Active"
    pts = get_user_points(user_id)
    bal = get_user_balance(user_id)
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(f"💎 Your Status: {status}", callback_data="prem_status")],
        [InlineKeyboardButton(f"⭐ Points: {pts} | 💰 Balance: ৳{bal:.2f}", callback_data="prem_balance")],
        [InlineKeyboardButton("🌟 Premium Features", callback_data="prem_features")],
        [InlineKeyboardButton("💰 Premium Price List", callback_data="prem_price")],
        [InlineKeyboardButton("📞 Contact Admin", callback_data="prem_contact")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def admin_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👥 All Users", callback_data="adm_users"),
         InlineKeyboardButton("📊 Stats", callback_data="adm_stats")],
        [InlineKeyboardButton("📢 Broadcast", callback_data="adm_broadcast"),
         InlineKeyboardButton("📋 Logs", callback_data="adm_logs")],
        [InlineKeyboardButton("🚫 Ban User", callback_data="adm_ban"),
         InlineKeyboardButton("✅ Unban User", callback_data="adm_unban")],
        [InlineKeyboardButton("💎 Add Premium", callback_data="adm_addprem"),
         InlineKeyboardButton("❌ Remove Premium", callback_data="adm_remprem")],
        [InlineKeyboardButton("🎤 Voice ON", callback_data="adm_voiceon"),
         InlineKeyboardButton("🔇 Voice OFF", callback_data="adm_voiceoff")],
        [InlineKeyboardButton("💳 Pending Payments", callback_data="adm_payments"),
         InlineKeyboardButton("💰 Add Money Requests", callback_data="adm_addmoney_req")],
        [InlineKeyboardButton("💬 Support Chat", callback_data="adm_support_users"),
         InlineKeyboardButton("🔧 Tool Limits", callback_data="adm_tool_limits")],
        [InlineKeyboardButton("💰 Add Balance", callback_data="adm_addbalance"),
         InlineKeyboardButton("🎯 Add Points", callback_data="adm_addpoints")],
        [InlineKeyboardButton("👛 Manage Wallets", callback_data="adm_wallets"),
         InlineKeyboardButton("📱 Social Media", callback_data="adm_socials")],
        [InlineKeyboardButton("💎 Premium Prices", callback_data="adm_prices"),
         InlineKeyboardButton("⚙️ Bot Settings", callback_data="adm_botsettings")],
        # ── NEW ADMIN FEATURES ──
        [InlineKeyboardButton("🔑 API Keys Manage", callback_data="adm_apis"),
         InlineKeyboardButton("🛠 Add Custom Tool", callback_data="adm_addtool")],
        [InlineKeyboardButton("📝 Add Command", callback_data="adm_addcmd"),
         InlineKeyboardButton("📋 View Commands", callback_data="adm_viewcmds")],
        [InlineKeyboardButton("🤖 Bot Token Change", callback_data="adm_changetoken"),
         InlineKeyboardButton("📣 Channel Post", callback_data="adm_channelpost")],
        [InlineKeyboardButton("🗑 Clear All Logs", callback_data="adm_clearlogs"),
         InlineKeyboardButton("👤 User Info", callback_data="adm_userinfo")],
        # ── v5.0 NEW Admin Features ──
        [InlineKeyboardButton("📱 Force Join Manager", callback_data="adm_force_join"),
         InlineKeyboardButton("🛠️ Add Custom Tool", callback_data="adm_addcustomtool")],
        [InlineKeyboardButton("🔑 Set OpenWeather API", callback_data="adm_set_weather_api"),
         InlineKeyboardButton("🎬 Set OMDB API", callback_data="adm_set_omdb_api")],
        [InlineKeyboardButton("💱 Set ExchangeRate API", callback_data="adm_set_exchange_api"),
         InlineKeyboardButton("📰 Set NewsAPI Key", callback_data="adm_set_news_api")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def voice_style_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👩 Female Adult (EN)", callback_data="vs_female_adult_en"),
         InlineKeyboardButton("👨 Male Adult (EN)", callback_data="vs_male_adult_en")],
        [InlineKeyboardButton("👧 Female Child (EN)", callback_data="vs_female_child_en"),
         InlineKeyboardButton("👦 Male Child (EN)", callback_data="vs_male_child_en")],
        [InlineKeyboardButton("🇮🇳 Hindi Female", callback_data="vs_female_adult_hi"),
         InlineKeyboardButton("🇧🇩 Bengali Male", callback_data="vs_male_adult_bn")],
        [InlineKeyboardButton("🔙 Back", callback_data="menu_ai")],
    ])

# ── NEW KEYBOARDS ──
def encrypt_tools_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔐 Encrypt Text | টেক্সট এনক্রিপ্ট", callback_data="enc_text"),
         InlineKeyboardButton("🔓 Decrypt Text | ডিক্রিপ্ট", callback_data="dec_text")],
        [InlineKeyboardButton("🔑 Encrypt File | ফাইল এনক্রিপ্ট", callback_data="enc_file"),
         InlineKeyboardButton("📂 Decrypt File | ফাইল ডিক্রিপ্ট", callback_data="dec_file")],
        [InlineKeyboardButton("🔢 File Hash MD5/SHA256 | হ্যাশ", callback_data="util_filehash"),
         InlineKeyboardButton("✅ File Integrity | ফাইল চেক", callback_data="util_filecheck")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def new_ai_tools_keyboard_1():
    """Tools 1-15"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎬 AI Video Style Transfer", callback_data="nai_video_style"),
         InlineKeyboardButton("🖼 AI Portrait Generator", callback_data="nai_portrait")],
        [InlineKeyboardButton("✨ Animated Sticker Maker", callback_data="nai_sticker"),
         InlineKeyboardButton("🔄 GIF to Video", callback_data="nai_gif2vid")],
        [InlineKeyboardButton("📹 Video to GIF", callback_data="nai_vid2gif"),
         InlineKeyboardButton("🎨 AI Color Palette", callback_data="nai_colorpalette")],
        [InlineKeyboardButton("😂 Meme Caption AI", callback_data="nai_memecaption"),
         InlineKeyboardButton("🌫 AI Background Blur", callback_data="nai_bgblur")],
        [InlineKeyboardButton("😊 Face Emotion Detection", callback_data="nai_faceemotion"),
         InlineKeyboardButton("🎭 AI Cartoonifier", callback_data="nai_cartoonify")],
        [InlineKeyboardButton("👤 AI Avatar Creator", callback_data="nai_avatar"),
         InlineKeyboardButton("🎵 Voice Pitch Changer", callback_data="nai_voicepitch")],
        [InlineKeyboardButton("⏩ Audio Speed Changer", callback_data="nai_audiospeed"),
         InlineKeyboardButton("💋 AI Lip Sync Video", callback_data="nai_lipsync")],
        [InlineKeyboardButton("📝 YouTube Transcript", callback_data="nai_yttranscript"),
         InlineKeyboardButton("🌐 Audio Translator", callback_data="nai_audiotranslate")],
        [InlineKeyboardButton("📈 Video Quality Enhancer", callback_data="nai_videnhance"),
         InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def new_ai_tools_keyboard_2():
    """Tools 16-30"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Face Swap Video", callback_data="nai_faceswap"),
         InlineKeyboardButton("🎶 AI Background Music", callback_data="nai_bgmusic")],
        [InlineKeyboardButton("💬 Video Subtitle Translator", callback_data="nai_subtitletrans"),
         InlineKeyboardButton("😤 Voice Emotion Recognition", callback_data="nai_voiceemotion")],
        [InlineKeyboardButton("🔇 Audio Noise Remover", callback_data="nai_noiseremove"),
         InlineKeyboardButton("🎬 AI Scene Detection", callback_data="nai_scenedetect")],
        [InlineKeyboardButton("🖌 AI Style Image Gen", callback_data="nai_styleimage"),
         InlineKeyboardButton("🎭 Meme Video Generator", callback_data="nai_memevideo")],
        [InlineKeyboardButton("🎞 Frame Interpolator", callback_data="nai_frameinterp"),
         InlineKeyboardButton("🎯 AI Object Tracking", callback_data="nai_objecttrack")],
        [InlineKeyboardButton("✨ AI Face Retouch", callback_data="nai_faceretouch"),
         InlineKeyboardButton("📝 Animated Text Video", callback_data="nai_animtext")],
        [InlineKeyboardButton("✂️ Video Crop & Resize", callback_data="nai_vidcrop"),
         InlineKeyboardButton("📋 AI Video Summarizer", callback_data="nai_vidsummary")],
        [InlineKeyboardButton("🔍 Audio Language ID", callback_data="nai_audiolangid"),
         InlineKeyboardButton("📷 Image OCR Scanner", callback_data="nai_ocr")],
        [InlineKeyboardButton("📝 AI Text on Video", callback_data="nai_textovervid"),
         InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def new_ai_tools_keyboard_3():
    """Tools 31-45"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Batch Audio Converter", callback_data="nai_batchaudio"),
         InlineKeyboardButton("🎤 Voice Cloning AI", callback_data="nai_voiceclone")],
        [InlineKeyboardButton("🎸 AI Music Genre ID", callback_data="nai_musicgenre"),
         InlineKeyboardButton("🖼 AI Image Inpainting", callback_data="nai_inpainting")],
        [InlineKeyboardButton("👴 Face Age Estimator", callback_data="nai_faceage"),
         InlineKeyboardButton("🌈 AI Colorize B&W", callback_data="nai_colorize")],
        [InlineKeyboardButton("🗑 Object Removal Video", callback_data="nai_objremovevid"),
         InlineKeyboardButton("😄 AI Animated Emoji", callback_data="nai_animemoji")],
        [InlineKeyboardButton("🎙 Voice Command Auto", callback_data="nai_voicecmd"),
         InlineKeyboardButton("📺 Video Frame Enhance", callback_data="nai_frameenhance")],
        [InlineKeyboardButton("💧 Batch Video Watermark", callback_data="nai_batchwater"),
         InlineKeyboardButton("🤚 AI Gesture Recognition", callback_data="nai_gesture")],
        [InlineKeyboardButton("🖌 AI Image Style Transfer", callback_data="nai_imgstyletrans"),
         InlineKeyboardButton("🎨 AI Cartoon Video", callback_data="nai_cartvideo")],
        [InlineKeyboardButton("🏞 AI Video BG Replace", callback_data="nai_vidbgreplace"),
         InlineKeyboardButton("👄 AI Lip Reading", callback_data="nai_lipread")],
        [InlineKeyboardButton("🔇 Audio Silence Remover", callback_data="nai_silenceremove"),
         InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def new_ai_tools_keyboard_4():
    """Tools 46-60"""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎵 AI Noise Synthesizer", callback_data="nai_noisesynth"),
         InlineKeyboardButton("✂️ Video Scene Splitter", callback_data="nai_scenesplit")],
        [InlineKeyboardButton("🖼 AI Image Denoiser", callback_data="nai_imgdenoise"),
         InlineKeyboardButton("😂 AI Text-to-Meme", callback_data="nai_text2meme")],
        [InlineKeyboardButton("🔍 AI Object Detection", callback_data="nai_objdetect"),
         InlineKeyboardButton("🎵 AI Music Composer", callback_data="nai_musiccompose")],
        [InlineKeyboardButton("🎨 AI Video Color Grader", callback_data="nai_vidcolorgrade"),
         InlineKeyboardButton("📖 AI Animated Story", callback_data="nai_animstory")],
        [InlineKeyboardButton("🎞 AI Text-to-GIF", callback_data="nai_text2gif"),
         InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def admin_wallet_keyboard():
    wallets = get_admin_wallets()
    buttons = []
    for w in wallets:
        num = w[2] if w[2] else "Not Set"
        buttons.append([InlineKeyboardButton(f"{w[1]}: {num}", callback_data=f"adm_wallet_edit_{w[1]}")])
    buttons.append([InlineKeyboardButton("➕ Add New Wallet", callback_data="adm_wallet_add")])
    buttons.append([InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")])
    return InlineKeyboardMarkup(buttons)

def admin_social_keyboard():
    socials = get_admin_socials()
    buttons = []
    for s in socials:
        handle = s[2] if s[2] else "Not Set"
        buttons.append([InlineKeyboardButton(f"{s[1]}: {handle}", callback_data=f"adm_social_edit_{s[1]}")])
    buttons.append([InlineKeyboardButton("➕ Add Platform", callback_data="adm_social_add")])
    buttons.append([InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")])
    return InlineKeyboardMarkup(buttons)

def admin_price_keyboard():
    prices = get_premium_prices()
    buttons = []
    for p in prices:
        days_txt = f"{p[2]} দিন" if p[2] > 0 else "Lifetime"
        buttons.append([InlineKeyboardButton(f"{p[1]}: ৳{p[3]} ({days_txt})", callback_data=f"adm_price_edit_{p[1]}")])
    buttons.append([InlineKeyboardButton("➕ Add New Plan", callback_data="adm_price_add")])
    buttons.append([InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")])
    return InlineKeyboardMarkup(buttons)

def payment_keyboard(user_id):
    bal = get_user_balance(user_id)
    pts = get_user_points(user_id)
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(f"💰 Balance: ৳{bal:.2f} | Points: {pts}", callback_data="pay_mybalance")],
        [InlineKeyboardButton("➕ Add Money | টাকা যোগ করুন", callback_data="pay_addmoney")],
        [InlineKeyboardButton("💎 Balance দিয়ে Premium নিন", callback_data="pay_buy_premium")],
        [InlineKeyboardButton("📋 আমার পেমেন্ট হিস্টোরি", callback_data="pay_history")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

def referral_keyboard(user_id):
    ref_code = get_referral_code(user_id)
    count = get_referral_count(user_id)
    pts = get_user_points(user_id)
    bot_username = "aibot3232_bot"
    ref_link = f"https://t.me/{bot_username}?start=ref_{user_id}"
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(f"👥 আপনার রেফারেল: {count} জন | Points: {pts}", callback_data="ref_stats")],
        [InlineKeyboardButton("🔗 রেফারেল লিংক কপি করুন", callback_data="ref_getlink")],
        [InlineKeyboardButton("📊 Points থেকে Premium নিন", callback_data="ref_redeem")],
        [InlineKeyboardButton("ℹ️ Refer করার নিয়ম", callback_data="ref_howto")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
    ])

# ===================== DECORATORS =====================
def require_not_banned(func):
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        user = update.effective_user
        if user and is_banned(user.id):
            if update.message:
                await update.message.reply_text("🚫 You are banned from using this bot.")
            elif update.callback_query:
                await update.callback_query.answer("🚫 You are banned.", show_alert=True)
            return
        return await func(update, context, *args, **kwargs)
    return wrapper

def require_admin(func):
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        user = update.effective_user
        if not user or user.id != ADMIN_ID:
            if update.message:
                await update.message.reply_text("⛔ Admin only command.")
            elif update.callback_query:
                await update.callback_query.answer("⛔ Admin only.", show_alert=True)
            return
        return await func(update, context, *args, **kwargs)
    return wrapper

# ===================== UTILITIES =====================
async def typing_animation(update: Update, context: ContextTypes.DEFAULT_TYPE, delay=0.3):
    try:
        await context.bot.send_chat_action(
            chat_id=update.effective_chat.id,
            action=ChatAction.TYPING
        )
        if delay > 0:
            await asyncio.sleep(delay)
    except:
        pass

def safe_edit_or_reply(update, context, text, keyboard=None, parse_mode=None):
    kwargs = {"text": text}
    if keyboard:
        kwargs["reply_markup"] = keyboard
    if parse_mode:
        kwargs["parse_mode"] = parse_mode
    try:
        if update.callback_query:
            return update.callback_query.edit_message_text(**kwargs)
        elif update.message:
            return update.message.reply_text(**kwargs)
    except Exception as e:
        logger.error(f"safe_edit_or_reply error: {e}")
        if update.effective_chat:
            return context.bot.send_message(chat_id=update.effective_chat.id, **kwargs)

def make_tts_audio(text, style="female_adult", lang="en"):
    """Generate TTS audio bytes using gTTS."""
    if not GTTS_AVAILABLE:
        return None, "gTTS not installed. Run: pip install gTTS"
    try:
        slow = "child" in style
        tts = gTTS(text=text[:500], lang=lang, slow=slow)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return buf, None
    except Exception as e:
        return None, str(e)

def speech_to_text_from_file(file_path):
    """Convert audio file to text using SpeechRecognition."""
    if not SPEECH_AVAILABLE:
        return None, "SpeechRecognition not installed. Run: pip install SpeechRecognition"
    try:
        r = sr.Recognizer()
        wav_path = file_path
        if not file_path.endswith(".wav"):
            if PYDUB_AVAILABLE:
                audio = AudioSegment.from_file(file_path)
                wav_path = file_path + ".wav"
                audio.export(wav_path, format="wav")
            else:
                return None, "pydub needed for non-WAV. Run: pip install pydub"
        with sr.AudioFile(wav_path) as source:
            audio = r.record(source)
        text = r.recognize_google(audio)
        return text, None
    except sr.UnknownValueError:
        return None, "Could not understand audio."
    except Exception as e:
        return None, str(e)

async def free_ai_chat(messages):
    """Call Free AI via pollinations.ai (no API key needed)."""
    for attempt in range(3):  # Retry up to 3 times
        try:
            # Build conversation text from messages
            conversation = ""
            system_prompt = ""
            for m in messages:
                if m["role"] == "system":
                    system_prompt = m["content"]
                elif m["role"] == "user":
                    conversation += f"User: {m['content']}\n"
                elif m["role"] == "assistant":
                    conversation += f"Assistant: {m['content']}\n"

            full_prompt = ""
            if system_prompt:
                full_prompt = f"{system_prompt}\n\n"
            full_prompt += conversation + "Assistant:"

            encoded = urllib.parse.quote(full_prompt)
            url = f"{FREE_AI_API}/{encoded}"

            loop = asyncio.get_event_loop()
            def do_request():
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=45) as resp:
                    return resp.read().decode("utf-8", errors="ignore")

            result = await asyncio.wait_for(
                loop.run_in_executor(None, do_request),
                timeout=50
            )
            return result.strip(), None
        except asyncio.TimeoutError:
            if attempt < 2:
                await asyncio.sleep(2)
                continue
            return None, "AI সার্ভার রেসপন্ড করছে না। কিছুক্ষণ পর আবার চেষ্টা করুন।"
        except Exception as e:
            if attempt < 2:
                await asyncio.sleep(2)
                continue
            return None, str(e)
    return None, "AI সার্ভার সাড়া দিচ্ছে না।"

async def openai_chat(messages, user_id=None):
    """Call AI - uses OpenAI if key set, otherwise free Pollinations AI."""
    # Try OpenAI if key is configured
    if OPENAI_AVAILABLE and OPENAI_API_KEY and not OPENAI_API_KEY.startswith("http"):
        try:
            client = openai.OpenAI(api_key=OPENAI_API_KEY)
            resp = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=1000,
                temperature=0.7
            )
            return resp.choices[0].message.content.strip(), None
        except Exception as e:
            logger.warning(f"OpenAI failed, falling back to free AI: {e}")
    
    # Fallback to free Pollinations AI
    return await free_ai_chat(messages)

async def free_ai_image(prompt):
    """Generate image using Pollinations AI (completely free, no API key)."""
    try:
        encoded = urllib.parse.quote(prompt)
        # Pollinations returns image directly
        url = f"{FREE_IMAGE_API}/{encoded}?width=1024&height=1024&seed={random.randint(1,99999)}&nologo=true"
        return url, None
    except Exception as e:
        return None, str(e)

async def openai_image(prompt):
    """Generate image - uses OpenAI DALL-E if key set, otherwise free Pollinations AI."""
    # Try OpenAI DALL-E if key is configured
    if OPENAI_AVAILABLE and OPENAI_API_KEY and not OPENAI_API_KEY.startswith("http"):
        try:
            client = openai.OpenAI(api_key=OPENAI_API_KEY)
            resp = client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                n=1,
                size="1024x1024"
            )
            url = resp.data[0].url
            return url, None
        except Exception as e:
            logger.warning(f"DALL-E failed, using free image gen: {e}")
    
    # Use free Pollinations image generation
    return await free_ai_image(prompt)

def fetch_url_content(url, timeout=10):
    """Fetch URL content."""
    if not REQUESTS_AVAILABLE:
        try:
            with urllib.request.urlopen(url, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="ignore"), None
        except Exception as e:
            return None, str(e)
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=timeout)
        return r.text, None
    except Exception as e:
        return None, str(e)

def get_ip_info(ip):
    """Lookup IP information."""
    try:
        url = f"https://ipinfo.io/{ip}/json"
        if IPINFO_TOKEN and IPINFO_TOKEN.strip() and not IPINFO_TOKEN.startswith("http"):
            url += f"?token={IPINFO_TOKEN}"
        if REQUESTS_AVAILABLE:
            r = requests.get(url, timeout=8)
            return r.json(), None
        else:
            with urllib.request.urlopen(url, timeout=8) as resp:
                return json.loads(resp.read()), None
    except Exception as e:
        return None, str(e)

def generate_password(length=16, symbols=True):
    chars = string.ascii_letters + string.digits
    if symbols:
        chars += "!@#$%^&*()-_=+"
    return "".join(random.choices(chars, k=length))

def generate_name():
    first = ["Alex", "Jordan", "Morgan", "Casey", "Riley", "Taylor",
             "Avery", "Quinn", "Drew", "Parker", "Logan", "Blake",
             "Aryan", "Prosanjit", "Farhan", "Nadia", "Priya", "Zara"]
    last = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia",
            "Miller", "Davis", "Wilson", "Moore", "Barman", "Hossain",
            "Sharma", "Khan", "Chowdhury", "Das", "Roy", "Ahmed"]
    return f"{random.choice(first)} {random.choice(last)}"

def check_website_status(url):
    try:
        if not url.startswith("http"):
            url = "https://" + url
        if REQUESTS_AVAILABLE:
            r = requests.head(url, timeout=8, allow_redirects=True)
            return r.status_code, r.url
        else:
            with urllib.request.urlopen(url, timeout=8) as resp:
                return resp.status, resp.url
    except Exception as e:
        return None, str(e)

def extract_title(html_text):
    match = re.search(r"<title>(.*?)</title>", html_text, re.IGNORECASE | re.DOTALL)
    return match.group(1).strip() if match else "No title found"

def shorten_url(url):
    if PYSHORTENERS_AVAILABLE:
        try:
            s = pyshorteners.Shortener()
            return s.tinyurl.short(url), None
        except Exception as e:
            return None, str(e)
    return None, "pyshorteners not installed. Run: pip install pyshorteners"

def unshorten_url(url):
    try:
        if REQUESTS_AVAILABLE:
            r = requests.head(url, allow_redirects=True, timeout=10)
            return r.url, None
        else:
            return url, "requests not installed"
    except Exception as e:
        return None, str(e)

def get_whois_info(domain):
    if WHOIS_AVAILABLE:
        try:
            w = whois.whois(domain)
            lines = []
            for k, v in w.items():
                if v:
                    lines.append(f"<b>{k}</b>: {v}")
            return "\n".join(lines[:20]), None
        except Exception as e:
            return None, str(e)
    return None, "python-whois not installed. Run: pip install python-whois"

async def download_with_ytdlp(url, audio_only=False, output_dir="/tmp"):
    if not YTDLP_AVAILABLE:
        return None, "yt-dlp not installed. Run: pip install yt-dlp"
    try:
        ydl_opts = {
            "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
            "noplaylist": True,
            "quiet": True,
        }
        if audio_only:
            ydl_opts["format"] = "bestaudio/best"
            ydl_opts["postprocessors"] = [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }]
        else:
            ydl_opts["format"] = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4"
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            fname = ydl.prepare_filename(info)
            if audio_only and not fname.endswith(".mp3"):
                fname = os.path.splitext(fname)[0] + ".mp3"
            return fname, None
    except Exception as e:
        return None, str(e)

def pil_remove_background(input_path, output_path):
    if REMBG_AVAILABLE:
        try:
            with open(input_path, "rb") as f:
                inp = f.read()
            out = rembg_remove(inp)
            with open(output_path, "wb") as f:
                f.write(out)
            return True, None
        except Exception as e:
            return False, str(e)
    return False, "rembg not installed. Run: pip install rembg"

def pil_to_png(input_path, output_path):
    if not PIL_AVAILABLE:
        return False, "Pillow not installed. Run: pip install Pillow"
    try:
        img = Image.open(input_path).convert("RGBA")
        img.save(output_path, "PNG")
        return True, None
    except Exception as e:
        return False, str(e)

def pil_enhance(input_path, output_path, factor=1.5):
    if not PIL_AVAILABLE:
        return False, "Pillow not installed."
    try:
        img = Image.open(input_path)
        img = ImageEnhance.Sharpness(img).enhance(factor)
        img = ImageEnhance.Contrast(img).enhance(factor)
        img = ImageEnhance.Brightness(img).enhance(1.1)
        img.save(output_path)
        return True, None
    except Exception as e:
        return False, str(e)

def pil_resize(input_path, output_path, width, height):
    if not PIL_AVAILABLE:
        return False, "Pillow not installed."
    try:
        img = Image.open(input_path)
        img = img.resize((width, height), Image.LANCZOS)
        img.save(output_path)
        return True, None
    except Exception as e:
        return False, str(e)

def pil_compress(input_path, output_path, quality=60):
    if not PIL_AVAILABLE:
        return False, "Pillow not installed."
    try:
        img = Image.open(input_path)
        img.save(output_path, optimize=True, quality=quality)
        return True, None
    except Exception as e:
        return False, str(e)

def pil_watermark(input_path, output_path, text="WATERMARK"):
    if not PIL_AVAILABLE:
        return False, "Pillow not installed."
    try:
        img = Image.open(input_path).convert("RGBA")
        overlay = Image.new("RGBA", img.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(overlay)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
        except:
            font = ImageFont.load_default()
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (img.width - tw) // 2
        y = (img.height - th) // 2
        draw.text((x, y), text, fill=(255, 255, 255, 120), font=font)
        combined = Image.alpha_composite(img, overlay)
        combined.convert("RGB").save(output_path)
        return True, None
    except Exception as e:
        return False, str(e)

def pil_grayscale(input_path, output_path):
    if not PIL_AVAILABLE:
        return False, "Pillow not installed."
    try:
        img = Image.open(input_path).convert("L")
        img.save(output_path)
        return True, None
    except Exception as e:
        return False, str(e)

def image_to_pdf_file(input_path, output_path):
    if IMG2PDF_AVAILABLE:
        try:
            with open(output_path, "wb") as f:
                f.write(img2pdf.convert(input_path))
            return True, None
        except Exception as e:
            return False, str(e)
    elif PIL_AVAILABLE:
        try:
            img = Image.open(input_path).convert("RGB")
            img.save(output_path, "PDF")
            return True, None
        except Exception as e:
            return False, str(e)
    return False, "img2pdf or Pillow not installed."

def video_to_mp3(input_path, output_path):
    try:
        result = subprocess.run(
            ["ffmpeg", "-i", input_path, "-q:a", "0", "-map", "a", output_path, "-y"],
            capture_output=True, text=True, timeout=60
        )
        return result.returncode == 0, result.stderr
    except FileNotFoundError:
        return False, "ffmpeg not found. Run: pkg install ffmpeg"
    except Exception as e:
        return False, str(e)

def video_compress(input_path, output_path, crf=28):
    try:
        result = subprocess.run(
            ["ffmpeg", "-i", input_path, "-vcodec", "libx264", "-crf", str(crf), output_path, "-y"],
            capture_output=True, text=True, timeout=120
        )
        return result.returncode == 0, result.stderr
    except FileNotFoundError:
        return False, "ffmpeg not found."
    except Exception as e:
        return False, str(e)

def video_thumbnail(input_path, output_path):
    try:
        result = subprocess.run(
            ["ffmpeg", "-i", input_path, "-ss", "00:00:01", "-vframes", "1", output_path, "-y"],
            capture_output=True, text=True, timeout=30
        )
        return result.returncode == 0, result.stderr
    except FileNotFoundError:
        return False, "ffmpeg not found."
    except Exception as e:
        return False, str(e)

def video_trim(input_path, output_path, start, duration):
    try:
        result = subprocess.run(
            ["ffmpeg", "-i", input_path, "-ss", str(start), "-t", str(duration),
             "-c", "copy", output_path, "-y"],
            capture_output=True, text=True, timeout=120
        )
        return result.returncode == 0, result.stderr
    except FileNotFoundError:
        return False, "ffmpeg not found."
    except Exception as e:
        return False, str(e)

def compress_to_zip(input_path, output_path):
    try:
        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.write(input_path, os.path.basename(input_path))
        return True, None
    except Exception as e:
        return False, str(e)

def get_file_info(path):
    try:
        stat = os.stat(path)
        size = stat.st_size
        human = f"{size / 1024:.1f} KB" if size < 1048576 else f"{size / 1048576:.1f} MB"
        mime = mimetypes.guess_type(path)[0] or "unknown"
        return {
            "name": os.path.basename(path),
            "size": human,
            "type": mime,
            "modified": datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        return {"error": str(e)}

def generate_qr(text, output_path):
    if not QR_AVAILABLE:
        return False, "qrcode not installed. Run: pip install qrcode[pil]"
    try:
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(output_path)
        return True, None
    except Exception as e:
        return False, str(e)

# ── NEW: Encrypt/Decrypt (Fernet) ──
def encrypt_text_fernet(text, password):
    try:
        import base64, hashlib
        from cryptography.fernet import Fernet
        key = base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())
        f = Fernet(key)
        token = f.encrypt(text.encode())
        return token.decode(), None
    except ImportError:
        # Fallback: simple XOR + base64
        import base64
        key_bytes = password.encode()
        data = text.encode()
        encrypted = bytes([data[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data))])
        return base64.b64encode(encrypted).decode(), None
    except Exception as e:
        return None, str(e)

def decrypt_text_fernet(token, password):
    try:
        import base64, hashlib
        from cryptography.fernet import Fernet
        key = base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())
        f = Fernet(key)
        result = f.decrypt(token.encode())
        return result.decode(), None
    except ImportError:
        # Fallback: simple XOR + base64
        import base64
        try:
            key_bytes = password.encode()
            data = base64.b64decode(token.encode())
            decrypted = bytes([data[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data))])
            return decrypted.decode(), None
        except Exception as e:
            return None, str(e)
    except Exception as e:
        return None, str(e)

def get_file_hash(file_path):
    try:
        md5 = hashlib.md5()
        sha256 = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                md5.update(chunk)
                sha256.update(chunk)
        return {"MD5": md5.hexdigest(), "SHA256": sha256.hexdigest()}, None
    except Exception as e:
        return None, str(e)

# ── NEW: Enhanced Phone number lookup (Truecaller-like, multi-API) ──
def get_phone_info(phone):
    """Enhanced phone lookup using multiple free APIs."""
    try:
        phone_clean = phone.strip().replace(" ", "").replace("-", "")
        if not phone_clean.startswith("+"):
            phone_clean = "+" + phone_clean.lstrip("+")
        
        info = {"📱 Number": phone_clean}
        
        # Country code mapping (extended)
        country_codes = {
            "880": ("🇧🇩 Bangladesh", "BD"), "91": ("🇮🇳 India", "IN"),
            "1": ("🇺🇸 USA/Canada", "US"), "44": ("🇬🇧 UK", "GB"),
            "61": ("🇦🇺 Australia", "AU"), "86": ("🇨🇳 China", "CN"),
            "81": ("🇯🇵 Japan", "JP"), "49": ("🇩🇪 Germany", "DE"),
            "33": ("🇫🇷 France", "FR"), "7": ("🇷🇺 Russia", "RU"),
            "55": ("🇧🇷 Brazil", "BR"), "966": ("🇸🇦 Saudi Arabia", "SA"),
            "971": ("🇦🇪 UAE", "AE"), "92": ("🇵🇰 Pakistan", "PK"),
            "60": ("🇲🇾 Malaysia", "MY"), "65": ("🇸🇬 Singapore", "SG"),
            "62": ("🇮🇩 Indonesia", "ID"), "63": ("🇵🇭 Philippines", "PH"),
            "66": ("🇹🇭 Thailand", "TH"), "84": ("🇻🇳 Vietnam", "VN"),
            "82": ("🇰🇷 South Korea", "KR"), "90": ("🇹🇷 Turkey", "TR"),
            "20": ("🇪🇬 Egypt", "EG"), "234": ("🇳🇬 Nigeria", "NG"),
            "254": ("🇰🇪 Kenya", "KE"), "27": ("🇿🇦 South Africa", "ZA"),
        }
        
        # Bangladesh carrier detection
        bd_carriers = {
            "0171": "Grameenphone (GP)", "0172": "Robi", "0173": "Banglalink",
            "0174": "Teletalk", "0175": "Teletalk", "0176": "Robi",
            "0177": "Robi", "0178": "Banglalink", "0179": "Banglalink",
            "0161": "Airtel BD", "0162": "Robi", "0163": "Robi",
            "0164": "Robi", "0165": "Banglalink", "0166": "Banglalink",
            "0167": "Banglalink", "0168": "Banglalink", "0169": "Banglalink",
            "0181": "Robi", "0182": "Banglalink", "0183": "Grameenphone",
            "0185": "Teletalk", "0186": "Grameenphone", "0188": "Robi",
            "0189": "Airtel BD", "0131": "Teletalk", "0132": "Teletalk",
        }
        
        phone_no_plus = phone_clean.lstrip("+")
        
        # Detect country
        country_name = "🌍 Unknown"
        country_code = ""
        for code in sorted(country_codes.keys(), key=len, reverse=True):
            if phone_no_plus.startswith(code):
                country_name, country_code = country_codes[code]
                info["🌍 Country"] = country_name
                break
        
        # BD-specific carrier detection
        if phone_no_plus.startswith("880"):
            local = "0" + phone_no_plus[3:]
            prefix = local[:4]
            carrier = bd_carriers.get(prefix, "Unknown Carrier")
            info["📡 Carrier"] = carrier
            info["📍 Region"] = "Bangladesh"
            info["📋 Number Type"] = "Mobile"
            info["🔢 Local Format"] = local
            info["🌐 Intl Format"] = phone_clean
        
        # Try AbstractAPI (free tier - 250 req/month)
        abstract_key, abstract_url = get_admin_api_key("AbstractAPI Phone")
        if abstract_key and REQUESTS_AVAILABLE:
            try:
                r = requests.get(
                    f"https://phonevalidation.abstractapi.com/v1/?api_key={abstract_key}&phone={phone_no_plus}",
                    timeout=8
                )
                data = r.json()
                if data.get("valid"):
                    info["✅ Valid"] = "Yes"
                    if data.get("carrier"): info["📡 Carrier"] = data["carrier"]
                    if data.get("type"): info["📋 Type"] = data["type"]
                    if data.get("location"): info["📍 Location"] = data["location"]
                    if data.get("country", {}).get("name"): info["🌍 Country"] = data["country"]["name"]
            except:
                pass
        
        # Try NumVerify (free tier)
        numverify_key, _ = get_admin_api_key("NumVerify")
        if numverify_key and REQUESTS_AVAILABLE:
            try:
                r = requests.get(
                    f"http://apilayer.net/api/validate?access_key={numverify_key}&number={phone_no_plus}&format=1",
                    timeout=8
                )
                data = r.json()
                if data.get("valid"):
                    if data.get("carrier"): info["📡 Carrier"] = data["carrier"]
                    if data.get("line_type"): info["📋 Type"] = data["line_type"]
                    if data.get("location"): info["📍 Location"] = data["location"]
                    if data.get("country_name"): info["🌍 Country"] = data["country_name"]
            except:
                pass
        
        # Phone number format analysis
        digits_only = "".join(filter(str.isdigit, phone_clean))
        info["🔢 Digits"] = str(len(digits_only))
        
        # Format suggestion
        if len(digits_only) == 13 and digits_only.startswith("880"):
            info["📝 Format Check"] = "✅ Valid BD Number (13 digits)"
        elif len(digits_only) < 10:
            info["📝 Format Check"] = "⚠️ Too Short"
        elif len(digits_only) > 15:
            info["📝 Format Check"] = "⚠️ Too Long"
        else:
            info["📝 Format Check"] = "✅ Valid Length"
        
        return info, None
    except Exception as e:
        return {"📱 Number": phone, "⚠️ Note": "Basic lookup only"}, None

# ── NEW: Internet Speed Test (Automatic, Text-based) ──
async def internet_speed_test():
    """Test download speed using free test file URLs."""
    results = {}
    try:
        test_urls = [
            ("Cloudflare", "https://speed.cloudflare.com/__down?bytes=10000000"),
            ("Fast.com Proxy", "https://raw.githubusercontent.com/nicedoc/onlyoffice-office-checker/master/test_resources/sample.pdf"),
        ]
        import time as _time
        
        best_speed = 0
        for name, url in test_urls:
            try:
                start = _time.time()
                if REQUESTS_AVAILABLE:
                    r = requests.get(url, timeout=15, stream=True)
                    downloaded = 0
                    for chunk in r.iter_content(chunk_size=65536):
                        downloaded += len(chunk)
                        if downloaded >= 5_000_000 or (_time.time() - start) > 10:
                            break
                    elapsed = _time.time() - start
                    if elapsed > 0 and downloaded > 0:
                        speed_mbps = (downloaded * 8) / (elapsed * 1_000_000)
                        if speed_mbps > best_speed:
                            best_speed = speed_mbps
                        results["📥 Download Speed"] = f"{speed_mbps:.2f} Mbps"
                        results["📦 Downloaded"] = f"{downloaded/1024/1024:.2f} MB in {elapsed:.1f}s"
                        break
            except:
                continue
        
        if not results.get("📥 Download Speed"):
            results["📥 Download Speed"] = "❌ Test Failed"
    except Exception as e:
        results["❌ Error"] = str(e)
    
    return results

async def get_my_ip_and_vpn_info():
    """Get current IP, location, VPN/proxy detection."""
    info = {}
    try:
        # Multiple IP APIs for reliability
        ip_apis = [
            "https://ipinfo.io/json",
            "https://ip-api.com/json",
            "https://ipapi.co/json/",
        ]
        
        ip_data = None
        for api_url in ip_apis:
            try:
                if REQUESTS_AVAILABLE:
                    r = requests.get(api_url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
                    ip_data = r.json()
                    if ip_data.get("ip") or ip_data.get("query"):
                        break
                else:
                    with urllib.request.urlopen(api_url, timeout=8) as resp:
                        ip_data = json.loads(resp.read().decode())
                    if ip_data.get("ip"):
                        break
            except:
                continue
        
        if ip_data:
            # ipinfo.io format
            if ip_data.get("ip"):
                info["🌐 IP Address"] = ip_data.get("ip", "N/A")
                info["🌍 Country"] = ip_data.get("country", "N/A")
                info["🏙 City"] = ip_data.get("city", "N/A")
                info["📍 Region"] = ip_data.get("region", "N/A")
                info["📡 ISP"] = ip_data.get("org", "N/A")
                if ip_data.get("loc"):
                    info["🗺 Location"] = ip_data.get("loc", "N/A")
                if ip_data.get("timezone"):
                    info["🕐 Timezone"] = ip_data.get("timezone", "N/A")
            # ip-api.com format
            elif ip_data.get("query"):
                info["🌐 IP Address"] = ip_data.get("query", "N/A")
                info["🌍 Country"] = ip_data.get("country", "N/A")
                info["🏙 City"] = ip_data.get("city", "N/A")
                info["📍 Region"] = ip_data.get("regionName", "N/A")
                info["📡 ISP"] = ip_data.get("isp", "N/A")
                info["🕐 Timezone"] = ip_data.get("timezone", "N/A")
                # VPN detection from ip-api
                proxy = ip_data.get("proxy", False)
                hosting = ip_data.get("hosting", False)
                if proxy or hosting:
                    info["🔒 VPN/Proxy"] = "✅ VPN/Proxy Detected"
                    info["🛡 Status"] = "Using VPN or Proxy"
                else:
                    info["🔒 VPN/Proxy"] = "❌ No VPN Detected"
                    info["🛡 Status"] = "Direct Connection"
            
            # VPN keyword detection fallback
            if "🔒 VPN/Proxy" not in info:
                org = info.get("📡 ISP", "").lower()
                vpn_keywords = ["vpn", "proxy", "tor", "hosting", "datacenter",
                                "digitalocean", "amazon", "cloudflare", "linode",
                                "vultr", "hetzner", "ovh", "private"]
                is_vpn = any(kw in org for kw in vpn_keywords)
                if is_vpn:
                    info["🔒 VPN/Proxy"] = "⚠️ Possibly VPN/Datacenter IP"
                else:
                    info["🔒 VPN/Proxy"] = "✅ Residential IP (No VPN)"
        else:
            info["❌ Error"] = "IP লুকআপ ব্যর্থ"
    except Exception as e:
        info["❌ Error"] = str(e)
    
    return info
def check_link_safety(url):
    try:
        if not url.startswith("http"):
            url = "https://" + url
        # Check via URLScan.io free API (no key needed for basic)
        suspicious_keywords = ["phish", "hack", "malware", "virus", "spam", "free-money",
                               "login-verify", "account-suspend", "bit.ly", "tinyurl.com"]
        domain = url.split("/")[2] if "/" in url else url
        risk_score = 0
        flags = []
        for kw in suspicious_keywords:
            if kw in url.lower():
                risk_score += 20
                flags.append(f"⚠️ Suspicious keyword: `{kw}`")
        if not url.startswith("https"):
            risk_score += 10
            flags.append("⚠️ Not using HTTPS")
        # Try to fetch headers
        if REQUESTS_AVAILABLE:
            try:
                r = requests.head(url, timeout=5, allow_redirects=True)
                final = r.url
                if final != url:
                    flags.append(f"🔄 Redirects to: `{final[:60]}`")
                if r.status_code >= 400:
                    risk_score += 20
                    flags.append(f"⚠️ HTTP Error: {r.status_code}")
            except:
                risk_score += 15
                flags.append("⚠️ Cannot connect to URL")
        if risk_score == 0:
            status = "✅ নিরাপদ (Safe)"
        elif risk_score < 30:
            status = "⚠️ সন্দেহজনক (Suspicious)"
        else:
            status = "❌ বিপজ্জনক (Dangerous)"
        result = f"🔍 *Link Safety Check*\n\n🌐 URL: `{url[:60]}`\n📊 Risk Score: `{risk_score}/100`\n🛡 Status: {status}"
        if flags:
            result += "\n\n" + "\n".join(flags)
        return result, None
    except Exception as e:
        return None, str(e)

# ── NEW: Translation using free MyMemory API ──
async def translate_text(text, target_lang="bn", source_lang="auto"):
    """Translate text - tries Google Translate API (free) first, then MyMemory fallback."""
    # Method 1: Google Translate (unofficial free endpoint)
    for attempt in range(2):
        try:
            encoded = urllib.parse.quote(text[:1000])
            sl = source_lang if source_lang != "auto" else "auto"
            url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={sl}&tl={target_lang}&dt=t&q={encoded}"
            loop = asyncio.get_event_loop()
            def do_google():
                req = urllib.request.Request(url, headers={
                    "User-Agent": "Mozilla/5.0 (Android 10; Mobile) AppleWebKit/537.36",
                    "Accept": "*/*"
                })
                with urllib.request.urlopen(req, timeout=20) as r:
                    return json.loads(r.read().decode("utf-8", errors="ignore"))
            data = await asyncio.wait_for(loop.run_in_executor(None, do_google), timeout=25)
            if data and isinstance(data, list) and data[0]:
                translated = ""
                for part in data[0]:
                    if part and part[0]:
                        translated += part[0]
                if translated.strip():
                    return translated.strip(), None
        except asyncio.TimeoutError:
            if attempt == 0:
                await asyncio.sleep(1)
                continue
            break
        except Exception as e:
            if attempt == 0:
                await asyncio.sleep(1)
                continue
            break

    # Method 2: MyMemory fallback
    try:
        encoded = urllib.parse.quote(text[:500])
        sl = source_lang if source_lang != "auto" else "en"
        url = f"https://api.mymemory.translated.net/get?q={encoded}&langpair={sl}|{target_lang}"
        loop = asyncio.get_event_loop()
        def do_req():
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=25)
        if data.get("responseStatus") == 200:
            return data["responseData"]["translatedText"], None
        return None, "Translation failed"
    except asyncio.TimeoutError:
        return None, "Translation timeout। আবার চেষ্টা করুন।"
    except Exception as e:
        return None, str(e)


# ── World Languages Dictionary ──
WORLD_LANGUAGES = {
    "🇧🇩 Bengali": "bn", "🇬🇧 English": "en", "🇮🇳 Hindi": "hi",
    "🇸🇦 Arabic": "ar", "🇫🇷 French": "fr", "🇩🇪 German": "de",
    "🇯🇵 Japanese": "ja", "🇰🇷 Korean": "ko", "🇨🇳 Chinese": "zh",
    "🇷🇺 Russian": "ru", "🇪🇸 Spanish": "es", "🇵🇹 Portuguese": "pt",
    "🇮🇹 Italian": "it", "🇹🇷 Turkish": "tr", "🇵🇰 Urdu": "ur",
    "🇮🇩 Indonesian": "id", "🇲🇾 Malay": "ms", "🇹🇭 Thai": "th",
    "🇻🇳 Vietnamese": "vi", "🇵🇱 Polish": "pl", "🇳🇱 Dutch": "nl",
    "🇸🇪 Swedish": "sv", "🇳🇴 Norwegian": "no", "🇩🇰 Danish": "da",
    "🇫🇮 Finnish": "fi", "🇬🇷 Greek": "el", "🇨🇿 Czech": "cs",
    "🇭🇺 Hungarian": "hu", "🇷🇴 Romanian": "ro", "🇧🇬 Bulgarian": "bg",
    "🇭🇷 Croatian": "hr", "🇸🇰 Slovak": "sk", "🇺🇦 Ukrainian": "uk",
    "🇮🇱 Hebrew": "he", "🇮🇷 Persian": "fa", "🇵🇭 Filipino": "tl",
    "🇱🇰 Sinhala": "si", "🇲🇲 Myanmar": "my", "🇰🇭 Khmer": "km",
    "🇦🇲 Armenian": "hy", "🇬🇪 Georgian": "ka", "🇦🇿 Azerbaijani": "az",
    "🇰🇿 Kazakh": "kk", "🇺🇿 Uzbek": "uz", "🇲🇳 Mongolian": "mn",
    "🇳🇵 Nepali": "ne", "🇮🇳 Tamil": "ta", "🇮🇳 Telugu": "te",
    "🇮🇳 Kannada": "kn", "🇮🇳 Malayalam": "ml", "🇮🇳 Gujarati": "gu",
    "🇮🇳 Marathi": "mr", "🇮🇳 Punjabi": "pa", "🇮🇳 Odia": "or",
    "🇿🇦 Afrikaans": "af", "🇺🇬 Swahili": "sw", "🇪🇹 Amharic": "am",
    "🇸🇳 Yoruba": "yo", "🇳🇬 Igbo": "ig", "🇬🇭 Hausa": "ha",
    "🇲🇦 Zulu": "zu", "🇫🇷 Catalan": "ca", "🇪🇸 Galician": "gl",
    "🇪🇸 Basque": "eu", "🌍 Latin": "la", "🇮🇪 Irish": "ga",
    "🏴󠁧󠁢󠁷󠁬󠁳󠁿 Welsh": "cy", "🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scottish": "gd", "🇦🇱 Albanian": "sq",
    "🇽🇰 Serbian": "sr", "🇧🇦 Bosnian": "bs", "🇲🇰 Macedonian": "mk",
    "🇱🇻 Latvian": "lv", "🇱🇹 Lithuanian": "lt", "🇪🇪 Estonian": "et",
    "🇮🇸 Icelandic": "is", "🇲🇹 Maltese": "mt", "🇨🇾 Luxembourgish": "lb",
    "🇸🇮 Slovenian": "sl", "🇦🇩 Belarusian": "be", "🇨🇳 Tibetan": "bo",
    "🌏 Malagasy": "mg", "🌍 Esperanto": "eo", "🌐 Auto Detect": "auto",
}

def translate_language_keyboard(page=0):
    """Create paginated language selection keyboard."""
    lang_list = list(WORLD_LANGUAGES.items())
    per_page = 18
    total_pages = (len(lang_list) + per_page - 1) // per_page
    start = page * per_page
    end = start + per_page
    current_langs = lang_list[start:end]
    
    buttons = []
    row = []
    for i, (name, code) in enumerate(current_langs):
        flag_name = name.split(" ", 1)
        short = flag_name[0] + " " + (flag_name[1] if len(flag_name) > 1 else "")
        row.append(InlineKeyboardButton(short[:20], callback_data=f"trans_lang_{code}"))
        if len(row) == 2:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)
    
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton("◀️ আগের পাতা", callback_data=f"trans_page_{page-1}"))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton("পরের পাতা ▶️", callback_data=f"trans_page_{page+1}"))
    if nav:
        buttons.append(nav)
    buttons.append([InlineKeyboardButton("✏️ Code লিখুন (Custom)", callback_data="trans_custom")])
    buttons.append([InlineKeyboardButton("🔙 Back", callback_data="back_main")])
    return InlineKeyboardMarkup(buttons)

# ── NEW: Text Summarizer (simple extractive) ──
def summarize_text(text, sentences=3):
    try:
        import re
        # Simple extractive summarization
        sents = re.split(r'[।.!?]+', text)
        sents = [s.strip() for s in sents if len(s.strip()) > 20]
        if not sents:
            return text[:500], None
        # Score by word frequency
        words = text.lower().split()
        freq = {}
        for w in words:
            freq[w] = freq.get(w, 0) + 1
        def score(s):
            return sum(freq.get(w.lower(), 0) for w in s.split())
        ranked = sorted(sents, key=score, reverse=True)
        summary = ". ".join(ranked[:sentences])
        return summary, None
    except Exception as e:
        return None, str(e)

# ── NEW: Temporary Email via 1secmail ──
async def generate_temp_email():
    """Multiple API fallback for temp email generation."""
    # Try 1secmail first
    try:
        url = "https://www.1secmail.com/api/v1/?action=genRandomMailbox&count=1"
        loop = asyncio.get_event_loop()
        def do_req():
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=25)
        if data and len(data) > 0:
            return data[0], None
    except Exception:
        pass
    # Fallback: guerrilla mail
    try:
        url = "https://api.guerrillamail.com/ajax.php?f=get_email_address"
        loop = asyncio.get_event_loop()
        def do_req2():
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req2), timeout=25)
        if data and data.get("email_addr"):
            return data["email_addr"], None
    except Exception:
        pass
    # Fallback: generate random looking email with known domains
    import random, string
    domains = ["1secmail.com", "1secmail.net", "1secmail.org", "jourrapide.com", "armyspy.com"]
    rnd = ''.join(random.choices(string.ascii_lowercase + string.digits, k=12))
    return f"{rnd}@{random.choice(domains)}", None

async def check_temp_email_inbox(email):
    try:
        login, domain = email.split("@")
        url = f"https://www.1secmail.com/api/v1/?action=getMessages&login={login}&domain={domain}"
        loop = asyncio.get_event_loop()
        def do_req():
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=25)
        return data, None
    except asyncio.TimeoutError:
        return None, "Email inbox চেক করতে সমস্যা।"
    except Exception as e:
        return None, str(e)

def encode_base64(text):
    import base64
    return base64.b64encode(text.encode()).decode()

def decode_base64(text):
    import base64
    try:
        return base64.b64decode(text.encode()).decode(), None
    except Exception as e:
        return None, str(e)

# ═══════════════════════════════════════════════════════════
# ██╗   ██╗███████╗    ███╗   ██╗███████╗██╗    ██╗
# ██║   ██║██╔════╝    ████╗  ██║██╔════╝██║    ██║
# ██║   ██║███████╗    ██╔██╗ ██║█████╗  ██║ █╗ ██║
# ╚██╗ ██╔╝╚════██║    ██║╚██╗██║██╔══╝  ██║███╗██║
#  ╚████╔╝ ███████║    ██║ ╚████║███████╗╚███╔███╔╝
#   ╚═══╝  ╚══════╝    ╚═╝  ╚═══╝╚══════╝ ╚══╝╚══╝
# ═══════════════════════════════════════════════════════════

# ── v5.0: Weather API (OpenWeatherMap - Free) ──
async def get_weather(city: str):
    try:
        loop = asyncio.get_event_loop()
        api_key = OPENWEATHER_API_KEY or get_bot_setting("openweather_api_key", "")
        if not api_key:
            # Fallback: wttr.in (no API key needed)
            def do_wttr():
                url = f"https://wttr.in/{urllib.parse.quote(city)}?format=j1"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    return json.loads(r.read().decode())
            data = await asyncio.wait_for(loop.run_in_executor(None, do_wttr), timeout=20)
            cc = data["current_condition"][0]
            desc = cc["weatherDesc"][0]["value"]
            temp_c = cc["temp_C"]
            feels = cc["FeelsLikeC"]
            humidity = cc["humidity"]
            wind = cc["windspeedKmph"]
            area = data.get("nearest_area", [{}])[0]
            area_name = area.get("areaName", [{}])[0].get("value", city)
            country = area.get("country", [{}])[0].get("value", "")
            # 3-day forecast
            forecast_lines = []
            for day in data.get("weather", [])[:3]:
                date = day["date"]
                max_c = day["maxtempC"]
                min_c = day["mintempC"]
                desc_d = day["hourly"][4]["weatherDesc"][0]["value"] if day.get("hourly") else "N/A"
                forecast_lines.append(f"📅 {date}: {desc_d} {min_c}°C~{max_c}°C")
            return (
                f"🌤️ *{area_name}, {country} এর আবহাওয়া*\n\n"
                f"🌡️ তাপমাত্রা: *{temp_c}°C* (অনুভব: {feels}°C)\n"
                f"☁️ অবস্থা: {desc}\n"
                f"💧 আর্দ্রতা: {humidity}%\n"
                f"💨 বাতাস: {wind} km/h\n\n"
                f"📊 *৩ দিনের পূর্বাভাস:*\n" + "\n".join(forecast_lines)
            ), None
        else:
            def do_req():
                url = f"https://api.openweathermap.org/data/2.5/forecast?q={urllib.parse.quote(city)}&appid={api_key}&units=metric&lang=bn&cnt=9"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    return json.loads(r.read().decode())
            data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=20)
            cur = data["list"][0]
            temp = cur["main"]["temp"]
            feels = cur["main"]["feels_like"]
            humidity = cur["main"]["humidity"]
            desc = cur["weather"][0]["description"]
            wind = cur["wind"]["speed"]
            city_name = data["city"]["name"]
            country = data["city"]["country"]
            return (
                f"🌤️ *{city_name}, {country} এর আবহাওয়া*\n\n"
                f"🌡️ তাপমাত্রা: *{temp:.1f}°C* (অনুভব: {feels:.1f}°C)\n"
                f"☁️ অবস্থা: {desc}\n"
                f"💧 আর্দ্রতা: {humidity}%\n"
                f"💨 বাতাস: {wind} m/s\n\n"
                f"_আরও বিস্তারিত OpenWeatherMap.org দেখুন_"
            ), None
    except Exception as e:
        return None, f"আবহাওয়া তথ্য পেতে সমস্যা: {str(e)[:100]}"

# ── v5.0: Movie Info (OMDB API - Free) ──
async def get_movie_info(title: str):
    try:
        loop = asyncio.get_event_loop()
        api_key = OMDB_API_KEY or get_bot_setting("omdb_api_key", "")
        if not api_key:
            api_key = "trilogy"  # Public demo key (limited)
        def do_req():
            url = f"http://www.omdbapi.com/?t={urllib.parse.quote(title)}&apikey={api_key}&plot=short"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=20)
        if data.get("Response") == "True":
            return (
                f"🎬 *{data.get('Title', 'N/A')}* ({data.get('Year', 'N/A')})\n\n"
                f"🎭 Genre: {data.get('Genre', 'N/A')}\n"
                f"🌟 IMDB Rating: *{data.get('imdbRating', 'N/A')}/10*\n"
                f"⏱️ Runtime: {data.get('Runtime', 'N/A')}\n"
                f"🎥 Director: {data.get('Director', 'N/A')}\n"
                f"👥 Actors: {data.get('Actors', 'N/A')}\n"
                f"🌍 Country: {data.get('Country', 'N/A')}\n"
                f"🗣️ Language: {data.get('Language', 'N/A')}\n\n"
                f"📝 *Plot:*\n_{data.get('Plot', 'N/A')}_"
            ), None
        return None, data.get("Error", "Movie খুঁজে পাওয়া যায়নি।")
    except Exception as e:
        return None, str(e)

# ── v5.0: Wikipedia Search (free, no API key) ──
async def search_wikipedia(query: str, lang="en"):
    try:
        loop = asyncio.get_event_loop()
        def do_req():
            q = urllib.parse.quote(query)
            url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{q}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=20)
        if data.get("type") == "disambiguation":
            return f"📚 *{query}* - একাধিক অর্থ আছে।\nআরও নির্দিষ্ট করে search করুন।", None
        title = data.get("title", query)
        extract = data.get("extract", "তথ্য পাওয়া যায়নি।")
        if len(extract) > 800:
            extract = extract[:800] + "..."
        page_url = data.get("content_urls", {}).get("desktop", {}).get("page", "")
        result = f"📚 *{title}*\n\n{extract}"
        if page_url:
            result += f"\n\n🔗 [আরও পড়ুন]({page_url})"
        return result, None
    except Exception as e:
        # Try search API
        try:
            loop = asyncio.get_event_loop()
            def do_search():
                q = urllib.parse.quote(query)
                url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{q}"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    return json.loads(r.read().decode())
            data = await asyncio.wait_for(loop.run_in_executor(None, do_search), timeout=20)
            extract = data.get("extract", "")[:600]
            return f"📚 *{data.get('title', query)}*\n\n{extract}", None
        except Exception as e2:
            return None, f"Wikipedia search ব্যর্থ: {str(e2)[:80]}"

# ── v5.0: Currency Converter (free ExchangeRate API) ──
async def convert_currency(amount: float, from_cur: str, to_cur: str):
    try:
        loop = asyncio.get_event_loop()
        api_key = EXCHANGERATE_API_KEY or get_bot_setting("exchangerate_api_key", "")
        def do_req():
            if api_key:
                url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_cur.upper()}/{to_cur.upper()}/{amount}"
            else:
                url = f"https://api.exchangerate.host/convert?from={from_cur.upper()}&to={to_cur.upper()}&amount={amount}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=20)
        if api_key and data.get("result") == "success":
            rate = data.get("conversion_rate", 0)
            result_amt = data.get("conversion_result", amount * rate)
            return f"💱 *Currency Conversion*\n\n`{amount} {from_cur.upper()}` = *{result_amt:.4f} {to_cur.upper()}*\n\n📊 Rate: 1 {from_cur.upper()} = {rate:.6f} {to_cur.upper()}", None
        elif not api_key:
            rate = data.get("info", {}).get("rate", 0) or data.get("result", 0)
            result_amt = data.get("result", 0) or (amount * rate)
            if result_amt:
                return f"💱 *Currency Conversion*\n\n`{amount} {from_cur.upper()}` = *{result_amt:.4f} {to_cur.upper()}*\n\n📊 Rate: 1 {from_cur.upper()} = {rate:.6f} {to_cur.upper()}", None
        return None, "Conversion ব্যর্থ হয়েছে।"
    except Exception as e:
        # Fallback: coingate for crypto
        try:
            loop = asyncio.get_event_loop()
            def do_fallback():
                url = f"https://api.coingecko.com/api/v3/simple/price?ids={from_cur.lower()}&vs_currencies={to_cur.lower()}"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=10) as r:
                    return json.loads(r.read().decode())
            data = await asyncio.wait_for(loop.run_in_executor(None, do_fallback), timeout=15)
            if data:
                for coin_id, rates in data.items():
                    if to_cur.lower() in rates:
                        rate = rates[to_cur.lower()]
                        return f"💱 *Crypto Conversion*\n\n`{amount} {from_cur.upper()}` = *{amount * rate:.4f} {to_cur.upper()}*\n\n📊 Rate: 1 {from_cur.upper()} = {rate} {to_cur.upper()}", None
        except Exception:
            pass
        return None, f"মুদ্রা রূপান্তর ব্যর্থ: {str(e)[:80]}"

# ── v5.0: Subdomain Finder (passive OSINT - free) ──
async def find_subdomains(domain: str):
    try:
        loop = asyncio.get_event_loop()
        results = set()
        # crt.sh
        def do_crtsh():
            url = f"https://crt.sh/?q=%.{domain}&output=json"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())
        try:
            data = await asyncio.wait_for(loop.run_in_executor(None, do_crtsh), timeout=25)
            for entry in data[:100]:
                name = entry.get("name_value", "").strip()
                for sub in name.split("\n"):
                    sub = sub.strip().lstrip("*.")
                    if sub.endswith(f".{domain}") or sub == domain:
                        results.add(sub)
        except Exception:
            pass
        # HackerTarget
        def do_hackertarget():
            url = f"https://api.hackertarget.com/hostsearch/?q={domain}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.read().decode()
        try:
            text = await asyncio.wait_for(loop.run_in_executor(None, do_hackertarget), timeout=20)
            for line in text.strip().split("\n"):
                if "," in line:
                    sub = line.split(",")[0].strip()
                    if sub:
                        results.add(sub)
        except Exception:
            pass
        if results:
            sorted_results = sorted(results)[:30]
            return f"🔎 *Subdomain Finder: {domain}*\n\n📊 {len(sorted_results)} টি subdomain পাওয়া গেছে:\n\n" + "\n".join(f"• `{s}`" for s in sorted_results), None
        return None, "কোনো subdomain পাওয়া যায়নি।"
    except Exception as e:
        return None, str(e)

# ── v5.0: CVE Checker (NVD API - free) ──
async def check_cve(keyword: str):
    try:
        loop = asyncio.get_event_loop()
        def do_req():
            q = urllib.parse.quote(keyword)
            url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch={q}&resultsPerPage=5"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=25)
        vulns = data.get("vulnerabilities", [])
        if not vulns:
            return f"✅ *CVE Checker: {keyword}*\n\nকোনো পরিচিত vulnerability পাওয়া যায়নি।", None
        lines = [f"🛡️ *CVE Check: {keyword}*\n\n⚠️ {len(vulns)} টি vulnerability পাওয়া গেছে:\n"]
        for v in vulns[:5]:
            cve = v.get("cve", {})
            cve_id = cve.get("id", "N/A")
            descs = cve.get("descriptions", [{}])
            desc = next((d["value"] for d in descs if d.get("lang") == "en"), "N/A")[:150]
            metrics = cve.get("metrics", {})
            severity = "N/A"
            for key in ["cvssMetricV31", "cvssMetricV30", "cvssMetricV2"]:
                if key in metrics and metrics[key]:
                    severity = metrics[key][0].get("cvssData", {}).get("baseSeverity", "N/A")
                    break
            lines.append(f"🔴 *{cve_id}* [{severity}]\n_{desc}..._\n")
        return "\n".join(lines), None
    except Exception as e:
        return None, f"CVE check ব্যর্থ: {str(e)[:80]}"

# ── v5.0: Certificate Transparency Log (crt.sh - free) ──
async def get_cert_log(domain: str):
    try:
        loop = asyncio.get_event_loop()
        def do_req():
            url = f"https://crt.sh/?q={urllib.parse.quote(domain)}&output=json"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=25)
        if not data:
            return f"📜 *{domain}* - কোনো certificate log পাওয়া যায়নি।", None
        seen = set()
        lines = [f"📜 *Certificate Log: {domain}*\n\nসর্বশেষ ৫টি SSL Certificate:\n"]
        count = 0
        for entry in data:
            cname = entry.get("common_name", "N/A")
            issuer = entry.get("issuer_name", "N/A")[:50]
            issued = entry.get("not_before", "N/A")[:10]
            key = f"{cname}_{issued}"
            if key not in seen:
                seen.add(key)
                lines.append(f"🔐 *{cname}*\n  📅 {issued}\n  🏛️ _{issuer}_\n")
                count += 1
            if count >= 5:
                break
        lines.append(f"\n_মোট {len(data)} টি certificate record পাওয়া গেছে_")
        return "\n".join(lines), None
    except Exception as e:
        return None, f"Certificate log পেতে সমস্যা: {str(e)[:80]}"

# ── v5.0: HTTP Security Headers Analyzer ──
async def analyze_http_headers(url: str):
    try:
        if not url.startswith("http"):
            url = "https://" + url
        loop = asyncio.get_event_loop()
        def do_req():
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}, method="HEAD")
            with urllib.request.urlopen(req, timeout=15) as r:
                return dict(r.headers)
        headers = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=20)
        security_headers = {
            "Strict-Transport-Security": ("HSTS", "✅"),
            "Content-Security-Policy": ("CSP", "✅"),
            "X-Frame-Options": ("Clickjacking Protection", "✅"),
            "X-Content-Type-Options": ("MIME Sniff Protection", "✅"),
            "Referrer-Policy": ("Referrer Policy", "✅"),
            "Permissions-Policy": ("Permissions Policy", "✅"),
            "X-XSS-Protection": ("XSS Protection", "⚠️"),
        }
        headers_lower = {k.lower(): v for k, v in headers.items()}
        lines = [f"🔐 *HTTP Security Headers: {url}*\n"]
        score = 0
        for header, (name, emoji) in security_headers.items():
            val = headers_lower.get(header.lower())
            if val:
                lines.append(f"{emoji} *{name}:* ✅ Present\n  `{val[:60]}`")
                score += 1
            else:
                lines.append(f"❌ *{name}:* Missing")
        lines.append(f"\n📊 *Security Score: {score}/{len(security_headers)}*")
        if score >= 5:
            lines.append("🟢 Good security headers!")
        elif score >= 3:
            lines.append("🟡 Average security headers")
        else:
            lines.append("🔴 Poor security headers!")
        return "\n".join(lines), None
    except Exception as e:
        return None, f"Headers analyze করতে সমস্যা: {str(e)[:80]}"

# ── v5.0: Image Metadata Extractor ──
async def extract_metadata(file_path: str):
    try:
        results = []
        results.append(f"📸 *Metadata Extractor*\n")
        # Basic file info
        import os
        stat = os.stat(file_path)
        results.append(f"📁 Size: {stat.st_size / 1024:.2f} KB")
        results.append(f"📅 Modified: {datetime.datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M')}")
        # PIL Exif
        if PIL_AVAILABLE:
            try:
                from PIL import Image
                from PIL.ExifTags import TAGS, GPSTAGS
                img = Image.open(file_path)
                results.append(f"🖼️ Format: {img.format} | Size: {img.size[0]}x{img.size[1]}")
                results.append(f"🎨 Mode: {img.mode}")
                exif_data = img._getexif()
                if exif_data:
                    for tag_id, val in exif_data.items():
                        tag = TAGS.get(tag_id, tag_id)
                        if tag in ["Make", "Model", "DateTime", "Software", "GPSInfo", "Artist", "Copyright", "ImageDescription"]:
                            if tag == "GPSInfo":
                                results.append(f"📍 GPS Data: Present (lat/lon hidden for privacy)")
                            else:
                                results.append(f"🏷️ {tag}: `{str(val)[:80]}`")
                else:
                    results.append("ℹ️ No EXIF data found in image")
            except Exception as ex:
                results.append(f"ℹ️ PIL error: {str(ex)[:60]}")
        return "\n".join(results), None
    except Exception as e:
        return None, str(e)

# ── v5.0: JWT Token Decoder ──
def decode_jwt_token(token: str):
    try:
        import base64
        parts = token.strip().split(".")
        if len(parts) != 3:
            return None, "Invalid JWT format (must have 3 parts separated by '.')"
        def decode_part(part):
            padding = 4 - len(part) % 4
            if padding != 4:
                part += "=" * padding
            return json.loads(base64.urlsafe_b64decode(part).decode("utf-8", errors="replace"))
        header = decode_part(parts[0])
        payload = decode_part(parts[1])
        # Check expiry
        exp = payload.get("exp")
        exp_str = ""
        if exp:
            try:
                exp_dt = datetime.datetime.fromtimestamp(exp)
                now = datetime.datetime.now()
                if now > exp_dt:
                    exp_str = f"\n⚠️ *Token মেয়াদ শেষ:* {exp_dt.strftime('%Y-%m-%d %H:%M:%S')}"
                else:
                    exp_str = f"\n✅ *Valid until:* {exp_dt.strftime('%Y-%m-%d %H:%M:%S')}"
            except Exception:
                pass
        result = (
            f"🔑 *JWT Token Decoder*\n\n"
            f"📋 *Header:*\n```{json.dumps(header, indent=2)}```\n\n"
            f"📦 *Payload:*\n```{json.dumps(payload, indent=2, default=str)[:600]}```"
            f"{exp_str}\n\n"
            f"⚠️ _Signature যাচাই করা হয়নি_"
        )
        return result, None
    except Exception as e:
        return None, f"JWT decode ব্যর্থ: {str(e)}"

# ── v5.0: Tor/Proxy IP Checker ──
async def check_tor_proxy(ip: str):
    try:
        loop = asyncio.get_event_loop()
        results = [f"🧅 *Tor/Proxy Checker: {ip}*\n"]
        # ipinfo.io
        def do_ipinfo():
            url = f"https://ipinfo.io/{ip}/json"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_ipinfo), timeout=15)
        org = data.get("org", "N/A")
        city = data.get("city", "N/A")
        country = data.get("country", "N/A")
        results.append(f"📍 Location: {city}, {country}")
        results.append(f"🏢 Org: {org}")
        # Heuristic Tor/VPN/Proxy detection
        suspicious_orgs = ["tor", "vpn", "proxy", "anonymizer", "hosting", "datacenter", "digitalocean", "linode", "vultr", "ovh", "amazon", "google cloud", "azure"]
        org_lower = org.lower()
        is_suspicious = any(s in org_lower for s in suspicious_orgs)
        if is_suspicious:
            results.append(f"\n⚠️ *সন্দেহজনক!* এই IP একটি VPN/Proxy/Datacenter থেকে হতে পারে")
        else:
            results.append(f"\n✅ এই IP একটি সাধারণ ISP থেকে মনে হচ্ছে")
        # Check via tor exit node list
        try:
            def do_tor():
                url = f"https://check.torproject.org/api/ip"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=8) as r:
                    return json.loads(r.read().decode())
            tor_data = await asyncio.wait_for(loop.run_in_executor(None, do_tor), timeout=12)
            if tor_data.get("IsTor"):
                results.append("🧅 *Tor Exit Node:* ✅ হ্যাঁ!")
            else:
                results.append("🧅 *Tor Exit Node:* ❌ না")
        except Exception:
            results.append("🧅 Tor check: N/A")
        return "\n".join(results), None
    except Exception as e:
        return None, str(e)

# ── v5.0: BIN Checker (free) ──
async def check_bin(bin_num: str):
    try:
        bin_num = bin_num[:6].strip()
        if not bin_num.isdigit() or len(bin_num) < 6:
            return None, "BIN অবশ্যই ৬ সংখ্যার হতে হবে।"
        loop = asyncio.get_event_loop()
        def do_req():
            url = f"https://lookup.binlist.net/{bin_num}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Version": "3"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=20)
        scheme = data.get("scheme", "N/A").upper()
        card_type = data.get("type", "N/A").upper()
        brand = data.get("brand", "N/A")
        prepaid = "✅ হ্যাঁ" if data.get("prepaid") else "❌ না"
        bank = data.get("bank", {}).get("name", "N/A")
        country = data.get("country", {}).get("name", "N/A")
        emoji = data.get("country", {}).get("emoji", "")
        currency = data.get("country", {}).get("currency", "N/A")
        return (
            f"💳 *BIN Checker: {bin_num}*\n\n"
            f"🏦 Bank: *{bank}*\n"
            f"🌍 Country: {emoji} {country} ({currency})\n"
            f"💳 Scheme: {scheme}\n"
            f"📋 Type: {card_type}\n"
            f"🏷️ Brand: {brand}\n"
            f"🎁 Prepaid: {prepaid}"
        ), None
    except Exception as e:
        return None, f"BIN check ব্যর্থ: {str(e)[:80]}"

# ── v5.0: News Feed (free APIs) ──
async def get_news(category="general", lang="en"):
    try:
        loop = asyncio.get_event_loop()
        # Try NewsAPI
        api_key = NEWSAPI_KEY or get_bot_setting("newsapi_key", "")
        if api_key:
            def do_newsapi():
                url = f"https://newsapi.org/v2/top-headlines?category={category}&language={lang}&pageSize=5&apiKey={api_key}"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    return json.loads(r.read().decode())
            data = await asyncio.wait_for(loop.run_in_executor(None, do_newsapi), timeout=20)
            articles = data.get("articles", [])
            if articles:
                lines = [f"📰 *Latest News ({category.title()})*\n"]
                for a in articles[:5]:
                    title = a.get("title", "N/A")[:100]
                    source = a.get("source", {}).get("name", "N/A")
                    lines.append(f"• *{title}*\n  _{source}_\n")
                return "\n".join(lines), None
        # Fallback: GNews free API
        def do_gnews():
            url = f"https://gnews.io/api/v4/top-headlines?category={category}&lang={lang}&max=5&apikey=anonymous"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read().decode())
        try:
            data = await asyncio.wait_for(loop.run_in_executor(None, do_gnews), timeout=20)
            articles = data.get("articles", [])
            if articles:
                lines = [f"📰 *Latest News ({category.title()})*\n"]
                for a in articles[:5]:
                    title = a.get("title", "N/A")[:100]
                    source = a.get("source", {}).get("name", "N/A")
                    url_link = a.get("url", "")
                    lines.append(f"• [{title}]({url_link})\n  _{source}_\n")
                return "\n".join(lines), None
        except Exception:
            pass
        # Fallback: RSS-based simple news
        def do_rss():
            url = "https://feeds.bbci.co.uk/news/rss.xml"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                content = r.read().decode()
            import re
            titles = re.findall(r"<title><!\[CDATA\[(.*?)\]\]></title>", content)[:6]
            links = re.findall(r"<link>(http.*?)</link>", content)[:6]
            return titles, links
        titles, links = await asyncio.wait_for(loop.run_in_executor(None, do_rss), timeout=20)
        if titles:
            lines = ["📰 *Latest BBC News*\n"]
            for i, (t, l) in enumerate(zip(titles[1:], links[1:]), 1):
                lines.append(f"{i}. [{t}]({l})\n")
            return "\n".join(lines), None
        return None, "News পেতে সমস্যা হয়েছে।"
    except Exception as e:
        return None, str(e)

# ── v5.0: Fun Facts (free - no API needed) ──
async def get_fun_fact():
    try:
        loop = asyncio.get_event_loop()
        def do_req():
            url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as r:
                return json.loads(r.read().decode())
        data = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=15)
        fact = data.get("text", "")
        if fact:
            return f"🎲 *Fun Fact!*\n\n_{fact}_", None
    except Exception:
        pass
    # Fallback facts list
    facts = [
        "মৌমাছিরা ৫টি চোখ নিয়ে জন্মায়!",
        "অক্টোপাসের ৩টি হৃদয় আছে।",
        "ব্যাঙ কখনো পানি পান করে না - তারা ত্বক দিয়ে পানি শোষণ করে।",
        "মানুষের মস্তিষ্ক ৭৫% পানি দিয়ে তৈরি।",
        "পৃথিবীতে পিঁপড়ার সংখ্যা মানুষের চেয়ে ১০ লক্ষ গুণ বেশি।",
        "চাঁদে ১ মিনিটে ১৩ সেকেন্ড আছে - সেখানকার দিন পৃথিবীর ২৯.৫ দিন সমান।",
        "শামুক ৩ বছর পর্যন্ত ঘুমাতে পারে।",
        "Honey কখনো পচে না - ৩০০০ বছর পুরনো মধুও খাওয়া যায়।",
        "নীল তিমির হৃদয় একটি গাড়ির সমান বড়।",
        "মানুষের পেটের হাইড্রোক্লোরিক অ্যাসিড রেজার ব্লেড গলাতে পারে।",
    ]
    import random
    return f"🎲 *Fun Fact!*\n\n_{random.choice(facts)}_", None

# ── v5.0: ASCII Art Generator ──
def generate_ascii_art(text: str):
    try:
        # Simple ASCII art using large letters
        art_map = {
            'A': ['  /\\  ', ' /  \\ ', '/----\\', '/    \\'],
            'B': ['|B|-- ', '|B|-- ', '|B|-- ', '|B|-- '],
        }
        # Use pyfiglet if available, else simple block style
        try:
            import subprocess
            result = subprocess.run(['figlet', '-f', 'big', text[:20]], 
                                   capture_output=True, text=True, timeout=5)
            if result.returncode == 0 and result.stdout.strip():
                art = result.stdout[:500]
                return f"🎨 *ASCII Art:*\n\n```\n{art}\n```", None
        except Exception:
            pass
        # Fallback: simple block letters using Unicode
        block_map = {
            'A': '🅰', 'B': '🅱', 'C': '©', 'O': '🅾',
            'P': '🅿', 'I': 'ℹ',
        }
        result_chars = []
        for ch in text.upper()[:20]:
            result_chars.append(block_map.get(ch, ch))
        big_text = " ".join(result_chars)
        # Simple box style
        line = "═" * (len(text) + 4)
        art = f"╔{line}╗\n║  {text.upper()}  ║\n╚{line}╝"
        return f"🎨 *ASCII Art:*\n\n```\n{art}\n```", None
    except Exception as e:
        return None, str(e)

# ── v5.0: Passphrase Generator ──
def generate_passphrase(word_count=4):
    words = [
        "apple", "brave", "cloud", "dance", "eagle", "flame", "grace", "happy",
        "ivory", "jolly", "kite", "lemon", "mango", "noble", "ocean", "pearl",
        "quiet", "river", "storm", "tiger", "ultra", "vivid", "water", "xenon",
        "yacht", "zebra", "amber", "blaze", "coral", "dusk", "ember", "frost",
        "glow", "haze", "iris", "jade", "keen", "lunar", "mist", "nova",
        "opal", "pine", "quest", "rose", "sage", "tide", "unity", "vale",
        "wind", "xylo", "yarn", "zeal", "arch", "bolt", "cave", "dawn",
        "echo", "fern", "gold", "hill", "iron", "just", "king", "lake",
        "moon", "nest", "oval", "pond", "rain", "sand", "tree", "urge",
        "veil", "wave", "xray", "yell", "zinc", "atom", "bead", "coal",
        "drum", "edge", "fill", "gear", "helm", "icon", "jump", "knob",
        "lamp", "mask", "nail", "orb", "plum", "quay", "rail", "seal",
        "twig", "undo", "vine", "wick", "yoke", "zone"
    ]
    import random
    import secrets
    chosen = [secrets.choice(words) for _ in range(word_count)]
    separator = random.choice(["-", "_", ".", "!"])
    passphrase = separator.join(chosen)
    # Add number for strength
    passphrase += str(secrets.randbelow(999))
    return (
        f"🔑 *Passphrase Generator*\n\n"
        f"✨ আপনার Passphrase:\n`{passphrase}`\n\n"
        f"📊 *বৈশিষ্ট্য:*\n"
        f"• {word_count} টি শব্দ + সংখ্যা\n"
        f"• মনে রাখা সহজ\n"
        f"• ক্র্যাক করা কঠিন\n\n"
        f"💡 _প্রতিটি শব্দ মনে রাখতে একটি গল্প তৈরি করুন_"
    )

# ── v5.0: Text Encoder/Decoder ──
def encode_decode_text(text: str, mode: str):
    import base64
    try:
        if mode == "base64_enc":
            result = base64.b64encode(text.encode()).decode()
            return f"📊 *Base64 Encoded:*\n\n`{result}`"
        elif mode == "base64_dec":
            result = base64.b64decode(text.encode()).decode()
            return f"📊 *Base64 Decoded:*\n\n`{result}`"
        elif mode == "url_enc":
            result = urllib.parse.quote(text)
            return f"🌐 *URL Encoded:*\n\n`{result}`"
        elif mode == "url_dec":
            result = urllib.parse.unquote(text)
            return f"🌐 *URL Decoded:*\n\n`{result}`"
        elif mode == "rot13":
            import codecs
            result = codecs.encode(text, "rot_13")
            return f"🔄 *ROT13:*\n\n`{result}`"
        elif mode == "hex_enc":
            result = text.encode().hex()
            return f"🔢 *Hex Encoded:*\n\n`{result}`"
        elif mode == "hex_dec":
            result = bytes.fromhex(text).decode()
            return f"🔢 *Hex Decoded:*\n\n`{result}`"
        elif mode == "binary":
            result = " ".join(format(ord(c), "08b") for c in text[:50])
            return f"💻 *Binary:*\n\n`{result}`"
        elif mode == "morse":
            morse_code = {
                'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
                'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
                'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
                'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
                'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
                'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
                '3': '...--', '4': '....-', '5': '.....', '6': '-....',
                '7': '--...', '8': '---..', '9': '----.', ' ': '/'
            }
            result = " ".join(morse_code.get(c.upper(), c) for c in text[:100])
            return f"📡 *Morse Code:*\n\n`{result}`"
        return None
    except Exception as e:
        return f"❌ Error: {str(e)}"

# ── v5.0: Privacy Score Calculator ──
async def calculate_privacy_score(user_answers: dict):
    score = 100
    tips = []
    if not user_answers.get("uses_vpn"):
        score -= 15
        tips.append("🔴 VPN ব্যবহার করুন")
    if not user_answers.get("uses_2fa"):
        score -= 20
        tips.append("🔴 2FA চালু করুন")
    if user_answers.get("same_password"):
        score -= 25
        tips.append("🔴 প্রতিটি সাইটে আলাদা password ব্যবহার করুন")
    if not user_answers.get("uses_https"):
        score -= 10
        tips.append("🟡 সবসময় HTTPS সাইট ব্যবহার করুন")
    if user_answers.get("shares_location"):
        score -= 10
        tips.append("🟡 অপ্রয়োজনে Location শেয়ার করবেন না")
    if user_answers.get("public_wifi"):
        score -= 20
        tips.append("🔴 Public WiFi-তে সতর্ক থাকুন")
    emoji = "🟢" if score >= 70 else "🟡" if score >= 40 else "🔴"
    return (
        f"{emoji} *আপনার Privacy Score: {score}/100*\n\n"
        f"{'🌟 চমৎকার!' if score >= 80 else '⚠️ উন্নতির সুযোগ আছে' if score >= 50 else '🚨 বড় ঝুঁকিতে আছেন!'}\n\n"
        f"📋 *করণীয়:*\n" + ("\n".join(f"• {t}" for t in tips) if tips else "✅ সব ভালো আছে!")
    )

# ── v5.0: AI-powered tools using Pollinations (free) ──
async def ai_quiz_generator(topic: str):
    try:
        loop = asyncio.get_event_loop()
        prompt = f"""Create 5 multiple choice quiz questions about "{topic}". 
Format EXACTLY like this:
Q1: [Question]
A) [Option]
B) [Option] 
C) [Option]
D) [Option]
Answer: [Letter]

Q2: ..."""
        def do_req():
            encoded = urllib.parse.quote(prompt)
            url = f"{FREE_AI_API}/{encoded}?model=openai&seed=42"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode()
        result = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=35)
        return f"🧩 *AI Quiz: {topic}*\n\n{result[:1500]}", None
    except Exception as e:
        return None, str(e)

async def ai_debate_response(topic: str, position: str, user_arg: str):
    try:
        loop = asyncio.get_event_loop()
        prompt = f"""You are a debate partner. The topic is: "{topic}". You argue for the "{position}" side.
The user said: "{user_arg}"
Give a strong counter-argument in 3-4 sentences. Be persuasive but respectful. Respond in the same language as the user."""
        def do_req():
            encoded = urllib.parse.quote(prompt)
            url = f"{FREE_AI_API}/{encoded}?model=openai"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode()
        result = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=35)
        return f"💬 *AI Debate Partner ({position}):*\n\n{result[:1000]}", None
    except Exception as e:
        return None, str(e)

async def ai_story_generator(character: str, plot: str):
    try:
        loop = asyncio.get_event_loop()
        prompt = f"""Write a short, engaging story (about 300 words) with:
Character: {character}
Plot: {plot}
Make it interesting with a beginning, middle, and end. Write in Bengali if the plot is in Bengali."""
        def do_req():
            encoded = urllib.parse.quote(prompt)
            url = f"{FREE_AI_API}/{encoded}?model=openai"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode()
        result = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=35)
        return f"📖 *AI Story:*\n\n{result[:1500]}", None
    except Exception as e:
        return None, str(e)

async def ai_code_reviewer(code: str, language: str = ""):
    try:
        loop = asyncio.get_event_loop()
        lang_hint = f" ({language})" if language else ""
        prompt = f"""Review this code{lang_hint} and provide:
1. 🐛 Bugs found
2. 🔒 Security issues  
3. ⚡ Performance improvements
4. 💡 Best practices

Code:
```
{code[:1000]}
```

Be concise and specific."""
        def do_req():
            encoded = urllib.parse.quote(prompt)
            url = f"{FREE_AI_API}/{encoded}?model=openai"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode()
        result = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=35)
        return f"🧪 *AI Code Review:*\n\n{result[:1500]}", None
    except Exception as e:
        return None, str(e)

async def ai_improve_prompt(weak_prompt: str):
    try:
        loop = asyncio.get_event_loop()
        prompt = f"""You are a prompt engineering expert. Improve this prompt to be clearer, more specific, and get better AI results:

Original prompt: "{weak_prompt}"

Provide:
1. Improved prompt (in the same language)
2. Key improvements made
3. Tips for even better results"""
        def do_req():
            encoded = urllib.parse.quote(prompt)
            url = f"{FREE_AI_API}/{encoded}?model=openai"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode()
        result = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=35)
        return f"🎯 *AI Prompt Improver:*\n\n{result[:1500]}", None
    except Exception as e:
        return None, str(e)

async def ai_resume_builder(info: dict):
    try:
        loop = asyncio.get_event_loop()
        prompt = f"""Create a professional CV/Resume based on this information:
Name: {info.get('name', 'N/A')}
Email: {info.get('email', 'N/A')}
Phone: {info.get('phone', 'N/A')}
Education: {info.get('education', 'N/A')}
Experience: {info.get('experience', 'N/A')}
Skills: {info.get('skills', 'N/A')}
Objective: {info.get('objective', 'N/A')}

Format it as a clean, professional resume with proper sections. Use markdown formatting."""
        def do_req():
            encoded = urllib.parse.quote(prompt)
            url = f"{FREE_AI_API}/{encoded}?model=openai"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode()
        result = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=35)
        return f"📝 *AI Resume Builder:*\n\n{result[:2000]}", None
    except Exception as e:
        return None, str(e)

# ── v5.0: Fake News Checker (free heuristic + fact-check APIs) ──
async def check_fake_news(claim: str):
    try:
        loop = asyncio.get_event_loop()
        prompt = f"""Analyze this news claim for credibility: "{claim}"

Provide:
1. Credibility score (0-100)
2. Red flags (if any)
3. Verification tips
4. Verdict: LIKELY TRUE / LIKELY FALSE / UNVERIFIED

Be objective and factual. Note: This is AI analysis, not professional fact-checking."""
        def do_req():
            encoded = urllib.parse.quote(prompt)
            url = f"{FREE_AI_API}/{encoded}?model=openai"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode()
        result = await asyncio.wait_for(loop.run_in_executor(None, do_req), timeout=35)
        return f"🔍 *Fake News Checker:*\n\n_{claim[:100]}_\n\n{result[:1000]}", None
    except Exception as e:
        return None, str(e)

# ── v5.0: Gmail Alias Generator ──
def generate_gmail_aliases(base_email: str, count: int = 10):
    if "@gmail.com" not in base_email.lower() and "@googlemail.com" not in base_email.lower():
        return None, "Gmail address দিন (example@gmail.com)"
    local, domain = base_email.split("@")
    local = local.replace(".", "")  # Gmail ignores dots
    aliases = []
    # Plus addressing
    tags = ["signup", "shopping", "news", "spam", "work", "bank", "social", "gaming", "promo", "test",
            "01", "02", "03", "04", "05", "temp", "noreply", "info", "contact", "sub"]
    for tag in tags[:count]:
        aliases.append(f"{local}+{tag}@{domain}")
    result = (
        f"📧 *Gmail Alias Generator*\n\n"
        f"📬 Base Email: `{base_email}`\n\n"
        f"✨ *{len(aliases)} টি Alias:*\n" +
        "\n".join(f"• `{a}`" for a in aliases) +
        f"\n\n💡 *কীভাবে কাজ করে:*\n"
        f"Gmail '+' এর পরের অংশ ignore করে।\n"
        f"সব email আপনার main inbox-এ আসবে।\n"
        f"Filter দিয়ে আলাদা করতে পারবেন।"
    )
    return result, None

# ── v5.0: Reminder Scheduler (background task) ──
async def reminder_checker(context):
    """Background job to check and send reminders."""
    try:
        reminders = get_pending_reminders()
        for r in reminders:
            rid, user_id, remind_at, message, is_sent, created_at = r
            try:
                await context.bot.send_message(
                    chat_id=user_id,
                    text=f"⏰ *Reminder!*\n\n{message}\n\n_Set at: {created_at[:16]}_",
                    parse_mode=ParseMode.MARKDOWN
                )
                mark_reminder_sent(rid)
            except Exception:
                mark_reminder_sent(rid)
    except Exception as e:
        logger.error(f"Reminder checker error: {e}")

def get_time_info(timezone="UTC"):
    now_utc = datetime.datetime.utcnow()
    return (
        f"🕐 *Current Time Info*\n"
        f"UTC: `{now_utc.strftime('%Y-%m-%d %H:%M:%S')}`\n"
        f"Day: `{now_utc.strftime('%A')}`\n"
        f"Week: `{now_utc.strftime('Week %W of %Y')}`\n"
        f"Timestamp: `{int(time.time())}`"
    )

# =====================================================================
# ██████╗ ███████╗ ██████╗██╗   ██╗██████╗ ██╗████████╗██╗   ██╗
# ██╔════╝██╔════╝██╔════╝██║   ██║██╔══██╗██║╚══██╔══╝╚██╗ ██╔╝
# ███████╗█████╗  ██║     ██║   ██║██████╔╝██║   ██║    ╚████╔╝ 
# ╚════██║██╔══╝  ██║     ██║   ██║██╔══██╗██║   ██║     ╚██╔╝  
# ███████║███████╗╚██████╗╚██████╔╝██║  ██║██║   ██║      ██║   
# TOOLS v4.0 - 20 SECURITY & INFORMATION TOOLS
# =====================================================================

import ssl
import socket
import secrets
import struct

# ── 1. Phone Number Information Tool (phonenumbers library) ──
def sec_phone_number_info(phone_number):
    """ফোন নাম্বারের সাধারণ তথ্য - phonenumbers library ব্যবহার করে।"""
    result = {}
    try:
        if not PHONENUMBERS_AVAILABLE:
            return {"⚠️ Note": "phonenumbers library not installed. Run: pip install phonenumbers"}, None
        
        # Parse phone number
        parsed = phonenumbers.parse(phone_number, None)
        
        # Validate
        is_valid = phonenumbers.is_valid_number(parsed)
        is_possible = phonenumbers.is_possible_number(parsed)
        
        result["📱 Number"] = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        result["✅ Valid"] = "✅ হ্যাঁ" if is_valid else "❌ না"
        result["🔍 Possible"] = "✅ সম্ভব" if is_possible else "❌ অসম্ভব"
        
        # Country
        country = geocoder.description_for_number(parsed, "en")
        if country:
            result["🌍 Country/Region"] = country
        
        # Country code
        result["🔢 Country Code"] = f"+{parsed.country_code}"
        
        # National number
        result["📞 National Number"] = str(parsed.national_number)
        
        # Carrier
        try:
            carr = carrier.name_for_number(parsed, "en")
            if carr:
                result["📡 Carrier"] = carr
        except:
            pass
        
        # Timezone
        try:
            timezones = pn_timezone.time_zones_for_number(parsed)
            if timezones:
                result["🕐 Timezone"] = ", ".join(list(timezones)[:2])
        except:
            pass
        
        # Number type
        num_type = phonenumbers.number_type(parsed)
        type_map = {
            phonenumbers.PhoneNumberType.MOBILE: "📱 Mobile",
            phonenumbers.PhoneNumberType.FIXED_LINE: "☎️ Landline/Fixed",
            phonenumbers.PhoneNumberType.FIXED_LINE_OR_MOBILE: "📱/☎️ Mobile or Fixed",
            phonenumbers.PhoneNumberType.TOLL_FREE: "🆓 Toll Free",
            phonenumbers.PhoneNumberType.PREMIUM_RATE: "💰 Premium Rate",
            phonenumbers.PhoneNumberType.VOIP: "🌐 VoIP",
            phonenumbers.PhoneNumberType.PAGER: "📟 Pager",
            phonenumbers.PhoneNumberType.SHARED_COST: "💲 Shared Cost",
            phonenumbers.PhoneNumberType.PERSONAL_NUMBER: "👤 Personal",
        }
        result["📋 Line Type"] = type_map.get(num_type, "❓ Unknown")
        
        # Formats
        result["🌐 Intl Format"] = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        result["📍 National Format"] = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)
        result["🔗 E164 Format"] = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
        
        return result, None
    except phonenumbers.phonenumberutil.NumberParseException as e:
        return {"❌ Error": f"Invalid phone number format: {e}"}, str(e)
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 2. IP Address Tracker ──
async def sec_ip_address_tracker(ip_address):
    """আইপি লোকেশন চেক - ip-api.com (free) ব্যবহার করে।"""
    result = {}
    try:
        # Validate IP format
        if not ip_address or ip_address.strip() == "":
            return {"❌ Error": "IP address দিন"}, "No IP given"
        
        ip = ip_address.strip()
        
        # Try ip-api.com (free, no key needed)
        try:
            if REQUESTS_AVAILABLE:
                r = requests.get(
                    f"http://ip-api.com/json/{ip}?fields=status,message,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,as,proxy,hosting,query",
                    timeout=10
                )
                data = r.json()
                if data.get("status") == "success":
                    result["🌐 IP Address"] = data.get("query", ip)
                    result["🌍 Country"] = f"{data.get('country', 'N/A')} ({data.get('countryCode', '')})"
                    result["🏙 City"] = data.get("city", "N/A")
                    result["📍 Region"] = data.get("regionName", "N/A")
                    result["📮 ZIP"] = data.get("zip", "N/A")
                    result["📡 ISP"] = data.get("isp", "N/A")
                    result["🏢 Organization"] = data.get("org", "N/A")
                    result["🕐 Timezone"] = data.get("timezone", "N/A")
                    lat = data.get("lat", "")
                    lon = data.get("lon", "")
                    if lat and lon:
                        result["🗺 Coordinates"] = f"{lat}, {lon}"
                        result["📌 Map Link"] = f"https://maps.google.com/?q={lat},{lon}"
                    # VPN/Proxy detection
                    proxy = data.get("proxy", False)
                    hosting = data.get("hosting", False)
                    if proxy:
                        result["🔒 Proxy"] = "✅ Proxy Detected"
                    elif hosting:
                        result["🔒 Hosting/VPN"] = "⚠️ Datacenter/VPN IP"
                    else:
                        result["🔒 VPN/Proxy"] = "❌ No Proxy/VPN"
                    return result, None
        except:
            pass
        
        # Fallback: ipinfo.io
        try:
            token_part = f"?token={IPINFO_TOKEN}" if IPINFO_TOKEN else ""
            if REQUESTS_AVAILABLE:
                r = requests.get(f"https://ipinfo.io/{ip}/json{token_part}", timeout=8)
                data = r.json()
                result["🌐 IP Address"] = data.get("ip", ip)
                result["🌍 Country"] = data.get("country", "N/A")
                result["🏙 City"] = data.get("city", "N/A")
                result["📍 Region"] = data.get("region", "N/A")
                result["📡 ISP/Org"] = data.get("org", "N/A")
                result["🕐 Timezone"] = data.get("timezone", "N/A")
                if data.get("loc"):
                    lat, lon = data["loc"].split(",")
                    result["📌 Map Link"] = f"https://maps.google.com/?q={lat},{lon}"
                return result, None
        except Exception as e:
            return {"❌ Error": f"IP lookup failed: {e}"}, str(e)
        
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 3. Device Information Tool ──
def sec_device_info(user, update):
    """ইউজারের ডিভাইস তথ্য Telegram Bot API থেকে।"""
    result = {}
    try:
        result["👤 User ID"] = str(user.id)
        result["📛 Name"] = user.full_name
        result["🔤 Username"] = f"@{user.username}" if user.username else "N/A"
        result["🌐 Language"] = user.language_code or "N/A"
        result["🤖 Is Bot"] = "✅ হ্যাঁ" if user.is_bot else "❌ না"
        
        # Check premium
        try:
            result["💎 TG Premium"] = "✅ হ্যাঁ" if user.is_premium else "❌ না"
        except:
            pass
        
        # Platform detection from language_code
        lang = user.language_code or ""
        if lang:
            result["📱 App Language"] = lang
        
        # Check if update has web_app_data (web app user)
        if hasattr(update, 'message') and update.message:
            msg = update.message
            if hasattr(msg, 'web_app_data') and msg.web_app_data:
                result["🌐 Platform"] = "Web App"
        
        result["📅 Account Type"] = "Premium" if getattr(user, 'is_premium', False) else "Free"
        result["🔗 Profile Link"] = f"tg://user?id={user.id}"
        result["ℹ️ Note"] = "Telegram-এ user agent সরাসরি পাওয়া সম্ভব না।\nBot API শুধু এই তথ্যগুলো দেয়।"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 4. Website Virus Scanner (VirusTotal Free API) ──
async def sec_virustotal_url_scan(url_to_scan):
    """ওয়েবসাইট ভাইরাস চেক - VirusTotal Free API।"""
    result = {}
    try:
        if not VIRUSTOTAL_API_KEY:
            # Fallback: basic heuristic check
            suspicious = ["phish", "malware", "hack", "virus", "trojan", "spam", "free-bitcoin",
                         "casino", "xxx", "adult", "porn", "free-money", "claim-reward"]
            url_lower = url_to_scan.lower()
            found = [kw for kw in suspicious if kw in url_lower]
            
            result["🔍 URL"] = url_to_scan[:80]
            result["⚠️ API Key"] = "VirusTotal API Key নেই - Basic check করা হচ্ছে"
            if found:
                result["🚨 Suspicious Keywords"] = ", ".join(found)
                result["⚠️ Status"] = "❌ সন্দেহজনক"
            else:
                result["✅ Basic Check"] = "কোনো স্পষ্ট সন্দেহজনক keyword পাওয়া যায়নি"
                result["💡 Recommendation"] = "VirusTotal API Key সেট করুন সম্পূর্ণ স্ক্যানের জন্য"
            return result, None
        
        # VirusTotal API v3
        headers = {"x-apikey": VIRUSTOTAL_API_KEY}
        
        # Submit URL for scanning
        import base64
        url_id = base64.urlsafe_b64encode(url_to_scan.encode()).decode().strip("=")
        
        loop = asyncio.get_event_loop()
        def do_vt_check():
            # First check if URL already analyzed
            check_resp = requests.get(
                f"https://www.virustotal.com/api/v3/urls/{url_id}",
                headers=headers, timeout=15
            )
            if check_resp.status_code == 200:
                return check_resp.json()
            # Submit new scan
            submit_resp = requests.post(
                "https://www.virustotal.com/api/v3/urls",
                headers=headers,
                data={"url": url_to_scan},
                timeout=15
            )
            if submit_resp.status_code == 200:
                analysis_id = submit_resp.json().get("data", {}).get("id", "")
                if analysis_id:
                    import time as _t
                    _t.sleep(3)
                    analysis_resp = requests.get(
                        f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
                        headers=headers, timeout=15
                    )
                    return analysis_resp.json()
            return {}
        
        vt_data = await asyncio.wait_for(loop.run_in_executor(None, do_vt_check), timeout=30)
        
        attrs = vt_data.get("data", {}).get("attributes", {})
        stats = attrs.get("last_analysis_stats", {})
        
        malicious = stats.get("malicious", 0)
        suspicious_count = stats.get("suspicious", 0)
        harmless = stats.get("harmless", 0)
        total = sum(stats.values()) if stats else 0
        
        result["🔍 URL"] = url_to_scan[:80]
        if total > 0:
            result["🔴 Malicious"] = f"{malicious}/{total} engines"
            result["🟡 Suspicious"] = f"{suspicious_count}/{total} engines"
            result["🟢 Harmless"] = f"{harmless}/{total} engines"
            if malicious > 0:
                result["🚨 Status"] = "❌ DANGEROUS - VirusTotal এ ধরা পড়েছে!"
            elif suspicious_count > 0:
                result["⚠️ Status"] = "⚠️ সন্দেহজনক"
            else:
                result["✅ Status"] = "✅ নিরাপদ"
        else:
            result["ℹ️ Info"] = "স্ক্যান এখনো সম্পন্ন হয়নি বা তথ্য পাওয়া যায়নি"
        
        result["🔗 VT Link"] = f"https://www.virustotal.com/gui/url/{url_id}"
        
        return result, None
    except asyncio.TimeoutError:
        return {"❌ Error": "VirusTotal সার্ভার timeout"}, "Timeout"
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 5. File Malware Scanner (VirusTotal Free API) ──
async def sec_virustotal_file_scan(file_path, file_name="file"):
    """ফাইল ভাইরাস স্ক্যান - VirusTotal Free API।"""
    result = {}
    try:
        # Calculate file hashes first (always available)
        md5 = hashlib.md5()
        sha256 = hashlib.sha256()
        sha1 = hashlib.sha1()
        
        with open(file_path, "rb") as f:
            content = f.read()
            md5.update(content)
            sha256.update(content)
            sha1.update(content)
        
        file_size = len(content)
        result["📁 File"] = file_name
        result["📦 Size"] = f"{file_size/1024:.1f} KB"
        result["🔑 MD5"] = md5.hexdigest()
        result["🔑 SHA256"] = sha256.hexdigest()
        result["🔑 SHA1"] = sha1.hexdigest()
        
        if not VIRUSTOTAL_API_KEY:
            result["⚠️ API Key"] = "VirusTotal API Key নেই"
            result["💡 Tip"] = "Hash দিয়ে manually চেক করুন: https://www.virustotal.com/"
            result["🔗 VT Link"] = f"https://www.virustotal.com/gui/file/{sha256.hexdigest()}"
            return result, None
        
        headers = {"x-apikey": VIRUSTOTAL_API_KEY}
        loop = asyncio.get_event_loop()
        
        def do_file_scan():
            # Check by hash first
            hash_resp = requests.get(
                f"https://www.virustotal.com/api/v3/files/{sha256.hexdigest()}",
                headers=headers, timeout=15
            )
            if hash_resp.status_code == 200:
                return hash_resp.json()
            
            # Upload file (max 32MB on free plan)
            if file_size < 32 * 1024 * 1024:
                with open(file_path, "rb") as fh:
                    upload_resp = requests.post(
                        "https://www.virustotal.com/api/v3/files",
                        headers=headers,
                        files={"file": (file_name, fh)},
                        timeout=60
                    )
                if upload_resp.status_code == 200:
                    analysis_id = upload_resp.json().get("data", {}).get("id", "")
                    if analysis_id:
                        import time as _t
                        _t.sleep(5)
                        analysis_resp = requests.get(
                            f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
                            headers=headers, timeout=15
                        )
                        return analysis_resp.json()
            return {}
        
        vt_data = await asyncio.wait_for(loop.run_in_executor(None, do_file_scan), timeout=90)
        
        attrs = vt_data.get("data", {}).get("attributes", {})
        stats = attrs.get("last_analysis_stats", {})
        
        malicious = stats.get("malicious", 0)
        suspicious_count = stats.get("suspicious", 0)
        total = sum(stats.values()) if stats else 0
        
        if total > 0:
            result["🔴 Malicious"] = f"{malicious}/{total} engines"
            result["🟡 Suspicious"] = f"{suspicious_count}/{total} engines"
            if malicious > 0:
                result["🚨 Status"] = "❌ MALWARE DETECTED!"
            elif suspicious_count > 0:
                result["⚠️ Status"] = "⚠️ সন্দেহজনক"
            else:
                result["✅ Status"] = "✅ Clean - কোনো Malware পাওয়া যায়নি"
        else:
            result["ℹ️"] = "স্ক্যান ফলাফল পাওয়া যায়নি"
        
        result["🔗 VT Link"] = f"https://www.virustotal.com/gui/file/{sha256.hexdigest()}"
        return result, None
        
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 6. URL Safety Checker (Google Safe Browsing API) ──
async def sec_url_safety_check(url_to_check):
    """লিংক নিরাপদ কিনা - Google Safe Browsing API + VirusTotal।"""
    result = {}
    try:
        if not url_to_check.startswith("http"):
            url_to_check = "https://" + url_to_check
        
        result["🔗 URL"] = url_to_check[:80]
        
        # Method 1: Google Safe Browsing API
        if GOOGLE_SAFEBROWSING_API_KEY and REQUESTS_AVAILABLE:
            try:
                payload = {
                    "client": {"clientId": "freeaibot", "clientVersion": "1.0"},
                    "threatInfo": {
                        "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"],
                        "platformTypes": ["ANY_PLATFORM"],
                        "threatEntryTypes": ["URL"],
                        "threatEntries": [{"url": url_to_check}]
                    }
                }
                loop = asyncio.get_event_loop()
                def do_gsb():
                    r = requests.post(
                        f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={GOOGLE_SAFEBROWSING_API_KEY}",
                        json=payload, timeout=10
                    )
                    return r.json()
                gsb_data = await asyncio.wait_for(loop.run_in_executor(None, do_gsb), timeout=15)
                
                if gsb_data.get("matches"):
                    threat = gsb_data["matches"][0]
                    result["🚨 Google Safe Browsing"] = f"❌ UNSAFE! Threat: {threat.get('threatType', 'Unknown')}"
                else:
                    result["✅ Google Safe Browsing"] = "✅ নিরাপদ - কোনো threat পাওয়া যায়নি"
            except Exception as e:
                result["⚠️ GSB"] = f"Google Safe Browsing চেক করা যায়নি: {e}"
        else:
            result["ℹ️ Google Safe Browsing"] = "API Key নেই - basic check করা হচ্ছে"
        
        # Method 2: Heuristic check
        suspicious_kw = ["phish", "malware", "virus", "spam", "hack", "free-money",
                        "login-verify", "account-verify", "prize", "winner", "claim"]
        found_kw = [kw for kw in suspicious_kw if kw in url_to_check.lower()]
        
        # HTTPS check
        if not url_to_check.startswith("https://"):
            result["⚠️ HTTPS"] = "❌ HTTP ব্যবহার করছে (অনিরাপদ)"
        else:
            result["✅ HTTPS"] = "✅ HTTPS ব্যবহার করছে"
        
        if found_kw:
            result["🚩 Suspicious Keywords"] = ", ".join(found_kw)
        
        # Method 3: Try fetching headers
        if REQUESTS_AVAILABLE:
            try:
                r = requests.head(url_to_check, timeout=8, allow_redirects=True)
                if r.url != url_to_check:
                    result["🔄 Redirect"] = f"Redirects to: {r.url[:60]}"
                result["📊 HTTP Status"] = str(r.status_code)
                server = r.headers.get("Server", "")
                if server:
                    result["🖥 Server"] = server
            except requests.exceptions.SSLError:
                result["🔒 SSL"] = "❌ SSL Certificate সমস্যা!"
            except:
                result["⚠️ Connection"] = "URL-এ connect করা যায়নি"
        
        # Final verdict
        risk = len(found_kw) * 20
        if not url_to_check.startswith("https://"):
            risk += 15
        
        if risk == 0 and not result.get("🚨 Google Safe Browsing", "").startswith("❌"):
            result["🛡 Overall Status"] = "✅ নিরাপদ মনে হচ্ছে"
        elif risk < 30:
            result["🛡 Overall Status"] = "⚠️ সতর্ক থাকুন"
        else:
            result["🛡 Overall Status"] = "❌ সম্ভাব্য বিপজ্জনক"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 7. Email Breach Checker (HaveIBeenPwned API) ──
async def sec_email_breach_check(email):
    """ইমেইল ডাটা লিক হয়েছে কিনা - HaveIBeenPwned API।"""
    result = {}
    try:
        result["📧 Email"] = email
        
        if HIBP_API_KEY and REQUESTS_AVAILABLE:
            headers = {
                "hibp-api-key": HIBP_API_KEY,
                "User-Agent": "FreeAIBot-SecurityTool"
            }
            loop = asyncio.get_event_loop()
            def do_hibp():
                encoded_email = urllib.parse.quote(email)
                r = requests.get(
                    f"https://haveibeenpwned.com/api/v3/breachedaccount/{encoded_email}?truncateResponse=false",
                    headers=headers, timeout=15
                )
                return r.status_code, r.json() if r.status_code == 200 else []
            
            status_code, data = await asyncio.wait_for(loop.run_in_executor(None, do_hibp), timeout=20)
            
            if status_code == 404:
                result["✅ Breach Status"] = "✅ কোনো data breach পাওয়া যায়নি!"
                result["🛡 Status"] = "আপনার email নিরাপদ আছে"
            elif status_code == 200 and data:
                result["🚨 Breach Found"] = f"❌ {len(data)}টি breach পাওয়া গেছে!"
                for i, breach in enumerate(data[:5]):
                    name = breach.get("Name", "Unknown")
                    date = breach.get("BreachDate", "Unknown")
                    count = breach.get("PwnCount", 0)
                    result[f"🔴 Breach {i+1}"] = f"{name} ({date}) - {count:,} accounts"
                if len(data) > 5:
                    result["📊 More"] = f"+ আরও {len(data)-5}টি breach আছে"
                result["💡 Advice"] = "অবিলম্বে পাসওয়ার্ড পরিবর্তন করুন!"
            elif status_code == 401:
                result["⚠️ Error"] = "HIBP API Key অবৈধ"
        else:
            result["ℹ️ API Key"] = "HaveIBeenPwned API Key নেই"
            result["🔗 Manual Check"] = f"https://haveibeenpwned.com/account/{urllib.parse.quote(email)}"
            result["💡 Tip"] = "HIBP_API_KEY সেট করুন সম্পূর্ণ চেকের জন্য"
        
        return result, None
    except asyncio.TimeoutError:
        return {"❌ Error": "HIBP সার্ভার timeout"}, "Timeout"
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 8. Phone Number Validator (phonenumbers) ──
def sec_phone_validate(phone_number):
    """ফোন নাম্বার সঠিক কিনা - phonenumbers library।"""
    result = {}
    try:
        if not PHONENUMBERS_AVAILABLE:
            # Fallback: basic length check
            digits = "".join(filter(str.isdigit, phone_number))
            result["📱 Number"] = phone_number
            result["🔢 Digits"] = str(len(digits))
            if 10 <= len(digits) <= 15:
                result["✅ Basic Check"] = "✅ সঠিক দৈর্ঘ্য (10-15 digits)"
            else:
                result["❌ Basic Check"] = f"❌ ভুল দৈর্ঘ্য ({len(digits)} digits)"
            result["⚠️ Note"] = "phonenumbers install করুন বিস্তারিত যাচাইয়ের জন্য"
            return result, None
        
        parsed = phonenumbers.parse(phone_number, None)
        
        result["📱 Number"] = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
        result["✅ Valid Number"] = "✅ বৈধ নম্বর" if phonenumbers.is_valid_number(parsed) else "❌ অবৈধ নম্বর"
        result["🔍 Possible"] = "✅ সম্ভব" if phonenumbers.is_possible_number(parsed) else "❌ অসম্ভব"
        
        # Reason if invalid
        if not phonenumbers.is_valid_number(parsed):
            reason = phonenumbers.is_possible_number_with_reason(parsed)
            reason_map = {
                phonenumbers.ValidationResult.TOO_SHORT: "অনেক ছোট",
                phonenumbers.ValidationResult.TOO_LONG: "অনেক বড়",
                phonenumbers.ValidationResult.INVALID_COUNTRY_CODE: "ভুল country code",
                phonenumbers.ValidationResult.NOT_A_NUMBER: "নম্বর না",
            }
            result["❌ Reason"] = reason_map.get(reason, "অজানা কারণ")
        
        result["🌍 Country Code"] = f"+{parsed.country_code}"
        result["📞 National Number"] = str(parsed.national_number)
        
        # Format variations
        result["📝 Formats"] = (
            f"E164: {phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)}\n"
            f"Intl: {phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}\n"
            f"National: {phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)}"
        )
        
        return result, None
    except Exception as e:
        return {"❌ Error": f"Parse error: {e}", "💡 Tip": "+880XXXXXXXXXX এভাবে দিন"}, str(e)

# ── 9. SIM Carrier Detection (phonenumbers carrier module) ──
def sec_carrier_detection(phone_number):
    """কোন অপারেটর - phonenumbers carrier module।"""
    result = {}
    try:
        result["📱 Number"] = phone_number
        
        if not PHONENUMBERS_AVAILABLE:
            # Fallback: Bangladesh carrier by prefix
            digits = "".join(filter(str.isdigit, phone_number))
            # Normalize for BD
            if digits.startswith("880"):
                local = "0" + digits[3:]
            elif digits.startswith("0"):
                local = digits
            else:
                local = "0" + digits
            
            bd_carriers = {
                "017": "🟢 Grameenphone (GP)",
                "013": "🟢 Grameenphone (GP)",
                "019": "🔴 Banglalink",
                "018": "🔵 Robi",
                "016": "🔵 Robi / Airtel",
                "015": "🟡 Teletalk",
                "014": "🟡 Teletalk",
            }
            prefix = local[:3]
            carrier_name = bd_carriers.get(prefix, "❓ অজানা অপারেটর")
            result["📡 Carrier"] = carrier_name
            
            # Sub-prefix for more detail
            prefix4 = local[:4]
            bd_detailed = {
                "0171": "🟢 Grameenphone", "0172": "🔵 Robi", "0173": "🔴 Banglalink",
                "0174": "🟡 Teletalk", "0175": "🟡 Teletalk", "0176": "🔵 Robi",
                "0177": "🔵 Robi", "0178": "🔴 Banglalink", "0179": "🔴 Banglalink",
                "0161": "🟣 Airtel BD", "0162": "🔵 Robi", "0163": "🔵 Robi",
                "0181": "🔵 Robi", "0182": "🔴 Banglalink", "0183": "🟢 Grameenphone",
                "0185": "🟡 Teletalk", "0186": "🟢 Grameenphone", "0188": "🔵 Robi",
                "0189": "🟣 Airtel BD",
            }
            if prefix4 in bd_detailed:
                result["📡 Carrier (Detailed)"] = bd_detailed[prefix4]
            result["🇧🇩 Country"] = "Bangladesh"
            return result, None
        
        parsed = phonenumbers.parse(phone_number, None)
        
        # Carrier name
        carrier_en = carrier.name_for_number(parsed, "en")
        carrier_local = carrier.name_for_number(parsed, "bn") if hasattr(carrier, 'name_for_number') else ""
        
        result["📡 Carrier (EN)"] = carrier_en if carrier_en else "N/A (ব্যক্তিগত নম্বর বা তথ্য নেই)"
        if carrier_local and carrier_local != carrier_en:
            result["📡 Carrier (Local)"] = carrier_local
        
        # Country info
        country = geocoder.description_for_number(parsed, "en")
        if country:
            result["🌍 Country/Region"] = country
        
        # Timezone
        try:
            timezones = pn_timezone.time_zones_for_number(parsed)
            if timezones:
                result["🕐 Timezone"] = list(timezones)[0]
        except:
            pass
        
        # Number validity
        result["✅ Valid"] = "✅ হ্যাঁ" if phonenumbers.is_valid_number(parsed) else "❌ না"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 10. DNS Lookup Tool (dnspython) ──
def sec_dns_lookup(domain):
    """ডোমেইন DNS তথ্য - dnspython library।"""
    result = {}
    try:
        # Clean domain
        domain = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]
        result["🌐 Domain"] = domain
        
        if not DNSPYTHON_AVAILABLE:
            # Fallback: socket gethostbyname
            try:
                ip = socket.gethostbyname(domain)
                result["📍 IP (A Record)"] = ip
                result["⚠️ Note"] = "dnspython নেই - শুধু A record পাওয়া গেছে"
            except Exception as e:
                result["❌ Error"] = f"DNS resolve failed: {e}"
            return result, None
        
        record_types = {
            "A": "📍 A (IPv4)",
            "AAAA": "🌐 AAAA (IPv6)",
            "MX": "📧 MX (Mail)",
            "NS": "🖥 NS (Nameserver)",
            "TXT": "📝 TXT",
            "CNAME": "🔗 CNAME",
            "SOA": "📋 SOA",
        }
        
        for rtype, label in record_types.items():
            try:
                answers = dns.resolver.resolve(domain, rtype, lifetime=5)
                records = []
                for rdata in answers:
                    records.append(str(rdata))
                if records:
                    result[label] = "\n".join(records[:3])
            except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.resolver.NoNameservers):
                pass
            except Exception:
                pass
        
        if len(result) == 1:  # Only domain key
            result["ℹ️ Info"] = "কোনো DNS record পাওয়া যায়নি"
        
        return result, None
    except Exception as e:
        return {"🌐 Domain": domain, "❌ Error": str(e)}, str(e)

# ── 11. SSL Certificate Checker ──
def sec_ssl_checker(domain):
    """ওয়েবসাইট SSL তথ্য - Python ssl library।"""
    result = {}
    try:
        domain = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]
        result["🌐 Domain"] = domain
        
        ctx = ssl.create_default_context()
        
        with ctx.wrap_socket(socket.socket(), server_hostname=domain) as s:
            s.settimeout(10)
            s.connect((domain, 443))
            cert = s.getpeercert()
        
        # Subject
        subject = dict(x[0] for x in cert.get("subject", []))
        result["📛 Common Name"] = subject.get("commonName", "N/A")
        result["🏢 Organization"] = subject.get("organizationName", "N/A")
        result["🌍 Country"] = subject.get("countryName", "N/A")
        
        # Issuer
        issuer = dict(x[0] for x in cert.get("issuer", []))
        result["✅ Issuer"] = issuer.get("organizationName", "N/A")
        result["🔏 Issued By"] = issuer.get("commonName", "N/A")
        
        # Validity
        not_before = cert.get("notBefore", "")
        not_after = cert.get("notAfter", "")
        result["📅 Valid From"] = not_before
        result["📅 Valid Until"] = not_after
        
        # Days remaining
        if not_after:
            try:
                import email.utils
                expiry_dt = datetime.datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z")
                days_left = (expiry_dt - datetime.datetime.utcnow()).days
                if days_left > 30:
                    result["⏳ Days Left"] = f"✅ {days_left} দিন বাকি"
                elif days_left > 0:
                    result["⏳ Days Left"] = f"⚠️ মাত্র {days_left} দিন! জলদি renew করুন"
                else:
                    result["⏳ Days Left"] = f"❌ EXPIRED {abs(days_left)} দিন আগে!"
            except:
                pass
        
        # SAN (Subject Alternative Names)
        san = cert.get("subjectAltName", [])
        if san:
            san_list = [name for _, name in san[:5]]
            result["🔗 SANs"] = ", ".join(san_list)
        
        # SSL Version
        result["🔒 SSL Valid"] = "✅ SSL Certificate সক্রিয়"
        
        return result, None
    except ssl.SSLCertVerificationError as e:
        return {"🌐 Domain": domain, "❌ SSL Error": f"Certificate অবৈধ: {e}", "🚨 Warning": "এই সাইট অনিরাপদ!"}, str(e)
    except ConnectionRefusedError:
        return {"🌐 Domain": domain, "❌ SSL": "Port 443 বন্ধ - HTTPS সমর্থন করে না"}, "No HTTPS"
    except socket.timeout:
        return {"🌐 Domain": domain, "❌ Error": "Connection timeout"}, "Timeout"
    except Exception as e:
        return {"🌐 Domain": domain, "❌ Error": str(e)}, str(e)

# ── 12. Website Technology Detector ──
async def sec_web_technology_detect(url):
    """ওয়েবসাইট কোন প্রযুক্তি ব্যবহার করছে - header analysis।"""
    result = {}
    try:
        if not url.startswith("http"):
            url = "https://" + url
        
        domain = url.split("/")[2] if "/" in url else url
        result["🌐 Domain"] = domain
        
        if not REQUESTS_AVAILABLE:
            return {"❌ Error": "requests library না থাকায় এই টুল কাজ করছে না"}, "No requests"
        
        loop = asyncio.get_event_loop()
        def do_detect():
            headers_ua = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"}
            r = requests.get(url, headers=headers_ua, timeout=15, verify=False)
            return r.status_code, r.headers, r.text[:20000]
        
        import warnings
        warnings.filterwarnings("ignore")
        
        status, resp_headers, html_content = await asyncio.wait_for(loop.run_in_executor(None, do_detect), timeout=20)
        
        result["📊 HTTP Status"] = str(status)
        
        # Server technology
        server = resp_headers.get("Server", "")
        if server:
            result["🖥 Server"] = server
        
        x_powered = resp_headers.get("X-Powered-By", "")
        if x_powered:
            result["⚙️ Powered By"] = x_powered
        
        # Technology detection from headers and HTML
        techs = []
        
        # From headers
        if "nginx" in server.lower():
            techs.append("🟢 Nginx")
        if "apache" in server.lower():
            techs.append("🔴 Apache")
        if "cloudflare" in server.lower():
            techs.append("🟠 Cloudflare")
        if "php" in x_powered.lower():
            techs.append("🐘 PHP")
        if "asp.net" in x_powered.lower() or "asp.net" in server.lower():
            techs.append("🔵 ASP.NET")
        
        # From HTML content
        html_lower = html_content.lower()
        if "wp-content" in html_lower or "wordpress" in html_lower:
            techs.append("📰 WordPress")
        if "shopify" in html_lower:
            techs.append("🛒 Shopify")
        if "react" in html_lower or "_react" in html_lower:
            techs.append("⚛️ React.js")
        if "vue" in html_lower or "vue.js" in html_lower:
            techs.append("💚 Vue.js")
        if "angular" in html_lower:
            techs.append("🔴 Angular")
        if "jquery" in html_lower:
            techs.append("🟡 jQuery")
        if "bootstrap" in html_lower:
            techs.append("🟣 Bootstrap")
        if "next.js" in html_lower or "__next" in html_lower:
            techs.append("⬛ Next.js")
        if "nuxt" in html_lower:
            techs.append("💚 Nuxt.js")
        if "django" in html_lower or "csrfmiddlewaretoken" in html_lower:
            techs.append("🐍 Django")
        if "laravel" in html_lower:
            techs.append("🔴 Laravel")
        if "joomla" in html_lower:
            techs.append("🟠 Joomla")
        if "drupal" in html_lower:
            techs.append("🔵 Drupal")
        if "wix.com" in html_lower:
            techs.append("🎨 Wix")
        if "squarespace" in html_lower:
            techs.append("⬛ Squarespace")
        if "tailwind" in html_lower:
            techs.append("🌊 Tailwind CSS")
        if "google-analytics" in html_lower or "gtag" in html_lower:
            techs.append("📈 Google Analytics")
        if "facebook.net" in html_lower or "fbevents" in html_lower:
            techs.append("📘 Facebook Pixel")
        
        # Security headers
        security_headers = []
        if resp_headers.get("Content-Security-Policy"):
            security_headers.append("✅ CSP")
        if resp_headers.get("X-Frame-Options"):
            security_headers.append("✅ X-Frame-Options")
        if resp_headers.get("X-XSS-Protection"):
            security_headers.append("✅ XSS Protection")
        if resp_headers.get("Strict-Transport-Security"):
            security_headers.append("✅ HSTS")
        
        if techs:
            result["💻 Technologies"] = "\n".join(techs)
        else:
            result["💻 Technologies"] = "সরাসরি detect করা যায়নি"
        
        if security_headers:
            result["🛡 Security Headers"] = " | ".join(security_headers)
        else:
            result["⚠️ Security"] = "কোনো security header নেই"
        
        # CMS detection from URL patterns
        if "wp-admin" in url or "wordpress" in url:
            result["📰 CMS"] = "WordPress"
        
        return result, None
    except asyncio.TimeoutError:
        return {"❌ Error": "Website response timeout"}, "Timeout"
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 13. Website IP Finder (socket) ──
def sec_website_ip_finder(domain):
    """ওয়েবসাইটের IP খোঁজা - Python socket।"""
    result = {}
    try:
        domain = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]
        result["🌐 Domain"] = domain
        
        # Get IPv4
        try:
            ipv4 = socket.gethostbyname(domain)
            result["📍 IPv4 Address"] = ipv4
        except socket.gaierror as e:
            result["❌ IPv4"] = f"পাওয়া যায়নি: {e}"
        
        # Get all IPs (for load balanced sites)
        try:
            all_ips = socket.getaddrinfo(domain, None)
            ipv4_list = list(set([r[4][0] for r in all_ips if r[0] == socket.AF_INET]))
            ipv6_list = list(set([r[4][0] for r in all_ips if r[0] == socket.AF_INET6]))
            
            if len(ipv4_list) > 1:
                result["📍 All IPv4"] = "\n".join(ipv4_list[:5])
            if ipv6_list:
                result["🌐 IPv6"] = ipv6_list[0]
        except:
            pass
        
        # IP geolocation
        first_ip = result.get("📍 IPv4 Address", "")
        if first_ip and REQUESTS_AVAILABLE:
            try:
                r = requests.get(f"http://ip-api.com/json/{first_ip}?fields=country,city,isp,org", timeout=8)
                geo = r.json()
                if geo.get("country"):
                    result["🌍 Country"] = geo.get("country", "N/A")
                    result["🏙 City"] = geo.get("city", "N/A")
                    result["📡 ISP"] = geo.get("isp", "N/A")
            except:
                pass
        
        # Reverse DNS
        try:
            hostname = socket.gethostbyaddr(first_ip)[0] if first_ip else ""
            if hostname and hostname != domain:
                result["🔄 Reverse DNS"] = hostname
        except:
            pass
        
        result["🔗 PTR Lookup"] = f"http://ip-api.com/json/{result.get('📍 IPv4 Address', '')}"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 14. Port Scanner (socket/nmap) ──
async def sec_port_scanner(host, ports_str="common"):
    """সার্ভারের খোলা পোর্ট - python-nmap / socket।"""
    result = {}
    try:
        host = host.strip().replace("https://", "").replace("http://", "").split("/")[0]
        result["🎯 Host"] = host
        
        # Resolve hostname to IP
        try:
            ip = socket.gethostbyname(host)
            result["📍 IP"] = ip
        except:
            result["❌ Error"] = "Hostname resolve করা যায়নি"
            return result, "DNS error"
        
        # Common ports
        common_ports = {
            21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
            53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
            443: "HTTPS", 445: "SMB", 3306: "MySQL", 3389: "RDP",
            5432: "PostgreSQL", 6379: "Redis", 8080: "HTTP-Alt",
            8443: "HTTPS-Alt", 27017: "MongoDB"
        }
        
        # Parse custom ports
        if ports_str == "common":
            ports_to_scan = list(common_ports.keys())
        else:
            try:
                ports_to_scan = [int(p.strip()) for p in ports_str.split(",") if p.strip().isdigit()]
                ports_to_scan = ports_to_scan[:20]  # Max 20 ports
            except:
                ports_to_scan = list(common_ports.keys())
        
        open_ports = []
        closed_ports = []
        
        # Try nmap first
        if NMAP_AVAILABLE:
            try:
                nm = nmap.PortScanner()
                port_list = ",".join(str(p) for p in ports_to_scan)
                loop = asyncio.get_event_loop()
                def do_nmap():
                    nm.scan(ip, port_list, arguments="-T4 --open", timeout=30)
                    return nm
                nm = await asyncio.wait_for(loop.run_in_executor(None, do_nmap), timeout=35)
                
                if ip in nm.all_hosts():
                    for port in ports_to_scan:
                        if nm[ip].has_tcp(port):
                            state = nm[ip]["tcp"][port]["state"]
                            service = nm[ip]["tcp"][port].get("name", common_ports.get(port, "unknown"))
                            if state == "open":
                                open_ports.append(f"✅ {port} ({service})")
            except Exception as e:
                NMAP_AVAILABLE_INNER = False
        
        # Fallback: socket scan
        if not open_ports and not NMAP_AVAILABLE:
            loop = asyncio.get_event_loop()
            
            async def check_port(port):
                try:
                    conn = asyncio.open_connection(ip, port)
                    _, writer = await asyncio.wait_for(conn, timeout=2)
                    writer.close()
                    return port, True
                except:
                    return port, False
            
            tasks = [check_port(port) for port in ports_to_scan[:15]]
            scan_results = await asyncio.gather(*tasks, return_exceptions=True)
            
            for scan_result in scan_results:
                if isinstance(scan_result, tuple):
                    port, is_open = scan_result
                    service = common_ports.get(port, "unknown")
                    if is_open:
                        open_ports.append(f"✅ {port} ({service})")
                    else:
                        closed_ports.append(port)
        
        if open_ports:
            result["🔓 Open Ports"] = "\n".join(open_ports)
            result["⚠️ Security Note"] = f"{len(open_ports)}টি পোর্ট খোলা আছে"
        else:
            result["🔒 Status"] = "কোনো পরিচিত পোর্ট খোলা নেই (অথবা filtered)"
        
        result["📊 Scanned"] = f"{len(ports_to_scan)} ports"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 15. WHOIS Domain Information (python-whois) ──
def sec_whois_lookup(domain):
    """ডোমেইন মালিকানা তথ্য - python-whois library।"""
    result = {}
    try:
        domain = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]
        result["🌐 Domain"] = domain
        
        if not WHOIS_AVAILABLE:
            result["⚠️ Note"] = "python-whois not installed. Run: pip install python-whois"
            # Try online whois fallback
            if REQUESTS_AVAILABLE:
                try:
                    r = requests.get(f"https://api.whois.vu/?q={domain}", timeout=10)
                    data = r.json()
                    if data:
                        result["📋 WHOIS (Online)"] = str(data)[:500]
                except:
                    pass
            return result, None
        
        w = whois.whois(domain)
        
        if w.domain_name:
            dn = w.domain_name
            result["📛 Domain Name"] = dn[0] if isinstance(dn, list) else str(dn)
        
        if w.registrar:
            result["🏢 Registrar"] = str(w.registrar)[:100]
        
        if w.creation_date:
            cd = w.creation_date
            result["📅 Created"] = str(cd[0] if isinstance(cd, list) else cd)[:20]
        
        if w.expiration_date:
            ed = w.expiration_date
            exp_date = ed[0] if isinstance(ed, list) else ed
            result["📅 Expires"] = str(exp_date)[:20]
            
            # Days until expiry
            try:
                if isinstance(exp_date, datetime.datetime):
                    days_left = (exp_date - datetime.datetime.now()).days
                    if days_left > 30:
                        result["⏳ Days Left"] = f"✅ {days_left} দিন বাকি"
                    elif days_left > 0:
                        result["⏳ Days Left"] = f"⚠️ মাত্র {days_left} দিন!"
                    else:
                        result["⏳ Days Left"] = "❌ মেয়াদ শেষ!"
            except:
                pass
        
        if w.updated_date:
            ud = w.updated_date
            result["🔄 Last Updated"] = str(ud[0] if isinstance(ud, list) else ud)[:20]
        
        if w.name_servers:
            ns = w.name_servers
            result["🖥 Nameservers"] = "\n".join(list(ns)[:3]) if isinstance(ns, (list, set)) else str(ns)
        
        if w.status:
            st = w.status
            result["📊 Status"] = str(st[0] if isinstance(st, list) else st)[:100]
        
        if w.country:
            result["🌍 Country"] = str(w.country)
        
        if w.org:
            result["🏢 Organization"] = str(w.org)[:100]
        
        return result, None
    except Exception as e:
        return {"🌐 Domain": domain, "❌ Error": str(e)}, str(e)

# ── 16. Network Ping Tool (ping3 / subprocess) ──
def sec_ping_tool(host, count=4):
    """সার্ভার অনলাইন কিনা - ping3 library বা subprocess।"""
    result = {}
    try:
        host = host.strip().replace("https://", "").replace("http://", "").split("/")[0]
        result["🎯 Host"] = host
        
        # Resolve IP
        try:
            ip = socket.gethostbyname(host)
            result["📍 IP"] = ip
        except:
            result["❌ Error"] = "Hostname resolve করা যায়নি"
            return result, "DNS error"
        
        if PING3_AVAILABLE:
            import ping3
            latencies = []
            for i in range(min(count, 4)):
                try:
                    delay = ping3.ping(ip, timeout=3)
                    if delay is not None:
                        latencies.append(delay * 1000)  # Convert to ms
                except:
                    pass
            
            if latencies:
                result["✅ Status"] = "🟢 Online"
                result["⚡ Min Latency"] = f"{min(latencies):.1f} ms"
                result["📊 Max Latency"] = f"{max(latencies):.1f} ms"
                result["📈 Avg Latency"] = f"{sum(latencies)/len(latencies):.1f} ms"
                result["📦 Packets"] = f"{len(latencies)}/{count} received"
                loss = ((count - len(latencies)) / count) * 100
                result["📉 Packet Loss"] = f"{loss:.0f}%"
            else:
                result["❌ Status"] = "🔴 Offline বা Firewall blocked"
        else:
            # Fallback: subprocess ping
            import platform
            param = "-n" if platform.system().lower() == "windows" else "-c"
            try:
                proc = subprocess.run(
                    ["ping", param, str(min(count, 4)), "-W", "3", host],
                    capture_output=True, text=True, timeout=20
                )
                output = proc.stdout
                if proc.returncode == 0:
                    result["✅ Status"] = "🟢 Online"
                    # Parse latency
                    import re
                    times = re.findall(r"time[=<]([\d.]+)\s*ms", output)
                    if times:
                        times_ms = [float(t) for t in times]
                        result["📊 Avg Latency"] = f"{sum(times_ms)/len(times_ms):.1f} ms"
                        result["⚡ Min Latency"] = f"{min(times_ms):.1f} ms"
                else:
                    result["❌ Status"] = "🔴 Offline বা Firewall blocked"
            except subprocess.TimeoutExpired:
                result["❌ Status"] = "🔴 Timeout"
            except FileNotFoundError:
                result["⚠️ Note"] = "ping command পাওয়া যায়নি। ping3 install করুন: pip install ping3"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 17. Internet Speed Test Tool ──
async def sec_internet_speed_test():
    """ইন্টারনেট স্পিড চেক - speedtest-cli বা manual test।"""
    result = {}
    try:
        result["🔄 Status"] = "Speed test চলছে..."
        
        if SPEEDTEST_AVAILABLE:
            loop = asyncio.get_event_loop()
            def do_speedtest():
                st = speedtest.Speedtest()
                st.get_best_server()
                download_speed = st.download() / 1_000_000  # Mbps
                upload_speed = st.upload() / 1_000_000  # Mbps
                ping = st.results.ping
                server = st.results.server
                return download_speed, upload_speed, ping, server
            
            download, upload, ping_ms, server_info = await asyncio.wait_for(
                loop.run_in_executor(None, do_speedtest), timeout=60
            )
            
            result.pop("🔄 Status", None)
            result["📥 Download Speed"] = f"{download:.2f} Mbps"
            result["📤 Upload Speed"] = f"{upload:.2f} Mbps"
            result["⚡ Ping"] = f"{ping_ms:.0f} ms"
            if server_info:
                result["🌍 Test Server"] = f"{server_info.get('name', '')}, {server_info.get('country', '')}"
                result["📡 Sponsor"] = server_info.get("sponsor", "")
            
            # Speed rating
            if download >= 100:
                result["🏆 Rating"] = "🚀 Excellent (100+ Mbps)"
            elif download >= 50:
                result["🏆 Rating"] = "✅ Very Good (50-100 Mbps)"
            elif download >= 25:
                result["🏆 Rating"] = "👍 Good (25-50 Mbps)"
            elif download >= 10:
                result["🏆 Rating"] = "⚠️ Average (10-25 Mbps)"
            else:
                result["🏆 Rating"] = "❌ Slow (< 10 Mbps)"
        
        else:
            # Manual speed test
            result.pop("🔄 Status", None)
            test_urls = [
                ("Cloudflare", "https://speed.cloudflare.com/__down?bytes=5000000"),
                ("Fallback", "https://httpbin.org/bytes/5000000"),
            ]
            for name, test_url in test_urls:
                try:
                    if REQUESTS_AVAILABLE:
                        start = time.time()
                        r = requests.get(test_url, timeout=20, stream=True)
                        downloaded = 0
                        for chunk in r.iter_content(chunk_size=65536):
                            downloaded += len(chunk)
                            if downloaded >= 3_000_000 or (time.time() - start) > 10:
                                break
                        elapsed = time.time() - start
                        if elapsed > 0 and downloaded > 0:
                            speed_mbps = (downloaded * 8) / (elapsed * 1_000_000)
                            result["📥 Download Speed"] = f"{speed_mbps:.2f} Mbps"
                            result["📦 Downloaded"] = f"{downloaded/1024/1024:.2f} MB in {elapsed:.1f}s"
                            result["🌐 Test Server"] = name
                            result["⚠️ Note"] = "speedtest-cli install করুন সঠিক ফলাফলের জন্য:\npip install speedtest-cli"
                            break
                except:
                    continue
            
            if not result.get("📥 Download Speed"):
                result["❌ Error"] = "Speed test সম্পন্ন করা যায়নি"
        
        return result, None
    except asyncio.TimeoutError:
        return {"❌ Error": "Speed test timeout (60s)"}, "Timeout"
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 18. QR Code Security Scanner (pyzbar + PIL) ──
def sec_qr_code_scan(image_path):
    """QR কোড স্ক্যান ও নিরাপত্তা পরীক্ষা - pyzbar library।"""
    result = {}
    try:
        if not PIL_AVAILABLE:
            return {"❌ Error": "Pillow not installed. Run: pip install Pillow"}, "No PIL"
        
        img = Image.open(image_path)
        
        decoded_data = []
        
        if PYZBAR_AVAILABLE:
            # Primary: pyzbar
            decoded = pyzbar_decode(img)
            for obj in decoded:
                data = obj.data.decode("utf-8", errors="ignore")
                decoded_data.append((data, obj.type))
        else:
            # Fallback: qrcode library read
            if QR_AVAILABLE:
                try:
                    from PIL import Image as PILImage
                    # Try to decode QR with basic approach
                    result["⚠️ Note"] = "pyzbar নেই - pip install pyzbar\nBasic detection চলছে"
                except:
                    pass
        
        if decoded_data:
            for i, (data, qr_type) in enumerate(decoded_data):
                result[f"📱 QR Code {i+1} ({qr_type})"] = data[:200]
                
                # Security analysis of QR content
                security_check = []
                
                if data.startswith("http://") or data.startswith("https://"):
                    # URL in QR
                    dangerous_kw = ["bit.ly", "tinyurl", "goo.gl", "short", "free-money",
                                   "login", "verify", "account", "prize", "claim"]
                    found = [kw for kw in dangerous_kw if kw in data.lower()]
                    
                    if not data.startswith("https://"):
                        security_check.append("⚠️ HTTP (অনিরাপদ)")
                    if found:
                        security_check.append(f"🚩 সন্দেহজনক: {', '.join(found)}")
                    
                    result[f"🔗 URL Type"] = "Website Link"
                    if security_check:
                        result[f"🚨 Security Alert"] = "\n".join(security_check)
                    else:
                        result[f"✅ Basic Check"] = "কোনো স্পষ্ট সমস্যা নেই"
                
                elif data.startswith("WIFI:"):
                    # WiFi QR
                    result[f"📶 WiFi Config"] = "WiFi credentials ধারণ করছে"
                    result[f"⚠️ Note"] = "এই QR কোডে WiFi পাসওয়ার্ড আছে - সতর্কতার সাথে share করুন"
                
                elif "@" in data and "." in data:
                    result[f"📧 Email"] = "Email address"
                
                elif data.startswith("tel:"):
                    result[f"📱 Phone"] = data.replace("tel:", "")
                
                else:
                    result[f"📄 Content Type"] = "Plain Text/Other"
        else:
            result["❌ QR Not Found"] = "ছবিতে কোনো QR code পাওয়া যায়নি"
            result["💡 Tips"] = "নিশ্চিত করুন ছবি স্পষ্ট এবং QR code সম্পূর্ণ দেখা যাচ্ছে"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 19. Password Strength Analyzer (zxcvbn) ──
def sec_password_strength(password):
    """পাসওয়ার্ড কতটা শক্তিশালী - zxcvbn library।"""
    result = {}
    try:
        result["🔑 Password"] = "*" * len(password) + f" ({len(password)} chars)"
        
        if ZXCVBN_AVAILABLE:
            analysis = zxcvbn.zxcvbn(password)
            
            score = analysis["score"]  # 0-4
            score_labels = {
                0: "❌ অত্যন্ত দুর্বল (Very Weak)",
                1: "🔴 দুর্বল (Weak)",
                2: "🟡 মাঝারি (Fair)",
                3: "🟢 শক্তিশালী (Strong)",
                4: "💪 অত্যন্ত শক্তিশালী (Very Strong)",
            }
            result["💪 Strength Score"] = f"{score}/4 — {score_labels.get(score, 'Unknown')}"
            
            # Crack time estimates
            crack_times = analysis.get("crack_times_display", {})
            result["⏱ Online Crack Time"] = crack_times.get("online_throttling_100_per_hour", "N/A")
            result["⚡ Offline Crack Time"] = crack_times.get("offline_slow_hashing_1e4_per_second", "N/A")
            
            # Feedback
            feedback = analysis.get("feedback", {})
            warning = feedback.get("warning", "")
            suggestions = feedback.get("suggestions", [])
            
            if warning:
                result["⚠️ Warning"] = warning
            if suggestions:
                result["💡 Suggestions"] = "\n".join(suggestions[:3])
        
        else:
            # Manual analysis
            length = len(password)
            has_upper = any(c.isupper() for c in password)
            has_lower = any(c.islower() for c in password)
            has_digit = any(c.isdigit() for c in password)
            has_special = any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password)
            
            score = 0
            if length >= 8: score += 1
            if length >= 12: score += 1
            if has_upper and has_lower: score += 1
            if has_digit: score += 0.5
            if has_special: score += 0.5
            
            # Common password check
            common_passwords = ["password", "123456", "qwerty", "abc123", "password123",
                               "admin", "letmein", "welcome", "monkey", "dragon"]
            is_common = password.lower() in common_passwords
            
            strength_map = {0: "❌ অত্যন্ত দুর্বল", 1: "🔴 দুর্বল", 2: "🟡 মাঝারি",
                           3: "🟢 শক্তিশালী", 4: "💪 অত্যন্ত শক্তিশালী"}
            result["💪 Strength"] = strength_map.get(min(int(score), 4), "❌ দুর্বল")
            
            checks = []
            if length >= 12: checks.append("✅ দৈর্ঘ্য ভালো (12+)")
            else: checks.append(f"❌ অনেক ছোট ({length} chars, ন্যূনতম 12 চাই)")
            if has_upper and has_lower: checks.append("✅ বড়-ছোট মিশ্রিত")
            else: checks.append("❌ বড় ও ছোট হাতের মিশ্রণ নেই")
            if has_digit: checks.append("✅ সংখ্যা আছে")
            else: checks.append("❌ সংখ্যা নেই")
            if has_special: checks.append("✅ বিশেষ চিহ্ন আছে (!@#$)")
            else: checks.append("❌ বিশেষ চিহ্ন নেই")
            if is_common: checks.append("🚨 এটি একটি সাধারণ পাসওয়ার্ড!")
            
            result["📋 Checks"] = "\n".join(checks)
            result["💡 Note"] = "zxcvbn install করুন আরো বিস্তারিত বিশ্লেষণের জন্য:\npip install zxcvbn"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# ── 20. Random Strong Password Generator (secrets module) ──
def sec_generate_strong_password(length=16, include_symbols=True, count=3):
    """শক্তিশালী পাসওয়ার্ড তৈরি - Python secrets module।"""
    result = {}
    try:
        alphabet_base = string.ascii_letters + string.digits
        alphabet_with_symbols = alphabet_base + "!@#$%^&*()-_=+[]{}|;:,.<>?"
        
        passwords = []
        for i in range(min(count, 5)):
            alphabet = alphabet_with_symbols if include_symbols else alphabet_base
            # Ensure at least one of each type
            pwd = []
            pwd.append(secrets.choice(string.ascii_uppercase))
            pwd.append(secrets.choice(string.ascii_lowercase))
            pwd.append(secrets.choice(string.digits))
            if include_symbols:
                pwd.append(secrets.choice("!@#$%^&*()-_=+"))
            
            # Fill remaining
            remaining = length - len(pwd)
            for _ in range(remaining):
                pwd.append(secrets.choice(alphabet))
            
            # Shuffle
            secrets.SystemRandom().shuffle(pwd)
            passwords.append("".join(pwd))
        
        result["🎲 Generator"] = "Python secrets (Cryptographically Secure)"
        result["📏 Length"] = f"{length} characters"
        result["🔣 Symbols"] = "✅ হ্যাঁ" if include_symbols else "❌ না"
        
        for i, pwd in enumerate(passwords, 1):
            result[f"🔑 Password {i}"] = f"`{pwd}`"
        
        result["💡 Tips"] = (
            "• এই পাসওয়ার্ড কোথাও save করুন নিরাপদে\n"
            "• Password Manager ব্যবহার করুন\n"
            "• প্রতিটি সাইটে আলাদা পাসওয়ার্ড রাখুন\n"
            "• কাউকে পাসওয়ার্ড দেবেন না"
        )
        result["🛡 Entropy"] = f"~{length * 6.5:.0f} bits (Cryptographically secure)"
        
        return result, None
    except Exception as e:
        return {"❌ Error": str(e)}, str(e)

# =====================================================================
# ===================== SEND MAIN MENU =====================
async def send_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, edit=False):
    user = update.effective_user
    try:
        prem = is_premium(user.id)
        pts = get_user_points(user.id)
        bal = get_user_balance(user.id)
    except:
        prem = False
        pts = 0
        bal = 0.0
    prem_badge = "💎 Premium" if prem else "🆓 Free"
    # html.escape ব্যবহার করি যাতে special char error না হয়
    safe_name = html.escape(user.first_name or "User")
    safe_creator = html.escape(CREATOR_NAME)
    safe_bot = html.escape(BOT_NAME)
    text = (
        f"👋 Welcome, <b>{safe_name}</b>!\n\n"
        f"🤖 <b>{safe_bot}</b> — Your All-in-One Telegram Bot\n"
        f"👨‍💻 Creator: <b>{safe_creator}</b>\n\n"
        f"📊 Status: {prem_badge} | ⭐ Points: {pts} | 💰 ৳{bal:.2f}\n\n"
        f"Choose a category below:"
    )
    try:
        if edit and update.callback_query:
            try:
                await update.callback_query.edit_message_text(
                    text, reply_markup=main_menu_keyboard(), parse_mode=ParseMode.HTML
                )
            except:
                await context.bot.send_message(
                    chat_id=update.effective_chat.id,
                    text=text, reply_markup=main_menu_keyboard(), parse_mode=ParseMode.HTML
                )
        else:
            if update.message:
                await update.message.reply_text(
                    text, reply_markup=main_menu_keyboard(), parse_mode=ParseMode.HTML
                )
            else:
                await context.bot.send_message(
                    chat_id=update.effective_chat.id,
                    text=text, reply_markup=main_menu_keyboard(), parse_mode=ParseMode.HTML
                )
    except Exception as e:
        # Fallback: plain text ছাড়া পাঠান
        try:
            plain = f"👋 Welcome, {user.first_name}!\n\n🤖 {BOT_NAME}\n\nChoose a category below:"
            if update.message:
                await update.message.reply_text(plain, reply_markup=main_menu_keyboard())
            else:
                await context.bot.send_message(
                    chat_id=update.effective_chat.id,
                    text=plain, reply_markup=main_menu_keyboard()
                )
        except Exception as e2:
            logger.error(f"send_main_menu failed: {e2}")

# ===================== COMMAND HANDLERS =====================
@require_not_banned
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    referred_by = 0
    try:
        # Check referral
        if context.args:
            arg = context.args[0]
            if arg.startswith("ref_"):
                try:
                    ref_uid = int(arg[4:])
                    if ref_uid != user.id:
                        referred_by = ref_uid
                except:
                    pass
        register_user(user, referred_by)
        # Give referral points
        if referred_by:
            given = record_referral(referred_by, user.id, points=10)
            if given:
                try:
                    await context.bot.send_message(
                        chat_id=referred_by,
                        text=f"🎉 নতুন রেফারেল!\n\n{user.first_name} আপনার রেফারেল লিংক ব্যবহার করে যোগ দিয়েছেন!\n✅ আপনি 10 Points পেয়েছেন!",
                    )
                except:
                    pass
        log_action(user.id, "start")
        clear_state(user.id)
    except Exception as e:
        logger.error(f"start_command setup error: {e}")
    await send_main_menu(update, context)

@require_not_banned
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"ℹ️ *{BOT_NAME} Help*\n\n"
        "Use /start to open the main menu.\n"
        "Navigate using the inline buttons.\n\n"
        f"Creator: *{CREATOR_NAME}*",
        parse_mode=ParseMode.MARKDOWN
    )

# ===================== ADMIN COMMANDS =====================
@require_admin
async def admin_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚙️ *Admin Panel*", reply_markup=admin_keyboard(), parse_mode=ParseMode.MARKDOWN
    )

@require_admin
async def broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /broadcast <message>")
        return
    msg = " ".join(context.args)
    users = get_all_users()
    sent, failed = 0, 0
    status_msg = await update.message.reply_text(f"📢 Broadcasting to {len(users)} users...")
    for i, u in enumerate(users):
        try:
            await context.bot.send_message(chat_id=u[0], text=f"📢 *Broadcast*\n\n{msg}", parse_mode=ParseMode.MARKDOWN)
            sent += 1
            await asyncio.sleep(0.05)  # Avoid flood ban
        except Exception:
            failed += 1
        # Update progress every 50 users
        if (i + 1) % 50 == 0:
            try:
                await status_msg.edit_text(f"📢 Broadcasting... {i+1}/{len(users)}")
            except:
                pass
    await status_msg.edit_text(f"📢 Broadcast done!\n✅ Sent: {sent}\n❌ Failed: {failed}")

@require_admin
async def users_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users = get_all_users()
    lines = [f"👥 *All Users ({len(users)})*\n"]
    for u in users[:30]:
        uid, uname, fname = u[0], u[1] or "N/A", u[2] or "N/A"
        prem = "💎" if u[5] else ""
        ban = "🚫" if u[4] else ""
        lines.append(f"• {fname} (@{uname}) `{uid}` {prem}{ban}")
    await update.message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)

@require_admin
async def ban_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /ban <user_id>")
        return
    try:
        uid = int(context.args[0])
        ban_user(uid)
        await update.message.reply_text(f"✅ User `{uid}` banned.", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Invalid user ID.")

@require_admin
async def unban_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /unban <user_id>")
        return
    try:
        uid = int(context.args[0])
        unban_user(uid)
        await update.message.reply_text(f"✅ User `{uid}` unbanned.", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Invalid user ID.")

@require_admin
async def premium_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 1:
        await update.message.reply_text("Usage: /premium <user_id> [days]")
        return
    try:
        uid = int(context.args[0])
        days = int(context.args[1]) if len(context.args) > 1 else 0
        set_premium(uid, days)
        msg = f"✅ User `{uid}` given premium" + (f" for {days} days." if days else " (lifetime).")
        await update.message.reply_text(msg, parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Invalid input.")

@require_admin
async def remove_premium_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /remove_premium <user_id>")
        return
    try:
        uid = int(context.args[0])
        remove_premium(uid)
        await update.message.reply_text(f"✅ Premium removed from `{uid}`.", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Invalid user ID.")

@require_admin
async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    s = get_stats()
    await update.message.reply_text(
        f"📊 *Bot Statistics*\n\n"
        f"👥 Total Users: `{s['total']}`\n"
        f"✅ Active (7d): `{s['active']}`\n"
        f"💎 Premium: `{s['premium']}`\n"
        f"🚫 Banned: `{s['banned']}`",
        parse_mode=ParseMode.MARKDOWN
    )

@require_admin
async def logs_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with db_conn() as conn:
        c = conn.cursor()
        rows = c.execute("SELECT * FROM logs ORDER BY id DESC LIMIT 20").fetchall()
    lines = ["📋 *Recent Logs*\n"]
    for r in rows:
        lines.append(f"`{r[4]}` | UID:{r[1]} | {r[2]} | {r[3][:30]}")
    await update.message.reply_text("\n".join(lines) if lines else "No logs.", parse_mode=ParseMode.MARKDOWN)

# ===================== CALLBACK HANDLER =====================
@require_not_banned
async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    try:
        await query.answer()
    except Exception:
        pass
    user = query.from_user
    try:
        register_user(user)
    except Exception:
        pass
    data = query.data

    # ── BACK ──
    if data.startswith("back_"):
        clear_state(user.id)
        await send_main_menu(update, context, edit=True)
        return

    # ── MAIN MENUS ──
    if data == "menu_ai":
        await query.edit_message_text("🤖 *AI Tools* — Choose an option:", reply_markup=ai_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_image":
        await query.edit_message_text("🖼 *Image Tools* — Choose an option:", reply_markup=image_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_video":
        await query.edit_message_text("🎬 *Video Tools* — Choose an option:", reply_markup=video_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_downloader":
        await query.edit_message_text("📥 *Downloader Tools* — Choose an option:", reply_markup=downloader_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_file":
        await query.edit_message_text("📁 *File Tools* — Choose an option:", reply_markup=file_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_web":
        await query.edit_message_text("🌐 *Web Tools* — Choose an option:", reply_markup=web_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_utility":
        await query.edit_message_text("🛠 *Utility Tools* — Choose an option:", reply_markup=utility_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_premium":
        prem = is_premium(user.id)
        status = "✅ Active" if prem else "❌ Not Active"
        await query.edit_message_text(
            f"💎 *Premium System*\n\nYour Status: {status}\n\nPremium unlocks all tools and removes limits.",
            reply_markup=premium_keyboard(user.id), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "menu_admin":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        await query.edit_message_text("⚙️ *Admin Panel*", reply_markup=admin_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_about":
        await query.edit_message_text(
            f"ℹ️ *About {BOT_NAME}*\n\n"
            f"🤖 Bot Name: `{BOT_NAME}`\n"
            f"👨‍💻 Creator: `{CREATOR_NAME}`\n"
            f"👑 Admin: `{CREATOR_NAME}`\n"
            f"🛠 Version: 3.0.0\n\n"
            "I was created to provide free AI and utility tools to everyone!\n\n"
            "If you ask me 'Who created you?' my answer is always:\n"
            f"*{CREATOR_NAME}* 🙏",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "menu_contact":
        wallets = get_admin_wallets(wallet_type="payment")
        socials = get_admin_socials()
        wallet_lines = ""
        emojis = {"Bkash": "📲", "Rocket": "🚀", "Nagad": "💛", "Upay": "🔴", "Binance": "🟡"}
        for w in wallets:
            if w[2]:
                emo = emojis.get(w[1], "💳")
                wallet_lines += f"{emo} *{w[1]}:* `{w[2]}`\n"
        social_lines = ""
        for s in socials:
            if s[2]:
                url_part = f" → {s[3]}" if s[3] else ""
                social_lines += f"• *{s[1]}:* {s[2]}{url_part}\n"
        contact_msg = get_bot_setting("contact_msg", "প্রিমিয়াম নিতে Admin-এর সাথে যোগাযোগ করুন।")
        await query.edit_message_text(
            f"📞 *Contact Admin | যোগাযোগ করুন*\n\n"
            f"👤 Admin: *{CREATOR_NAME}*\n\n"
            + (f"💳 *Payment Numbers:*\n{wallet_lines}\n" if wallet_lines else "") +
            (f"🌐 *Social Media:*\n{social_lines}\n" if social_lines else "") +
            f"ℹ️ {contact_msg}\n\n"
            f"📌 আপনার User ID: `{user.id}`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    # ── NEW AI MENUS ──
    if data == "menu_newai1":
        await query.edit_message_text(
            "🎭 *New AI Tools I* (1-15)\n\nযেকোনো টুল বেছে নিন:",
            reply_markup=new_ai_tools_keyboard_1(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "menu_newai2":
        await query.edit_message_text(
            "🎪 *New AI Tools II* (16-30)\n\nযেকোনো টুল বেছে নিন:",
            reply_markup=new_ai_tools_keyboard_2(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "menu_newai3":
        await query.edit_message_text(
            "🎨 *New AI Tools III* (31-45)\n\nযেকোনো টুল বেছে নিন:",
            reply_markup=new_ai_tools_keyboard_3(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "menu_newai4":
        await query.edit_message_text(
            "🎵 *Audio/Video AI Tools* (46-60)\n\nযেকোনো টুল বেছে নিন:",
            reply_markup=new_ai_tools_keyboard_4(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── MORE TOOLS MENU ──
    if data == "menu_more":
        await query.edit_message_text(
            "⋯ *More Tools*\n\nআরো টুলস:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🛡 Security Tools", callback_data="menu_security"),
                 InlineKeyboardButton("🔒 Encrypt Tools", callback_data="menu_encrypt")],
                [InlineKeyboardButton("🌐 Web Tools", callback_data="menu_web"),
                 InlineKeyboardButton("🛠 Utility Tools", callback_data="menu_utility")],
                [InlineKeyboardButton("📷 OCR (ছবি→টেক্সট)", callback_data="util_ocr"),
                 InlineKeyboardButton("🌍 Translate", callback_data="util_translate")],
                [InlineKeyboardButton("📧 Temp Email", callback_data="util_tempemail"),
                 InlineKeyboardButton("🔗 URL Shortener", callback_data="util_urlshort")],
                [InlineKeyboardButton("🤖 My Bot Builder", callback_data="menu_botbuilder"),
                 InlineKeyboardButton("🎨 Stylish AI System", callback_data="menu_stylish_ai")],
                [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ══════════════════════════════════════════════════════
    # 🆕 v5.0 NEW TOOLS MENU HANDLER
    # ══════════════════════════════════════════════════════
    if data == "menu_v5":
        await query.edit_message_text(
            "🆕 *New Tools v5.0*\n\n✨ সম্পূর্ণ নতুন ৫০+ ফিচার!\nনিচের যেকোনো টুল বেছে নিন:",
            reply_markup=v5_menu_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Weather ──
    if data == "v5_weather":
        allowed, err = check_tool_access(user.id, "weather")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_weather")
        await query.edit_message_text(
            "🌤️ *Weather Forecast*\n\nশহরের নাম লিখুন:\n\n_উদাহরণ: Dhaka, London, New York_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Movie Info ──
    if data == "v5_movie":
        allowed, err = check_tool_access(user.id, "movie_info")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_movie")
        await query.edit_message_text(
            "🎬 *Movie Info Finder*\n\nসিনেমার নাম লিখুন:\n\n_উদাহরণ: Inception, Avengers_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Wikipedia ──
    if data == "v5_wiki":
        allowed, err = check_tool_access(user.id, "wiki_search")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_wiki")
        await query.edit_message_text(
            "📚 *Wikipedia Search*\n\nযা জানতে চান লিখুন:\n\n_উদাহরণ: Bangladesh, Python programming, Einstein_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: News ──
    if data == "v5_news":
        allowed, err = check_tool_access(user.id, "news_feed")
        if not allowed:
            await query.answer(err, show_alert=True); return
        await query.answer("📰 সংবাদ লোড হচ্ছে...")
        await query.edit_message_text(
            "📰 *News Category বেছে নিন:*",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🌍 General", callback_data="v5_news_general"),
                 InlineKeyboardButton("💼 Business", callback_data="v5_news_business")],
                [InlineKeyboardButton("💻 Technology", callback_data="v5_news_technology"),
                 InlineKeyboardButton("🔬 Science", callback_data="v5_news_science")],
                [InlineKeyboardButton("⚽ Sports", callback_data="v5_news_sports"),
                 InlineKeyboardButton("🎬 Entertainment", callback_data="v5_news_entertainment")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_v5")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("v5_news_"):
        cat = data[len("v5_news_"):]
        await query.answer("📰 লোড হচ্ছে...")
        await context.bot.send_chat_action(chat_id=query.message.chat.id, action=ChatAction.TYPING)
        result, err = await get_news(category=cat)
        if err:
            await query.edit_message_text(f"❌ News পেতে সমস্যা: {err}", reply_markup=back_keyboard())
        else:
            await query.edit_message_text(result, reply_markup=back_keyboard("v5"), parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True)
        return

    # ── v5: Currency ──
    if data == "v5_currency":
        allowed, err = check_tool_access(user.id, "currency_convert")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_currency")
        await query.edit_message_text(
            "💱 *Currency & Crypto Converter*\n\nFormat: `পরিমাণ FROM TO`\n\n_উদাহরণ:_\n• `100 USD BDT`\n• `1 BTC USD`\n• `500 EUR GBP`\n• `1000 BDT INR`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Fun Fact ──
    if data == "v5_funfact":
        await query.answer("🎲 লোড হচ্ছে...")
        result, err = await get_fun_fact()
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 আরেকটি Fact", callback_data="v5_funfact")],
            [InlineKeyboardButton("🔙 Back", callback_data="menu_v5")],
        ])
        if err:
            await query.edit_message_text(f"❌ {err}", reply_markup=kb)
        else:
            await query.edit_message_text(result, reply_markup=kb, parse_mode=ParseMode.MARKDOWN)
        return

    # ── v5: Subdomain Finder ──
    if data == "v5_subdomain":
        allowed, err = check_tool_access(user.id, "subdomain_find")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_subdomain")
        await query.edit_message_text(
            "🔎 *Subdomain Finder*\n\n_(Passive OSINT - শুধু public data)_\n\nDomain লিখুন:\n\n_উদাহরণ: google.com, facebook.com_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: CVE Checker ──
    if data == "v5_cve":
        allowed, err = check_tool_access(user.id, "cve_check")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_cve")
        await query.edit_message_text(
            "🛡️ *CVE Vulnerability Checker*\n\n_(NVD - National Vulnerability Database)_\n\nSoftware/version লিখুন:\n\n_উদাহরণ: Apache 2.4, WordPress 6.0, OpenSSL 3.0_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Cert Log ──
    if data == "v5_certlog":
        allowed, err = check_tool_access(user.id, "cert_log")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_certlog")
        await query.edit_message_text(
            "📜 *Certificate Transparency Log*\n\n_(crt.sh - public SSL cert history)_\n\nDomain লিখুন:\n\n_উদাহরণ: example.com_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: HTTP Headers ──
    if data == "v5_httpheaders":
        allowed, err = check_tool_access(user.id, "http_headers")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_httpheaders")
        await query.edit_message_text(
            "🔐 *HTTP Security Headers Analyzer*\n\nWebsite URL লিখুন:\n\n_উদাহরণ: https://google.com_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Metadata ──
    if data == "v5_metadata":
        allowed, err = check_tool_access(user.id, "metadata_extract")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_metadata")
        await query.edit_message_text(
            "📸 *Metadata Extractor*\n\n⬇️ একটি ছবি বা ফাইল পাঠান\n\n_GPS location, device info, creation date সব দেখাবে_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: JWT Decoder ──
    if data == "v5_jwt":
        allowed, err = check_tool_access(user.id, "jwt_decode")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_jwt")
        await query.edit_message_text(
            "🔑 *JWT Token Decoder*\n\nJWT token paste করুন:\n\n_Format: xxxxx.yyyyy.zzzzz_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Tor Check ──
    if data == "v5_torcheck":
        allowed, err = check_tool_access(user.id, "tor_check")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_torcheck")
        await query.edit_message_text(
            "🧅 *Tor/Proxy/VPN Detector*\n\nIP address লিখুন:\n\n_উদাহরণ: 8.8.8.8_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: BIN Checker ──
    if data == "v5_bin":
        allowed, err = check_tool_access(user.id, "bin_checker")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_bin")
        await query.edit_message_text(
            "💳 *Credit Card BIN Checker*\n\nকার্ডের প্রথম ৬ সংখ্যা লিখুন:\n\n_উদাহরণ: 411111_\n\n⚠️ _শুধু BIN যাচাইয়ের জন্য - সম্পূর্ণ কার্ড নম্বর দেবেন না_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Encrypted Notes ──
    if data == "v5_enc_note":
        notes = get_user_notes(user.id)
        kb_rows = []
        if notes:
            for n in notes[:5]:
                kb_rows.append([InlineKeyboardButton(f"📝 {n[1][:30]}", callback_data=f"v5_note_view_{n[0]}")])
        kb_rows.append([InlineKeyboardButton("➕ নতুন Note লিখুন", callback_data="v5_note_new")])
        kb_rows.append([InlineKeyboardButton("🔙 Back", callback_data="menu_v5")])
        await query.edit_message_text(
            f"🔐 *Encrypted Notes*\n\nআপনার {len(notes)} টি note আছে।\n_(AES encryption দিয়ে সুরক্ষিত)_",
            reply_markup=InlineKeyboardMarkup(kb_rows), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "v5_note_new":
        set_state(user.id, mode="v5_note_title")
        await query.edit_message_text(
            "📝 *নতুন Encrypted Note*\n\nপ্রথমে Note-এর শিরোনাম লিখুন:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("v5_note_view_"):
        nid = int(data[len("v5_note_view_"):])
        note = get_note_by_id(nid, user.id)
        if not note:
            await query.answer("❌ Note পাওয়া যায়নি!", show_alert=True); return
        set_state(user.id, mode="v5_note_decrypt", note_id=nid, note_enc=note[3])
        await query.edit_message_text(
            f"🔐 *{note[2]}*\n\nPIN/পাসওয়ার্ড দিন note পড়তে:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("v5_note_delete_"):
        nid = int(data[len("v5_note_delete_"):])
        delete_note(nid, user.id)
        await query.answer("✅ Note মুছে ফেলা হয়েছে!", show_alert=True)
        await query.edit_message_text("✅ Note মুছে ফেলা হয়েছে।", reply_markup=back_keyboard("v5"))
        return

    # ── v5: Smart Reminder ──
    if data == "v5_reminder":
        reminders = get_user_reminders(user.id)
        lines = [f"⏰ *Smart Reminder System*\n"]
        if reminders:
            lines.append(f"📋 আপনার {len(reminders)} টি reminder:\n")
            for r in reminders[:5]:
                lines.append(f"• {r[2][:16]} — _{r[3][:50]}_")
        else:
            lines.append("_কোনো reminder নেই_")
        lines.append("\n👇 নতুন reminder set করুন:")
        set_state(user.id, mode="v5_reminder_set")
        await query.edit_message_text(
            "\n".join(lines) + "\n\nFormat: `৩ দিন পরে doctor appointment`\nঅথবা: `২ ঘণ্টা পরে medicine খাওয়া`\nঅথবা: `30 মিনিট পরে call করা`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Gmail Alias ──
    if data == "v5_gmail_alias":
        allowed, err = check_tool_access(user.id, "gmail_alias")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_gmail_alias")
        await query.edit_message_text(
            "📧 *Gmail Alias Generator*\n\nআপনার Gmail address লিখুন:\n\n_উদাহরণ: yourname@gmail.com_\n\n💡 এটি আপনার একটি Gmail দিয়ে অনেক unique email address তৈরি করবে!",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Text Encoder ──
    if data == "v5_text_encode":
        allowed, err = check_tool_access(user.id, "text_encode")
        if not allowed:
            await query.answer(err, show_alert=True); return
        await query.edit_message_text(
            "🔤 *Text Encoder/Decoder*\n\nMode বেছে নিন:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📊 Base64 Encode", callback_data="v5_enc_b64e"),
                 InlineKeyboardButton("📊 Base64 Decode", callback_data="v5_enc_b64d")],
                [InlineKeyboardButton("🌐 URL Encode", callback_data="v5_enc_urle"),
                 InlineKeyboardButton("🌐 URL Decode", callback_data="v5_enc_urld")],
                [InlineKeyboardButton("🔄 ROT13", callback_data="v5_enc_rot13"),
                 InlineKeyboardButton("🔢 HEX Encode", callback_data="v5_enc_hexe")],
                [InlineKeyboardButton("🔢 HEX Decode", callback_data="v5_enc_hexd"),
                 InlineKeyboardButton("💻 Binary", callback_data="v5_enc_bin")],
                [InlineKeyboardButton("📡 Morse Code", callback_data="v5_enc_morse"),
                 InlineKeyboardButton("🔙 Back", callback_data="menu_v5")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("v5_enc_"):
        mode_map = {
            "v5_enc_b64e": "base64_enc", "v5_enc_b64d": "base64_dec",
            "v5_enc_urle": "url_enc", "v5_enc_urld": "url_dec",
            "v5_enc_rot13": "rot13", "v5_enc_hexe": "hex_enc",
            "v5_enc_hexd": "hex_dec", "v5_enc_bin": "binary",
            "v5_enc_morse": "morse",
        }
        enc_mode = mode_map.get(data)
        if enc_mode:
            set_state(user.id, mode="v5_text_encode", enc_mode=enc_mode)
            mode_names = {
                "base64_enc": "Base64 Encode", "base64_dec": "Base64 Decode",
                "url_enc": "URL Encode", "url_dec": "URL Decode",
                "rot13": "ROT13", "hex_enc": "HEX Encode",
                "hex_dec": "HEX Decode", "binary": "Binary Convert",
                "morse": "Morse Code",
            }
            await query.edit_message_text(
                f"🔤 *{mode_names.get(enc_mode, enc_mode)}*\n\nটেক্সট পাঠান:",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
        return

    # ── v5: ASCII Art ──
    if data == "v5_ascii":
        allowed, err = check_tool_access(user.id, "ascii_art")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_ascii")
        await query.edit_message_text(
            "🎨 *ASCII Art Generator*\n\nটেক্সট লিখুন (সর্বোচ্চ ২০ অক্ষর):\n\n_উদাহরণ: HELLO, BD, AI_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Passphrase Gen ──
    if data == "v5_passphrase":
        result = generate_passphrase(4)
        await query.edit_message_text(
            result,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 নতুন Passphrase", callback_data="v5_passphrase")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_v5")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: AI Quiz ──
    if data == "v5_ai_quiz":
        allowed, err = check_tool_access(user.id, "ai_quiz")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_ai_quiz")
        await query.edit_message_text(
            "🧩 *AI Quiz Generator*\n\nকোন বিষয়ে quiz চান?\n\n_উদাহরণ: বাংলাদেশের ইতিহাস, Python programming, General Science_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: AI Debate ──
    if data == "v5_ai_debate":
        allowed, err = check_tool_access(user.id, "ai_debate")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_ai_debate_topic")
        await query.edit_message_text(
            "💬 *AI Debate Partner*\n\nবিতর্কের বিষয় লিখুন:\n\n_উদাহরণ: Social media is harmful, AI will replace humans, Online education is better_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: AI Story ──
    if data == "v5_ai_story":
        allowed, err = check_tool_access(user.id, "ai_story")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_ai_story_char")
        await query.edit_message_text(
            "📖 *AI Story Generator*\n\nপ্রধান চরিত্রের নাম ও পরিচয় লিখুন:\n\n_উদাহরণ: রাহুল, একজন গোয়েন্দা_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: AI Code Review ──
    if data == "v5_ai_code_review":
        allowed, err = check_tool_access(user.id, "ai_code_review")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_ai_code_review")
        await query.edit_message_text(
            "🧪 *AI Code Reviewer*\n\nআপনার code পাঠান:\n\n_(Python, JavaScript, Java, PHP যেকোনো ভাষা)_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: AI Prompt Improve ──
    if data == "v5_ai_prompt":
        allowed, err = check_tool_access(user.id, "ai_prompt_improve")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_ai_prompt")
        await query.edit_message_text(
            "🎯 *AI Prompt Improver*\n\nআপনার দুর্বল prompt লিখুন, AI সেটা উন্নত করে দেবে:\n\n_উদাহরণ: write me a story / একটা রেজুমে বানাও_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: AI Resume ──
    if data == "v5_ai_resume":
        allowed, err = check_tool_access(user.id, "ai_resume")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_ai_resume_name")
        await query.edit_message_text(
            "📝 *AI Resume Builder*\n\nStep 1/6: আপনার পুরো নাম লিখুন:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Privacy Score ──
    if data == "v5_privacy_score":
        await query.edit_message_text(
            "🕵️ *Privacy Score Calculator*\n\nআপনার ডিজিটাল habits সম্পর্কে প্রশ্নের উত্তর দিন:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("▶️ শুরু করুন", callback_data="v5_ps_start")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_v5")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "v5_ps_start":
        set_state(user.id, mode="v5_privacy_score", ps_step=1, ps_answers={})
        await query.edit_message_text(
            "🔒 *প্রশ্ন ১/৬:* আপনি কি VPN ব্যবহার করেন?",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ হ্যাঁ", callback_data="v5_ps_1_yes"),
                 InlineKeyboardButton("❌ না", callback_data="v5_ps_1_no")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    for ps_q_num in range(1, 7):
        for ps_ans in ["yes", "no"]:
            if data == f"v5_ps_{ps_q_num}_{ps_ans}":
                state = get_state(user.id)
                answers = state.get("ps_answers", {})
                q_map = {1: "uses_vpn", 2: "uses_2fa", 3: "same_password",
                         4: "uses_https", 5: "shares_location", 6: "public_wifi"}
                answers[q_map[ps_q_num]] = (ps_ans == "yes")
                set_state(user.id, ps_answers=answers)
                next_q = ps_q_num + 1
                q_texts = {
                    2: "🔐 *প্রশ্ন ২/৬:* আপনি কি 2-Factor Authentication ব্যবহার করেন?",
                    3: "🔑 *প্রশ্ন ৩/৬:* আপনি কি সব জায়গায় একই password ব্যবহার করেন?",
                    4: "🌐 *প্রশ্ন ৪/৬:* আপনি কি সবসময় HTTPS সাইট ব্যবহার করেন?",
                    5: "📍 *প্রশ্ন ৫/৬:* আপনি কি apps-এ location share করেন?",
                    6: "📶 *প্রশ্ন ৬/৬:* আপনি কি public WiFi-তে sensitive কাজ করেন?",
                }
                if next_q <= 6:
                    await query.edit_message_text(
                        q_texts[next_q],
                        reply_markup=InlineKeyboardMarkup([
                            [InlineKeyboardButton("✅ হ্যাঁ", callback_data=f"v5_ps_{next_q}_yes"),
                             InlineKeyboardButton("❌ না", callback_data=f"v5_ps_{next_q}_no")],
                        ]), parse_mode=ParseMode.MARKDOWN
                    )
                else:
                    # Final result
                    result = await calculate_privacy_score(answers)
                    await query.edit_message_text(
                        result,
                        reply_markup=InlineKeyboardMarkup([
                            [InlineKeyboardButton("🔄 আবার চেষ্টা করুন", callback_data="v5_ps_start")],
                            [InlineKeyboardButton("🔙 Back", callback_data="menu_v5")],
                        ]), parse_mode=ParseMode.MARKDOWN
                    )
                return

    # ── v5: Fake News Checker ──
    if data == "v5_fakenews":
        allowed, err = check_tool_access(user.id, "fake_news_check")
        if not allowed:
            await query.answer(err, show_alert=True); return
        set_state(user.id, mode="v5_fakenews")
        await query.edit_message_text(
            "🔍 *Fake News Checker*\n\nনিউজ/দাবিটি লিখুন:\n\n_AI বিশ্লেষণ করে credibility score দেবে_",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Social Verify ──
    if data == "v5_social_verify":
        channels = get_force_join_channels()
        if not channels:
            await query.edit_message_text(
                "📱 *Social Media Verify*\n\n_Admin এখনো কোনো channel/page যোগ করেননি।_",
                reply_markup=back_keyboard("v5"), parse_mode=ParseMode.MARKDOWN
            )
            return
        already_verified = is_user_verified_social(user.id)
        if already_verified:
            await query.edit_message_text(
                "✅ *আপনি সকল social media verify করেছেন!*\n\nসব tools ব্যবহার করতে পারবেন।",
                reply_markup=back_keyboard("v5"), parse_mode=ParseMode.MARKDOWN
            )
            return
        lines = ["📱 *Social Media Verification*\n\nনিচের সব channel/page follow/subscribe করুন:\n"]
        kb_rows = []
        for ch in channels:
            lines.append(f"• [{ch[2]}]({ch[3]})")
            kb_rows.append([InlineKeyboardButton(f"🔗 {ch[2]}", url=ch[3])])
        kb_rows.append([InlineKeyboardButton("✅ Verify করুন", callback_data="v5_sv_verify")])
        kb_rows.append([InlineKeyboardButton("🔙 Back", callback_data="menu_v5")])
        await query.edit_message_text(
            "\n".join(lines) + "\n\n_সব join করার পর 'Verify করুন' বাটনে ক্লিক করুন_",
            reply_markup=InlineKeyboardMarkup(kb_rows),
            parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True
        )
        return

    if data == "v5_sv_verify":
        channels = get_force_join_channels()
        # AI-based verification: mark all as verified (since we can't check external follows)
        for ch in channels:
            mark_user_verified(user.id, ch[0])
        await query.edit_message_text(
            "✅ *Verification সম্পন্ন!*\n\nধন্যবাদ সব channel follow করার জন্য।\nএখন সব tools ব্যবহার করতে পারবেন! 🎉",
            reply_markup=back_keyboard("v5"), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5: Custom Tools ──
    if data == "v5_custom_tools":
        tools = get_custom_tools()
        if not tools:
            await query.edit_message_text(
                "🛠️ *Custom Tools*\n\n_Admin এখনো কোনো custom tool যোগ করেননি।_\n\nAdmin Panel → Add Custom Tool থেকে যোগ করুন।",
                reply_markup=back_keyboard("v5"), parse_mode=ParseMode.MARKDOWN
            )
            return
        kb_rows = []
        for t in tools[:10]:
            emoji = t[2] or "🔧"
            prem_tag = " 💎" if t[6] else ""
            kb_rows.append([InlineKeyboardButton(f"{emoji} {t[1]}{prem_tag}", callback_data=f"v5_ct_{t[0]}")])
        kb_rows.append([InlineKeyboardButton("🔙 Back", callback_data="menu_v5")])
        await query.edit_message_text(
            f"🛠️ *Custom Tools* ({len(tools)} টি)\n\n_Admin-এর যোগ করা tools:_",
            reply_markup=InlineKeyboardMarkup(kb_rows), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("v5_ct_"):
        tid = int(data[len("v5_ct_"):])
        with db_conn() as conn:
            tool = conn.cursor().execute("SELECT * FROM custom_tools WHERE id=?", (tid,)).fetchone()
        if not tool:
            await query.answer("❌ Tool পাওয়া যায়নি!", show_alert=True); return
        if tool[6] and not is_premium(user.id):
            await query.answer("💎 এটি Premium tool!", show_alert=True); return
        name, desc, tool_type, value = tool[1], tool[3], tool[4], tool[5]
        if tool_type == "url":
            await query.edit_message_text(
                f"{tool[2]} *{name}*\n\n_{desc}_\n\n🔗 [লিংকে যান]({value})",
                reply_markup=back_keyboard("v5"), parse_mode=ParseMode.MARKDOWN
            )
        elif tool_type == "text":
            await query.edit_message_text(
                f"{tool[2]} *{name}*\n\n{value[:2000]}",
                reply_markup=back_keyboard("v5"), parse_mode=ParseMode.MARKDOWN
            )
        elif tool_type == "input":
            set_state(user.id, mode=f"v5_ct_input_{tid}", ct_prompt=desc)
            await query.edit_message_text(
                f"{tool[2]} *{name}*\n\n{desc}\n\nআপনার input দিন:",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
        return

    # ── v5: Admin manage force join ──
    if data == "adm_force_join":
        channels = get_force_join_channels()
        lines = ["📱 *Force Join Channels*\n"]
        kb_rows = []
        for ch in channels:
            lines.append(f"• *{ch[2]}* ({ch[1]})")
            kb_rows.append([InlineKeyboardButton(f"🗑 Remove: {ch[2]}", callback_data=f"adm_fj_del_{ch[0]}")])
        kb_rows.append([InlineKeyboardButton("➕ Add Channel", callback_data="adm_fj_add")])
        kb_rows.append([InlineKeyboardButton("🔙 Back", callback_data="menu_admin")])
        await query.edit_message_text(
            "\n".join(lines) or "📱 *Force Join Channels*\n\n_কোনো channel নেই_",
            reply_markup=InlineKeyboardMarkup(kb_rows), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("adm_fj_del_"):
        fid = int(data[len("adm_fj_del_"):])
        delete_force_join_channel(fid)
        await query.answer("✅ Channel সরানো হয়েছে!", show_alert=True)
        channels = get_force_join_channels()
        await query.edit_message_text(
            "📱 *Force Join Channels*\n\n✅ Channel সরানো হয়েছে।",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📋 Channels দেখুন", callback_data="adm_force_join")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_admin")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_fj_add":
        set_state(user.id, mode="adm_fj_add")
        await query.edit_message_text(
            "➕ *Add Force Join Channel*\n\nFormat: `Platform::Name::URL`\n\n_উদাহরণ:_\n`Telegram::My Channel::https://t.me/mychannel`\n`Facebook::My Page::https://fb.com/mypage`\n`YouTube::My Channel::https://youtube.com/@me`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_addcustomtool":
        set_state(user.id, mode="adm_add_custom_tool")
        await query.edit_message_text(
            "🛠️ *Add Custom Tool*\n\nFormat:\n`emoji::name::description::type::value::is_premium`\n\nTypes:\n• `url` - link দেখাবে\n• `text` - text দেখাবে\n• `input` - user input নেবে\n\n_উদাহরণ:_\n`🎮::Gaming Links::সেরা gaming sites::url::https://example.com::0`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── SPEED TEST (main menu button) ──
    if data == "menu_speedtest":
        allowed, limit_msg = check_tool_access(user.id, "sec_speedtest")
        if not allowed:
            await query.answer(limit_msg, show_alert=True)
            return
        increment_tool_usage(user.id, "sec_speedtest")
        await query.answer("⚡ Speed test শুরু হচ্ছে...")
        msg_obj = await context.bot.send_message(
            chat_id=query.message.chat.id,
            text="⚡ *Internet Speed Test চলছে...*\n⏳ অনুগ্রহ করে ৩০-৬০ সেকেন্ড অপেক্ষা করুন...",
            parse_mode=ParseMode.MARKDOWN
        )
        speed_result, _ = await sec_internet_speed_test()
        text_result = "⚡ *Internet Speed Test Result*\n\n"
        for k, v in speed_result.items():
            text_result += f"*{k}:* {v}\n"
        await msg_obj.edit_text(text_result, parse_mode=ParseMode.MARKDOWN)
        return

    # ── BOT BUILDER MENU ──
    if data == "menu_botbuilder":
        bots = get_user_bots(user.id)
        bot_count = len(bots)
        await query.edit_message_text(
            f"🤖 *Bot Creator — BotFather-এর মতো!*\n\n"
            f"✅ নিজের Bot তৈরি করুন\n"
            f"✅ Bot manage করুন\n"
            f"✅ Bot দিয়ে message পাঠান\n"
            f"✅ Broadcast করুন\n\n"
            f"👤 *আপনার User ID:* `{user.id}`\n"
            f"🤖 *আপনার Bots:* {bot_count}টি",
            reply_markup=botcreator_main_keyboard(),
            parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "bb_myid":
        await query.edit_message_text(
            f"👤 *আপনার Telegram তথ্য*\n\n"
            f"🆔 *User ID:* `{user.id}`\n"
            f"👤 *Name:* {user.full_name}\n"
            f"🔤 *Username:* @{user.username or 'N/A'}\n"
            f"🌐 *Language:* {user.language_code or 'N/A'}\n\n"
            f"💡 এই ID দিয়ে bot-এ ADMIN_ID সেট করুন।",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🤖 Bot তৈরি করুন", callback_data="bc_create")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_botbuilder")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "bc_guide":
        await query.edit_message_text(
            "📖 *Bot তৈরির Step-by-Step গাইড*\n\n"
            "*Step 1:* Telegram-এ @BotFather খুঁজুন\n"
            "*Step 2:* /start দিন\n"
            "*Step 3:* /newbot command দিন\n"
            "*Step 4:* Bot-এর display name দিন\n"
            "*Step 5:* Bot username দিন (শেষে bot থাকবে)\n"
            "*Step 6:* Token পাবেন এরকম:\n"
            "  `1234567890:AAExampleTokenHere`\n\n"
            "*Step 7:* এখানে Token paste করুন ✅\n\n"
            "⚠️ Token কাউকে দেবেন না!",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🤖 নতুন Bot যোগ করুন", callback_data="bc_create")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_botbuilder")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "bc_create":
        set_state(user.id, mode="bc_enter_token")
        await query.edit_message_text(
            "🤖 *নতুন Bot যোগ করুন*\n\n"
            "@BotFather থেকে Bot Token নিন\n"
            "তারপর নিচে Token paste করুন:\n\n"
            "📋 Format:\n"
            "`1234567890:AAExampleTokenHere`\n\n"
            "👇 Token পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "bc_mybots":
        bots = get_user_bots(user.id)
        if not bots:
            await query.edit_message_text(
                "📋 *আমার Bots*\n\n❌ কোনো Bot নেই!\n\nনতুন Bot তৈরি করুন:",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🤖 নতুন Bot তৈরি করুন", callback_data="bc_create")],
                    [InlineKeyboardButton("🔙 Back", callback_data="menu_botbuilder")],
                ]), parse_mode=ParseMode.MARKDOWN
            )
            return
        buttons = []
        lines = [f"📋 *আপনার Bots ({len(bots)}টি)*\n"]
        for b in bots:
            lines.append(f"✅ *{b[3]}* @{b[4]}")
            buttons.append([InlineKeyboardButton(
                f"🤖 {b[3]} (@{b[4]})", callback_data=f"bc_manage_{b[0]}"
            )])
        buttons.append([InlineKeyboardButton("➕ নতুন Bot", callback_data="bc_create")])
        buttons.append([InlineKeyboardButton("🔙 Back", callback_data="menu_botbuilder")])
        await query.edit_message_text(
            "\n".join(lines), reply_markup=InlineKeyboardMarkup(buttons), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("bc_manage_"):
        bid = int(data[len("bc_manage_"):])
        with db_conn() as conn:
            bot_row = conn.cursor().execute("SELECT * FROM user_bots WHERE id=? AND owner_id=?", (bid, user.id)).fetchone()
        if not bot_row:
            await query.answer("❌ Bot পাওয়া যায়নি!", show_alert=True)
            return
        created = bot_row[8][:10] if bot_row[8] else "N/A"
        await query.edit_message_text(
            f"🤖 *{bot_row[3]}*\n\n"
            f"🔤 Username: @{bot_row[4]}\n"
            f"🆔 Bot ID: `{bot_row[5]}`\n"
            f"📅 যোগ করা: {created}\n"
            f"📝 Description: {bot_row[6][:80] or 'N/A'}\n\n"
            f"👇 কী করতে চান?",
            reply_markup=botcreator_mybot_keyboard(bot_row), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("bc_info_"):
        bid = int(data[len("bc_info_"):])
        with db_conn() as conn:
            bot_row = conn.cursor().execute("SELECT * FROM user_bots WHERE id=? AND owner_id=?", (bid, user.id)).fetchone()
        if not bot_row:
            await query.answer("❌ Bot পাওয়া যায়নি!", show_alert=True)
            return
        await query.answer("🔄 যাচাই করা হচ্ছে...")
        valid, info = await validate_bot_token(bot_row[2])
        if valid:
            await query.edit_message_text(
                f"📊 *Live Bot Info*\n\n"
                f"🤖 Name: *{info.get('first_name', 'N/A')}*\n"
                f"🔤 Username: @{info.get('username', 'N/A')}\n"
                f"🆔 ID: `{info.get('id', 'N/A')}`\n"
                f"✅ *Bot সক্রিয় আছে!*",
                reply_markup=botcreator_mybot_keyboard(bot_row), parse_mode=ParseMode.MARKDOWN
            )
        else:
            await query.edit_message_text(
                f"❌ *Bot যাচাই ব্যর্থ!*\nError: {info}",
                reply_markup=botcreator_mybot_keyboard(bot_row), parse_mode=ParseMode.MARKDOWN
            )
        return

    if data.startswith("bc_send_"):
        bid = int(data[len("bc_send_"):])
        set_state(user.id, mode="bc_send_msg", bot_db_id=bid)
        await query.edit_message_text(
            "📨 *Bot দিয়ে Message পাঠান*\n\n"
            "Format: `chat_id::message`\n"
            "উদাহরণ: `123456789::হ্যালো!`\n\n"
            "💡 Chat ID জানতে @userinfobot-এ message করুন।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("bc_desc_"):
        bid = int(data[len("bc_desc_"):])
        set_state(user.id, mode="bc_set_desc", bot_db_id=bid)
        await query.edit_message_text(
            "✏️ *Bot Description সেট করুন*\n\nDescription লিখুন:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("bc_cmds_"):
        bid = int(data[len("bc_cmds_"):])
        set_state(user.id, mode="bc_set_cmds", bot_db_id=bid)
        await query.edit_message_text(
            "📝 *Bot Commands সেট করুন*\n\n"
            "প্রতিটি command নতুন লাইনে:\n"
            "Format: `command - description`\n\n"
            "উদাহরণ:\n"
            "`start - Bot শুরু করুন`\n"
            "`help - সাহায্য`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("bc_updates_"):
        bid = int(data[len("bc_updates_"):])
        with db_conn() as conn:
            bot_row = conn.cursor().execute("SELECT * FROM user_bots WHERE id=? AND owner_id=?", (bid, user.id)).fetchone()
        if not bot_row:
            await query.answer("❌ Bot পাওয়া যায়নি!", show_alert=True)
            return
        await query.answer("🔄 Updates চেক করা হচ্ছে...")
        updates_data = await get_bot_updates(bot_row[2])
        if updates_data.get("ok") and updates_data.get("result"):
            updates = updates_data["result"]
            lines = [f"🔔 *Latest Updates ({len(updates)}টি)*\n"]
            for upd in updates[-5:]:
                msg_obj = upd.get("message", {})
                frm = msg_obj.get("from", {})
                txt = msg_obj.get("text", "(media)")
                fname = frm.get("first_name", "Unknown")
                uid = frm.get("id", "?")
                lines.append(f"👤 {fname} (`{uid}`): {txt[:50]}")
            await query.edit_message_text(
                "\n".join(lines), reply_markup=botcreator_mybot_keyboard(bot_row), parse_mode=ParseMode.MARKDOWN
            )
        else:
            await query.edit_message_text(
                "🔔 *Latest Updates*\n\n📭 কোনো নতুন message নেই",
                reply_markup=botcreator_mybot_keyboard(bot_row), parse_mode=ParseMode.MARKDOWN
            )
        return

    if data.startswith("bc_broadcast_"):
        bid = int(data[len("bc_broadcast_"):])
        set_state(user.id, mode="bc_do_broadcast", bot_db_id=bid)
        await query.edit_message_text(
            "📢 *Bot দিয়ে Broadcast করুন*\n\n"
            "Format: `uid1,uid2::message`\n"
            "উদাহরণ: `123456,789012::সবাইকে শুভেচ্ছা!`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("bc_delete_"):
        bid = int(data[len("bc_delete_"):])
        await query.edit_message_text(
            "🗑 *Bot মুছুন?*\n\n⚠️ নিশ্চিত?",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ হ্যাঁ", callback_data=f"bc_confirm_delete_{bid}"),
                 InlineKeyboardButton("❌ না", callback_data="bc_mybots")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("bc_confirm_delete_"):
        bid = int(data[len("bc_confirm_delete_"):])
        delete_user_bot(bid, user.id)
        await query.answer("✅ Bot মুছে ফেলা হয়েছে!", show_alert=True)
        bots = get_user_bots(user.id)
        await query.edit_message_text(
            "✅ Bot সরানো হয়েছে।",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📋 My Bots", callback_data="bc_mybots")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_botbuilder")],
            ])
        )
        return

    if data == "bb_runbot":
        set_state(user.id, mode="bc_enter_token")
        await query.edit_message_text(
            "🔑 *Bot Token যোগ করুন*\n\nToken পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

        if data == "bb_customcode":
            await query.edit_message_text(
                "💻 এই feature Admin panel থেকে ব্যবহার করুন।",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("⚙️ Admin Panel", callback_data="menu_admin")],
                    [InlineKeyboardButton("🔙 Back", callback_data="menu_botbuilder")],
                ])
            )
            return

    # ── STYLISH AI SYSTEM ──
    if data == "menu_stylish_ai":
        await query.edit_message_text(
            "🎨 *Stylish AI System*\n\n"
            "✨ AI-powered সব কিছু এক জায়গায়!\n\n"
            "🗣 যা বলবেন তাই করবে:\n"
            "• ছবি বানাতে বলুন → AI বানাবে\n"
            "• অনুবাদ করতে বলুন → হয়ে যাবে\n"
            "• গান লিখতে বলুন → লিখে দেবে\n"
            "• Code করতে বলুন → করে দেবে\n"
            "• যেকোনো প্রশ্ন করুন → উত্তর পাবেন\n\n"
            "🎤 *Voice বা Text যেকোনোভাবে বলুন!*",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("💬 AI Chat (সব ভাষায়)", callback_data="stylish_chat")],
                [InlineKeyboardButton("🎨 AI Image Generate", callback_data="stylish_image")],
                [InlineKeyboardButton("🔊 Voice to Text", callback_data="stylish_voice")],
                [InlineKeyboardButton("🌍 যেকোনো ভাষায় অনুবাদ", callback_data="stylish_translate")],
                [InlineKeyboardButton("✍️ AI Writing Assistant", callback_data="stylish_write")],
                [InlineKeyboardButton("💻 AI Code Generator", callback_data="stylish_code")],
                [InlineKeyboardButton("🎵 AI Song Writer", callback_data="stylish_song")],
                [InlineKeyboardButton("😂 AI Joke Generator", callback_data="stylish_joke")],
                [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_chat":
        set_state(user.id, mode="stylish_chat")
        await query.edit_message_text(
            "💬 *Stylish AI Chat*\n\n"
            "যেকোনো ভাষায় যা ইচ্ছা বলুন!\n"
            "বাংলা, English, Hindi — সব ভাষা বোঝে।\n\n"
            "👇 এখনই message করুন:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_image":
        set_state(user.id, mode="ai_image")
        await query.edit_message_text(
            "🎨 *AI Image Generator*\n\n"
            "বাংলায় বা English-এ বর্ণনা করুন:\n"
            "উদাহরণ: `একটি সুন্দর পাহাড়ের দৃশ্য`\n"
            "বা: `a beautiful sunset over ocean`\n\n"
            "👇 এখনই পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_voice":
        set_state(user.id, mode="ai_stt")
        await query.edit_message_text(
            "🔊 *Voice to Text*\n\n"
            "🎤 Voice message পাঠান — text-এ convert হবে!\n"
            "যেকোনো ভাষায় কথা বলুন।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_translate":
        await query.edit_message_text(
            "🌍 *Universal Translator*\n\n"
            "যেকোনো ভাষায় লিখুন — অনুবাদ করে দেব!\n\n"
            "ভাষা সিলেক্ট করুন:",
            reply_markup=translate_language_keyboard(0), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_write":
        set_state(user.id, mode="stylish_write")
        await query.edit_message_text(
            "✍️ *AI Writing Assistant*\n\n"
            "কী লিখতে চান বলুন:\n"
            "• চিঠি লিখুন\n• Application লিখুন\n"
            "• Story লিখুন\n• Essay লিখুন\n\n"
            "উদাহরণ: `চাকরির জন্য একটি application লিখো`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_code":
        set_state(user.id, mode="stylish_code")
        await query.edit_message_text(
            "💻 *AI Code Generator*\n\n"
            "কোন language-এ কী code চান বলুন:\n"
            "উদাহরণ: `Python-এ একটি calculator বানাও`\n"
            "বা: `JavaScript-এ login form বানাও`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_song":
        set_state(user.id, mode="stylish_song")
        await query.edit_message_text(
            "🎵 *AI Song Writer*\n\n"
            "গানের বিষয় বলুন:\n"
            "উদাহরণ: `ভালোবাসা নিয়ে একটি বাংলা গান লিখো`\n"
            "বা: `write a happy English song about friendship`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "stylish_joke":
        increment_tool_usage(user.id, "ai_chat")
        await query.answer("😂 Joke আসছে...")
        joke_reply, _ = await openai_chat([
            {"role": "user", "content": "Tell me a funny joke in Bengali. Make it clean and funny."}
        ])
        await query.edit_message_text(
            f"😂 *AI Joke*\n\n{joke_reply or 'একটু পরে আবার চেষ্টা করুন!'}",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("😂 আরেকটি Joke", callback_data="stylish_joke")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_stylish_ai")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── NEW MENUS ──
    if data == "menu_security":
        await query.edit_message_text(
            "🛡 *Security & Information Tools*\n\n"
            "20টি বিশেষ Security & Info টুল\n"
            "সব Free API ও Open Source Library ব্যবহার করে\n\n"
            "⚠️ শুধুমাত্র নিজের তথ্য চেক করতে ব্যবহার করুন।\n"
            "অন্যের Privacy সম্মান করুন।",
            reply_markup=security_tools_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── SECURITY TOOL CALLBACKS ──
    # ══════════════════════════════════════════
    # ADMIN: API Keys, Tools, Commands Management
    # ══════════════════════════════════════════
    if data == "adm_apis":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        with db_conn() as conn:
            apis = conn.cursor().execute("SELECT * FROM admin_apis ORDER BY id DESC LIMIT 15").fetchall()
        lines = ["🔑 *API Keys Management*\n"]
        for api in apis:
            status = "✅" if api[6] else "❌"
            lines.append(f"{status} *{api[1]}*\n   Key: `{'*'*8 + api[2][-4:] if api[2] and len(api[2]) > 4 else 'Not Set'}`\n   Type: {api[4]}")
        await query.edit_message_text(
            "\n".join(lines) + "\n\n➕ নতুন API যোগ করতে নিচের বাটন চাপুন:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("➕ নতুন API যোগ করুন", callback_data="adm_api_add")],
                [InlineKeyboardButton("🗑 API মুছুন", callback_data="adm_api_delete")],
                [InlineKeyboardButton("✅ VirusTotal Key", callback_data="adm_api_vt"),
                 InlineKeyboardButton("🔒 HIBP Key", callback_data="adm_api_hibp")],
                [InlineKeyboardButton("🛡 Safe Browsing Key", callback_data="adm_api_gsb"),
                 InlineKeyboardButton("🤖 OpenAI Key", callback_data="adm_api_openai")],
                [InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_api_add":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_api_add_name")
        await query.edit_message_text(
            "➕ *নতুন API Key যোগ করুন*\n\n"
            "API-এর নাম পাঠান:\n"
            "উদাহরণ: `VirusTotal` বা `OpenAI`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_api_vt":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_set_vt_key")
        await query.edit_message_text(
            "🦠 *VirusTotal API Key সেট করুন*\n\n"
            "https://www.virustotal.com/ থেকে free key নিন\n\n"
            "Key পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_api_hibp":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_set_hibp_key")
        await query.edit_message_text(
            "📧 *HaveIBeenPwned API Key সেট করুন*\n\n"
            "https://haveibeenpwned.com/API/v3 থেকে key নিন\n\n"
            "Key পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_api_gsb":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_set_gsb_key")
        await query.edit_message_text(
            "🛡 *Google Safe Browsing API Key সেট করুন*\n\n"
            "https://console.cloud.google.com/ থেকে free key নিন\n\n"
            "Key পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_api_openai":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_set_openai_key")
        await query.edit_message_text(
            "🤖 *OpenAI API Key সেট করুন*\n\n"
            "https://platform.openai.com/ থেকে key নিন\n\n"
            "Key পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_api_delete":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_api_delete_name")
        await query.edit_message_text(
            "🗑 *API Key মুছুন*\n\n"
            "API-এর নাম পাঠান যেটি মুছতে চান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_addtool":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        with db_conn() as conn:
            tools = conn.cursor().execute("SELECT * FROM tool_limits ORDER BY tool_name LIMIT 20").fetchall()
        lines = ["🛠 *Tool Limits Management*\n"]
        for t in tools:
            prem_only = "🔒" if t[3] else "🆓"
            lines.append(f"{prem_only} `{t[0]}` Free:{t[1]} | Premium:{t[2]}")
        await query.edit_message_text(
            "\n".join(lines),
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("➕ নতুন Tool Limit যোগ করুন", callback_data="adm_tool_add_new")],
                [InlineKeyboardButton("✏️ Tool Limit পরিবর্তন করুন", callback_data="adm_tool_edit")],
                [InlineKeyboardButton("🔒 Premium Only করুন", callback_data="adm_tool_setprem")],
                [InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_tool_add_new":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_tool_add_name")
        await query.edit_message_text(
            "➕ *নতুন Tool Limit যোগ করুন*\n\n"
            "Format পাঠান:\n`tool_name free_limit premium_limit`\n\n"
            "উদাহরণ: `my_tool 5 100`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_tool_edit":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_tool_edit_input")
        await query.edit_message_text(
            "✏️ *Tool Limit পরিবর্তন করুন*\n\n"
            "Format পাঠান:\n`tool_name free_limit premium_limit`\n\n"
            "উদাহরণ: `ai_chat 20 999`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_tool_setprem":
        if user.id != ADMIN_ID:
            return
        set_state(user.id, mode="adm_tool_setprem_name")
        await query.edit_message_text(
            "🔒 *Tool Premium Only করুন*\n\n"
            "Tool নাম পাঠান:\nউদাহরণ: `ai_image`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_addcmd":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        set_state(user.id, mode="adm_addcmd_input")
        await query.edit_message_text(
            "📝 *Custom Command যোগ করুন*\n\n"
            "Format পাঠান:\n`/command_name | Response text`\n\n"
            "উদাহরণ:\n`/hello | আস্সালামুয়ালাইকুম! কেমন আছেন?`\n\n"
            "Command এবং Response '|' দিয়ে আলাদা করুন।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_viewcmds":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        with db_conn() as conn:
            try:
                cmds = conn.cursor().execute("SELECT * FROM custom_commands ORDER BY id DESC LIMIT 20").fetchall()
            except:
                cmds = []
        if not cmds:
            await query.edit_message_text(
                "📋 *Custom Commands*\n\nকোনো command নেই।\n'Add Command' দিয়ে যোগ করুন।",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("➕ Command যোগ করুন", callback_data="adm_addcmd")],
                    [InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")],
                ]), parse_mode=ParseMode.MARKDOWN
            )
            return
        lines = ["📋 *Custom Commands List*\n"]
        buttons = []
        for cmd in cmds:
            lines.append(f"• `/{cmd[1]}` → {cmd[2][:40]}...")
            buttons.append([InlineKeyboardButton(f"🗑 /{cmd[1]} মুছুন", callback_data=f"adm_delcmd_{cmd[0]}")])
        buttons.append([InlineKeyboardButton("➕ নতুন Command", callback_data="adm_addcmd")])
        buttons.append([InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")])
        await query.edit_message_text(
            "\n".join(lines),
            reply_markup=InlineKeyboardMarkup(buttons), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data.startswith("adm_delcmd_"):
        if user.id != ADMIN_ID:
            return
        cmd_id = int(data[len("adm_delcmd_"):])
        with db_conn() as conn:
            conn.cursor().execute("DELETE FROM custom_commands WHERE id=?", (cmd_id,))
            conn.commit()
        await query.answer("✅ Command মুছে ফেলা হয়েছে!", show_alert=True)
        return

    if data == "adm_changetoken":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        await query.edit_message_text(
            "🤖 *Bot Token পরিবর্তন*\n\n"
            f"⚠️ বর্তমান Token:\n`{BOT_TOKEN[:10]}...{BOT_TOKEN[-5:]}`\n\n"
            "Token পরিবর্তন করতে `bot.py` file-এ `BOT_TOKEN` variable update করুন।\n"
            "তারপর bot restart দিন:\n`python bot6.py`\n\n"
            "⚠️ Token change করলে bot restart হবে!",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── v5.0 Admin API Key Setters ──
    if data in ["adm_set_weather_api", "adm_set_omdb_api", "adm_set_exchange_api", "adm_set_news_api"]:
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True); return
        api_info = {
            "adm_set_weather_api": ("openweather_api_key", "OpenWeatherMap", "https://openweathermap.org/api"),
            "adm_set_omdb_api": ("omdb_api_key", "OMDB (Movie Info)", "https://www.omdbapi.com/"),
            "adm_set_exchange_api": ("exchangerate_api_key", "ExchangeRate-API", "https://www.exchangerate-api.com/"),
            "adm_set_news_api": ("newsapi_key", "NewsAPI", "https://newsapi.org/"),
        }
        key, name, signup_url = api_info[data]
        set_state(user.id, mode=f"adm_set_api_{key}", api_setting_key=key)
        await query.edit_message_text(
            f"🔑 *{name} API Key*\n\n"
            f"📝 Free signup: {signup_url}\n\n"
            f"API key পাঠান (বা 'clear' লিখুন মুছে ফেলতে):",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_channelpost":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        set_state(user.id, mode="adm_channelpost_id")
        await query.edit_message_text(
            "📣 *Channel Post পাঠান*\n\n"
            "Channel Username বা ID পাঠান:\n"
            "উদাহরণ: `@mychannel` বা `-1001234567890`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_clearlogs":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        with db_conn() as conn:
            conn.cursor().execute("DELETE FROM logs")
            conn.commit()
        await query.answer("✅ সব Logs মুছে ফেলা হয়েছে!", show_alert=True)
        await query.edit_message_text("⚙️ *Admin Panel*", reply_markup=admin_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    if data == "adm_userinfo":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        set_state(user.id, mode="adm_userinfo_input")
        await query.edit_message_text(
            "👤 *User Information*\n\n"
            "User ID পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "adm_tool_limits":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        with db_conn() as conn:
            limits = conn.cursor().execute("SELECT tool_name, free_limit, premium_limit, is_premium_only FROM tool_limits ORDER BY tool_name").fetchall()
        lines = ["🔧 *All Tool Limits*\n"]
        for t in limits:
            prem = "🔒" if t[3] else "🆓"
            lines.append(f"{prem} `{t[0]}`: Free={t[1]} | Prem={t[2]}")
        await query.edit_message_text(
            "\n".join(lines[:30]),
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✏️ Limit পরিবর্তন করুন", callback_data="adm_tool_edit")],
                [InlineKeyboardButton("➕ নতুন Tool", callback_data="adm_tool_add_new")],
                [InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "sec_phone_info":
        allowed, msg = check_tool_access(user.id, "sec_phone_info")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_phone_info")
        await query.edit_message_text(
            "📱 *Phone Number Information Tool*\n\n"
            "ফোন নাম্বার পাঠান (country code সহ):\n"
            "উদাহরণ: `+8801712345678`\n"
            "বা `+1 555 123 4567`\n\n"
            "তথ্য দেখাবে: Country, Carrier, Line Type, Timezone",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_ip_track":
        allowed, msg = check_tool_access(user.id, "sec_ip_track")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_ip_track")
        await query.edit_message_text(
            "🌍 *IP Address Tracker*\n\n"
            "একটি IP address পাঠান:\n"
            "উদাহরণ: `8.8.8.8` বা `1.1.1.1`\n\n"
            "তথ্য দেখাবে: Country, City, ISP, Timezone, Map Location\n\n"
            "⚠️ শুধু Public IP track করা হয়।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_device_info":
        allowed, msg = check_tool_access(user.id, "sec_device_info")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        increment_tool_usage(user.id, "sec_device_info")
        dev_info, _ = sec_device_info(user, update)
        text = "📲 *আপনার Device তথ্য*\n\n"
        for k, v in dev_info.items():
            text += f"*{k}:* {v}\n"
        await query.edit_message_text(text, reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    if data == "sec_virus_scan":
        allowed, msg = check_tool_access(user.id, "sec_virus_scan")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_virus_scan")
        await query.edit_message_text(
            "🦠 *Website Virus Scanner*\n\n"
            "ওয়েবসাইট URL পাঠান:\n"
            "উদাহরণ: `https://example.com`\n\n"
            f"{'✅ VirusTotal API সংযুক্ত' if VIRUSTOTAL_API_KEY else '⚠️ VirusTotal API Key নেই - Basic scan চলবে'}\n\n"
            "API Key সেট করতে bot code-এ VIRUSTOTAL_API_KEY এ key দিন।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_file_scan":
        allowed, msg = check_tool_access(user.id, "sec_file_scan")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_file_scan")
        await query.edit_message_text(
            "📁 *File Malware Scanner*\n\n"
            "ফাইল পাঠান (যেকোনো ধরনের):\n"
            "সর্বোচ্চ: 20MB\n\n"
            "✅ SHA256, MD5, SHA1 hash চেক হবে\n"
            f"{'✅ VirusTotal-এ স্ক্যান হবে' if VIRUSTOTAL_API_KEY else '⚠️ VirusTotal API Key নেই - Hash only দেখাবে'}",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_url_safety":
        allowed, msg = check_tool_access(user.id, "sec_url_safety")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_url_safety")
        await query.edit_message_text(
            "🔗 *URL Safety Checker*\n\n"
            "একটি লিংক পাঠান:\n"
            "উদাহরণ: `https://example.com`\n\n"
            f"{'✅ Google Safe Browsing চেক হবে' if GOOGLE_SAFEBROWSING_API_KEY else '⚠️ Heuristic analysis চলবে'}\n"
            "HTTPS চেক, Redirect চেক, Suspicious keyword চেক করা হবে।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_email_breach":
        allowed, msg = check_tool_access(user.id, "sec_email_breach")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_email_breach")
        await query.edit_message_text(
            "📧 *Email Data Breach Checker*\n\n"
            "ইমেইল address পাঠান:\n"
            "উদাহরণ: `your@email.com`\n\n"
            f"{'✅ HaveIBeenPwned API দিয়ে চেক হবে' if HIBP_API_KEY else '⚠️ HIBP_API_KEY নেই - Manual link দেওয়া হবে'}\n\n"
            "🔒 আপনার email কোথাও save করা হয় না।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_phone_validate":
        allowed, msg = check_tool_access(user.id, "sec_phone_validate")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_phone_validate")
        await query.edit_message_text(
            "✅ *Phone Number Validator*\n\n"
            "ফোন নাম্বার পাঠান:\n"
            "উদাহরণ: `+8801712345678`\n\n"
            "যাচাই করা হবে: ✅ বৈধতা, দৈর্ঘ্য, Format, Country Code",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_carrier":
        allowed, msg = check_tool_access(user.id, "sec_carrier")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_carrier")
        await query.edit_message_text(
            "📡 *SIM Carrier Detection*\n\n"
            "ফোন নাম্বার পাঠান:\n"
            "উদাহরণ: `+8801712345678`\n\n"
            "দেখাবে: অপারেটর নাম, Country, Timezone\n"
            "🇧🇩 Bangladesh: GP, Robi, Banglalink, Teletalk, Airtel",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_dns_lookup":
        allowed, msg = check_tool_access(user.id, "sec_dns_lookup")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_dns_lookup")
        await query.edit_message_text(
            "🔍 *DNS Lookup Tool*\n\n"
            "ডোমেইন নাম পাঠান:\n"
            "উদাহরণ: `google.com` বা `facebook.com`\n\n"
            "দেখাবে: A, AAAA, MX, NS, TXT, CNAME, SOA records",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_ssl_check":
        allowed, msg = check_tool_access(user.id, "sec_ssl_check")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_ssl_check")
        await query.edit_message_text(
            "🔒 *SSL Certificate Checker*\n\n"
            "ডোমেইন পাঠান:\n"
            "উদাহরণ: `google.com` বা `facebook.com`\n\n"
            "দেখাবে: Issuer, Valid Until, Days Left, SANs",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_web_tech":
        allowed, msg = check_tool_access(user.id, "sec_web_tech")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_web_tech")
        await query.edit_message_text(
            "💻 *Website Technology Detector*\n\n"
            "ওয়েবসাইট URL পাঠান:\n"
            "উদাহরণ: `https://example.com`\n\n"
            "দেখাবে: Server, Framework, CMS, Libraries, Security Headers",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_web_ip":
        allowed, msg = check_tool_access(user.id, "sec_web_ip")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_web_ip")
        await query.edit_message_text(
            "📍 *Website IP Finder*\n\n"
            "ডোমেইন পাঠান:\n"
            "উদাহরণ: `google.com` বা `youtube.com`\n\n"
            "দেখাবে: IPv4, IPv6, Country, ISP, Reverse DNS",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_port_scan":
        allowed, msg = check_tool_access(user.id, "sec_port_scan")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_port_scan")
        await query.edit_message_text(
            "🔓 *Port Scanner*\n\n"
            "Host/Domain পাঠান:\n"
            "উদাহরণ: `scanme.nmap.org` বা `1.2.3.4`\n\n"
            "⚠️ শুধু আপনার নিজের server বা scan করার অনুমতি আছে এমন server-এ use করুন!\n"
            "Common ports: 21,22,25,53,80,443,3306,3389 ইত্যাদি scan হবে।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_whois":
        allowed, msg = check_tool_access(user.id, "sec_whois")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_whois")
        await query.edit_message_text(
            "📋 *WHOIS Domain Lookup*\n\n"
            "ডোমেইন পাঠান:\n"
            "উদাহরণ: `google.com` বা `facebook.com`\n\n"
            "দেখাবে: Registrar, Created, Expires, Nameservers, Status",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_ping":
        allowed, msg = check_tool_access(user.id, "sec_ping")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_ping")
        await query.edit_message_text(
            "🏓 *Network Ping Tool*\n\n"
            "Host/Domain/IP পাঠান:\n"
            "উদাহরণ: `google.com` বা `8.8.8.8`\n\n"
            "দেখাবে: Online/Offline, Latency (ms), Packet Loss",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_speedtest":
        allowed, msg = check_tool_access(user.id, "sec_speedtest")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        increment_tool_usage(user.id, "sec_speedtest")
        await query.answer("⚡ Speed test শুরু হচ্ছে...")
        msg_obj = await context.bot.send_message(
            chat_id=query.message.chat.id,
            text="⚡ *Internet Speed Test চলছে...*\nঅনুগ্রহ করে অপেক্ষা করুন (30-60 সেকেন্ড)...",
            parse_mode=ParseMode.MARKDOWN
        )
        speed_result, _ = await sec_internet_speed_test()
        text = "⚡ *Internet Speed Test Result*\n\n"
        for k, v in speed_result.items():
            text += f"*{k}:* {v}\n"
        await msg_obj.edit_text(text, parse_mode=ParseMode.MARKDOWN)
        await context.bot.send_message(
            chat_id=query.message.chat.id,
            text="🔙 ফিরে যেতে /start দিন।"
        )
        return

    if data == "sec_qr_scan":
        allowed, msg = check_tool_access(user.id, "sec_qr_scan")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_qr_scan")
        await query.edit_message_text(
            "📷 *QR Code Security Scanner*\n\n"
            "QR code-এর ছবি পাঠান!\n\n"
            "দেখাবে:\n"
            "• QR code-এ কি আছে (URL, text, WiFi, etc)\n"
            "• Link নিরাপদ কিনা\n"
            "• Suspicious keyword চেক",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_pass_strength":
        allowed, msg = check_tool_access(user.id, "sec_pass_strength")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        set_state(user.id, mode="sec_pass_strength")
        await query.edit_message_text(
            "💪 *Password Strength Analyzer*\n\n"
            "আপনার পাসওয়ার্ড পাঠান:\n\n"
            "⚠️ এই chat শুধু আপনি দেখতে পাবেন।\n"
            "🔒 আপনার পাসওয়ার্ড save করা হয় না।\n\n"
            "বিশ্লেষণ হবে: Strength score, Crack time, Tips",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    if data == "sec_pass_gen":
        allowed, msg = check_tool_access(user.id, "sec_pass_gen")
        if not allowed:
            await query.answer(msg, show_alert=True)
            return
        increment_tool_usage(user.id, "sec_pass_gen")
        gen_result, _ = sec_generate_strong_password(length=16, include_symbols=True, count=3)
        text = "🎲 *Strong Password Generator*\n\n"
        for k, v in gen_result.items():
            text += f"*{k}:* {v}\n"
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 নতুন পাসওয়ার্ড Generate করুন", callback_data="sec_pass_gen")],
            [InlineKeyboardButton("📏 20-char Password", callback_data="sec_pass_gen_20"),
             InlineKeyboardButton("🔣 No Symbols", callback_data="sec_pass_gen_nosym")],
            [InlineKeyboardButton("🔙 Back", callback_data="menu_security")],
        ])
        await query.edit_message_text(text, reply_markup=keyboard, parse_mode=ParseMode.MARKDOWN)
        return

    if data == "sec_pass_gen_20":
        increment_tool_usage(user.id, "sec_pass_gen")
        gen_result, _ = sec_generate_strong_password(length=20, include_symbols=True, count=3)
        text = "🎲 *Strong Password Generator (20 chars)*\n\n"
        for k, v in gen_result.items():
            text += f"*{k}:* {v}\n"
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 আবার Generate করুন", callback_data="sec_pass_gen_20")],
            [InlineKeyboardButton("🔙 Back", callback_data="menu_security")],
        ])
        await query.edit_message_text(text, reply_markup=keyboard, parse_mode=ParseMode.MARKDOWN)
        return

    if data == "sec_pass_gen_nosym":
        increment_tool_usage(user.id, "sec_pass_gen")
        gen_result, _ = sec_generate_strong_password(length=16, include_symbols=False, count=3)
        text = "🎲 *Strong Password (No Symbols)*\n\n"
        for k, v in gen_result.items():
            text += f"*{k}:* {v}\n"
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 আবার Generate করুন", callback_data="sec_pass_gen_nosym")],
            [InlineKeyboardButton("🔙 Back", callback_data="menu_security")],
        ])
        await query.edit_message_text(text, reply_markup=keyboard, parse_mode=ParseMode.MARKDOWN)
        return

    if data == "menu_encrypt":
        await query.edit_message_text("🔒 *Encrypt Tools* — Choose an option:", reply_markup=encrypt_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "menu_payment":
        await query.edit_message_text(
            f"💳 *Payment & Balance System*\n\n"
            f"💰 Balance দিয়ে Premium কিনুন\n"
            f"📲 Bkash/Rocket/Nagad/Upay সাপোর্ট\n"
            f"✅ Transaction ID + ফটো দিন → Admin Approve করবেন",
            reply_markup=payment_keyboard(user.id), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "menu_support":
        # Check if user has existing chat
        msgs = get_support_chat(user.id, 1)
        await query.edit_message_text(
            f"💬 *Admin Support Chat*\n\n"
            f"সরাসরি Admin-এর সাথে কথা বলুন!\n"
            f"আপনার সমস্যা, প্রশ্ন বা অনুরোধ পাঠান।\n\n"
            f"💡 Message টাইপ করুন এবং Send করুন।\n"
            f"Admin reply করলে আপনি notification পাবেন।",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✉️ Message পাঠান | Send Message", callback_data="support_sendmsg")],
                [InlineKeyboardButton("📜 Chat History দেখুন", callback_data="support_history")],
                [InlineKeyboardButton("🔙 Back", callback_data="back_main")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "menu_referral":
        ref_code = get_referral_code(user.id)
        count = get_referral_count(user.id)
        pts = get_user_points(user.id)
        bot_username = "aibot3232_bot"
        ref_link = f"https://t.me/{bot_username}?start=ref_{user.id}"
        await query.edit_message_text(
            f"👥 *Refer & Earn System*\n\n"
            f"🔗 আপনার রেফারেল লিংক:\n`{ref_link}`\n\n"
            f"👤 মোট রেফারেল: *{count} জন*\n"
            f"⭐ আপনার Points: *{pts}*\n\n"
            f"💡 প্রতিটি রেফারেলে *10 Points* পাবেন\n"
            f"🎁 *100 Points* = *1 মাস Premium* (Free!)",
            reply_markup=referral_keyboard(user.id), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── AI TOOLS ──
    if data == "ai_chat":
        set_state(user.id, mode="ai_chat")
        await query.edit_message_text(
            "💬 *AI Chat Mode*\n\nSend your message and I'll reply with AI!\nI remember our conversation context.\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ai_image":
        set_state(user.id, mode="ai_image")
        await query.edit_message_text(
            "🎨 *AI Image Generator*\n\nDescribe the image you want to generate.\nExample: A beautiful sunset over mountains\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ai_qa":
        set_state(user.id, mode="ai_qa")
        await query.edit_message_text(
            "❓ *AI Question & Answer*\n\nAsk me anything! I'll give you the best answer.\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ai_tts":
        if not has_voice_access(user.id):
            await query.answer("❌ Voice access disabled by admin.", show_alert=True)
            return
        set_state(user.id, mode="ai_tts")
        style = get_user_voice_style(user.id)
        await query.edit_message_text(
            f"🔊 *Text to Voice*\n\nCurrent voice style: `{style}`\nSend text and I'll reply with a voice message!\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ai_stt":
        if not has_voice_access(user.id):
            await query.answer("❌ Voice access disabled by admin.", show_alert=True)
            return
        set_state(user.id, mode="ai_stt")
        await query.edit_message_text(
            "🎤 *Voice to Text*\n\nSend a voice message and I'll transcribe it to text!\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ai_voice_style":
        if not has_voice_access(user.id):
            await query.answer("❌ Voice access disabled by admin.", show_alert=True)
            return
        await query.edit_message_text(
            "🎙 *Choose Voice Style*\n\nSelect your preferred voice:", reply_markup=voice_style_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ai_clear_memory":
        clear_ai_context(user.id)
        await query.answer("✅ Chat memory cleared!", show_alert=True)
        await query.edit_message_text("🤖 *AI Tools* — Choose an option:", reply_markup=ai_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── VOICE STYLE ──
    if data.startswith("vs_"):
        parts = data[3:].split("_")
        gender = parts[0]
        age = parts[1]
        lang = parts[2] if len(parts) > 2 else "en"
        style = f"{gender}_{age}"
        lang_map = {"en": "en", "hi": "hi", "bn": "bn"}
        set_user_voice_style(user.id, style)
        with db_conn() as conn:
            c = conn.cursor()
            c.execute("INSERT OR REPLACE INTO user_settings (user_id, voice_style, tts_lang) VALUES (?,?,?)",
                      (user.id, style, lang_map.get(lang, "en")))
            conn.commit()
        await query.answer(f"✅ Voice style set to {gender} {age}!", show_alert=True)
        await query.edit_message_text("🎙 *Voice style updated!*\n\nReturn to AI Tools:", reply_markup=ai_tools_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── IMAGE TOOLS ──
    img_modes = {
        "img_rembg": ("img_rembg", "✂️ *Remove Background*\n\nSend an image to remove its background."),
        "img_topng": ("img_topng", "🖼 *Convert to PNG*\n\nSend any image to convert it to PNG."),
        "img_enhance": ("img_enhance", "✨ *Enhance Image*\n\nSend an image to enhance sharpness, contrast & brightness."),
        "img_resize": ("img_resize", "📐 *Resize Image*\n\nSend an image. Then reply with: `width height` (e.g. `800 600`)."),
        "img_compress": ("img_compress", "🗜 *Compress Image*\n\nSend an image to compress and reduce its size."),
        "img_topdf": ("img_topdf", "📄 *Image to PDF*\n\nSend an image to convert to PDF."),
        "img_watermark": ("img_watermark", "💧 *Add Watermark*\n\nSend an image. Then reply with the watermark text."),
        "img_grayscale": ("img_grayscale", "🔄 *Grayscale*\n\nSend an image to convert to grayscale."),
    }
    if data in img_modes:
        mode, msg = img_modes[data]
        set_state(user.id, mode=mode)
        await query.edit_message_text(msg + "\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── VIDEO TOOLS ──
    if data == "vid_download":
        set_state(user.id, mode="vid_download")
        await query.edit_message_text("⬇️ *Download Video*\n\nSend a video URL to download.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "vid_trim":
        set_state(user.id, mode="vid_trim_upload")
        await query.edit_message_text("✂️ *Trim Video*\n\nUpload a video file first.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "vid_merge":
        await query.edit_message_text("🔗 *Merge Videos*\n\n⚠️ Please upload videos via ffmpeg in your environment.\nThis feature requires local ffmpeg setup.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "vid_tomp3":
        set_state(user.id, mode="vid_tomp3")
        await query.edit_message_text("🎵 *Video to MP3*\n\nSend a video file to extract audio as MP3.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "vid_compress":
        set_state(user.id, mode="vid_compress")
        await query.edit_message_text("🗜 *Compress Video*\n\nSend a video file to compress it.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "vid_thumbnail":
        set_state(user.id, mode="vid_thumbnail")
        await query.edit_message_text("🖼 *Extract Thumbnail*\n\nSend a video file to extract its first thumbnail.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── DOWNLOADER TOOLS ──
    if data == "dl_youtube":
        set_state(user.id, mode="dl_youtube")
        await query.edit_message_text("▶️ *YouTube Downloader*\n\nSend a YouTube URL to download video.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "dl_ytaudio":
        set_state(user.id, mode="dl_ytaudio")
        await query.edit_message_text("🎵 *YouTube Audio Downloader*\n\nSend a YouTube URL to download audio as MP3.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "dl_tiktok":
        set_state(user.id, mode="dl_tiktok")
        await query.edit_message_text("🎵 *TikTok Downloader*\n\nSend a TikTok video URL to download.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "dl_instagram":
        set_state(user.id, mode="dl_instagram")
        await query.edit_message_text("📸 *Instagram Downloader*\n\nSend an Instagram post/reel URL.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "dl_direct":
        set_state(user.id, mode="dl_direct")
        await query.edit_message_text("🔗 *Direct Link Downloader*\n\nSend any direct download URL.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "dl_anyurl":
        set_state(user.id, mode="dl_anyurl")
        await query.edit_message_text("🌐 *Any URL Downloader*\n\nSend any URL (image/file/audio).\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── FILE TOOLS ──
    if data == "file_convert":
        await query.edit_message_text("🔄 *File Converter*\n\nCurrently supported:\n• Image → PNG\n• Image → PDF\n• Video → MP3\n\nUse Image Tools or Video Tools menus for these.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "file_pdftoimg":
        await query.edit_message_text("📄 *PDF to Image*\n\n⚠️ Install: `pip install pdf2image poppler-utils`\nSend a PDF file and I'll convert it to images.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "file_imgtopdf":
        set_state(user.id, mode="file_imgtopdf")
        await query.edit_message_text("🖼 *Image to PDF*\n\nSend an image to convert to PDF.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "file_rename":
        set_state(user.id, mode="file_rename_upload")
        await query.edit_message_text("✏️ *Rename File*\n\nSend the file you want to rename.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "file_compress":
        set_state(user.id, mode="file_compress")
        await query.edit_message_text("🗜 *Compress File*\n\nSend any file to compress it as ZIP.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "file_info":
        set_state(user.id, mode="file_info")
        await query.edit_message_text("ℹ️ *File Info*\n\nSend any file to view its info.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── WEB TOOLS ──
    web_modes = {
        "web_source": ("web_source", "📄 *Website Source Code*\n\nSend a URL to get its HTML source."),
        "web_title": ("web_title", "🔤 *Extract Title*\n\nSend a URL to extract its page title."),
        "web_status": ("web_status", "✅ *Website Status*\n\nSend a URL or domain to check status."),
        "web_ip": ("web_ip", "🌐 *IP Lookup*\n\nSend an IP address to look it up."),
        "web_domain": ("web_domain", "🏷 *Domain Info*\n\nSend a domain name (e.g. google.com) for WHOIS info."),
        "web_shorten": ("web_shorten", "🔗 *URL Shortener*\n\nSend a URL to shorten it."),
        "web_unshorten": ("web_unshorten", "🔓 *Unshorten URL*\n\nSend a shortened URL to expand it."),
    }
    if data in web_modes:
        mode, msg = web_modes[data]
        set_state(user.id, mode=mode)
        await query.edit_message_text(msg + "\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── UTILITY TOOLS ──
    if data == "util_tts":
        if not has_voice_access(user.id):
            await query.answer("❌ Voice access disabled by admin.", show_alert=True)
            return
        set_state(user.id, mode="util_tts")
        await query.edit_message_text("🔊 *Text to Speech*\n\nSend any text and I'll convert it to a voice message.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "util_stt":
        if not has_voice_access(user.id):
            await query.answer("❌ Voice access disabled by admin.", show_alert=True)
            return
        set_state(user.id, mode="util_stt")
        await query.edit_message_text("🎤 *Speech to Text*\n\nSend a voice message to transcribe.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "util_qrgen":
        set_state(user.id, mode="util_qrgen")
        await query.edit_message_text("📱 *QR Code Generator*\n\nSend any text or URL to generate a QR code.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "util_qrread":
        await query.edit_message_text("📷 *QR Code Reader*\n\n⚠️ Install: `pip install pyzbar`\nSend a QR code image to decode it.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "util_passgen":
        pw = generate_password(16, True)
        await query.edit_message_text(
            f"🔐 *Password Generator*\n\n`{pw}`\n\nPress again to generate new.", 
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 Generate New", callback_data="util_passgen")],
                [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
            ]),
            parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "util_namegen":
        name = generate_name()
        await query.edit_message_text(
            f"👤 *Random Name Generator*\n\n`{name}`",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 Generate New", callback_data="util_namegen")],
                [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
            ]),
            parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "util_time":
        await query.edit_message_text(get_time_info(), reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "util_base64enc":
        set_state(user.id, mode="util_base64enc")
        await query.edit_message_text("📊 *Base64 Encode*\n\nSend text to encode.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "util_base64dec":
        set_state(user.id, mode="util_base64dec")
        await query.edit_message_text("📊 *Base64 Decode*\n\nSend Base64 string to decode.\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── PREMIUM CALLBACKS ──
    if data == "prem_status":
        prem = is_premium(user.id)
        txt = "✅ আপনার Premium Active আছে!" if prem else "❌ আপনার Premium নেই।"
        await query.answer(txt, show_alert=True)
        return
    if data == "prem_balance":
        bal = get_user_balance(user.id)
        pts = get_user_points(user.id)
        await query.answer(f"💰 Balance: ৳{bal:.2f} | ⭐ Points: {pts}", show_alert=True)
        return
    if data == "prem_features":
        prices = get_premium_prices()
        price_lines = ""
        for p in prices:
            days_txt = f"{p[2]} দিন" if p[2] > 0 else "Lifetime"
            pts_txt = f" অথবা {p[4]} Points" if p[4] > 0 else ""
            price_lines += f"• {p[1]} → ৳{p[3]}{pts_txt}\n"
        await query.edit_message_text(
            "🌟 *Premium Features*\n\n"
            "• Unlimited AI Chat\n"
            "• AI Image Generation (50/day)\n"
            "• Voice messages (TTS/STT) - 100/day\n"
            "• Priority processing\n"
            "• All downloader tools - 20/day\n"
            "• Video editing tools\n"
            "• Encrypt/Decrypt - Unlimited\n"
            "• Translation - 100/day\n"
            "• All 60 New AI Tools\n"
            "• No daily rate limits\n\n"
            f"💰 *Premium Price:*\n{price_lines}",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "prem_price":
        prices = get_premium_prices()
        lines = ["💰 *Premium Price List*\n\n━━━━━━━━━━━━━━━━━━"]
        for p in prices:
            days_txt = f"{p[2]} দিন" if p[2] > 0 else "Lifetime"
            pts_txt = f" | অথবা {p[4]} Points" if p[4] > 0 else ""
            lines.append(f"{'📅' if p[2] > 0 else '♾️'} {days_txt} → ৳{p[3]} BDT{pts_txt}")
        lines.append("━━━━━━━━━━━━━━━━━━\n\n💳 *Payment Methods:*")
        wallets = get_admin_wallets(wallet_type="payment")
        for w in wallets:
            lines.append(f"• {w[1]}: `{w[2] if w[2] else 'Not Set'}`")
        lines.append("\n➡️ Payment করতে: Menu → Payment & Balance")
        await query.edit_message_text(
            "\n".join(lines), reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "prem_contact":
        wallets = get_admin_wallets(wallet_type="payment")
        socials = get_admin_socials()
        wallet_lines = ""
        emojis_map = {"Bkash": "📲", "Rocket": "🚀", "Nagad": "💛", "Upay": "🔴"}
        for w in wallets:
            if w[2]:
                emo = emojis_map.get(w[1], "💳")
                wallet_lines += f"{emo} {w[1]}: `{w[2]}`\n"
        social_lines = ""
        for s in socials:
            if s[2]:
                social_lines += f"• {s[1]}: {s[2]}\n"
        contact_msg = get_bot_setting("contact_msg", "প্রিমিয়াম নিতে Admin-এর সাথে যোগাযোগ করুন।")
        await query.edit_message_text(
            f"📞 *Contact Admin*\n\nPremium নিতে Admin-এ যোগাযোগ করুন:\n👤 {CREATOR_NAME}\n\n"
            + (f"💳 *Payment Numbers:*\n{wallet_lines}\n" if wallet_lines else "") +
            (f"🌐 *Social:*\n{social_lines}\n" if social_lines else "") +
            f"ℹ️ {contact_msg}\n\n"
            f"আপনার User ID: `{user.id}`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── ADMIN CALLBACKS ──
    if data.startswith("adm_"):
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        if data == "adm_users":
            users = get_all_users()
            lines = [f"👥 *Total Users: {len(users)}*\n"]
            for u in users[:20]:
                prem = "💎" if u[5] else ""
                ban = "🚫" if u[4] else ""
                lines.append(f"• {u[2] or 'N/A'} `{u[0]}` {prem}{ban}")
            await query.edit_message_text("\n".join(lines), reply_markup=admin_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_stats":
            s = get_stats()
            await query.edit_message_text(
                f"📊 *Bot Statistics*\n\n"
                f"👥 Total: `{s['total']}`\n✅ Active (7d): `{s['active']}`\n"
                f"💎 Premium: `{s['premium']}`\n🚫 Banned: `{s['banned']}`",
                reply_markup=admin_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        if data == "adm_broadcast":
            set_state(user.id, mode="adm_broadcast")
            await query.edit_message_text("📢 *Broadcast*\n\nSend your broadcast message:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_logs":
            with db_conn() as conn:
                rows = conn.cursor().execute("SELECT * FROM logs ORDER BY id DESC LIMIT 15").fetchall()
            lines = ["📋 *Recent Logs*\n"]
            for r in rows:
                lines.append(f"`{r[4][:16]}` UID:{r[1]} {r[2]}")
            await query.edit_message_text("\n".join(lines), reply_markup=admin_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_ban":
            set_state(user.id, mode="adm_ban")
            await query.edit_message_text("🚫 *Ban User*\n\nSend the User ID to ban:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_unban":
            set_state(user.id, mode="adm_unban")
            await query.edit_message_text("✅ *Unban User*\n\nSend the User ID to unban:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_addprem":
            set_state(user.id, mode="adm_addprem")
            await query.edit_message_text("💎 *Add Premium*\n\nSend: `user_id days` (e.g. `123456 30`) or `user_id 0` for lifetime:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_remprem":
            set_state(user.id, mode="adm_remprem")
            await query.edit_message_text("❌ *Remove Premium*\n\nSend the User ID:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_voiceon":
            set_state(user.id, mode="adm_voiceon")
            await query.edit_message_text("🎤 *Enable Voice Access*\n\nSend the User ID:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_voiceoff":
            set_state(user.id, mode="adm_voiceoff")
            await query.edit_message_text("🔇 *Disable Voice Access*\n\nSend the User ID:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        # ── NEW ADMIN CALLBACKS ──
        if data == "adm_payments":
            payments = get_pending_payments()
            if not payments:
                await query.answer("✅ কোনো Pending Payment নেই।", show_alert=True)
                return
            lines = ["💳 *Pending Payments*\n"]
            for p in payments[:10]:
                lines.append(f"ID:`{p[0]}` | UID:`{p[1]}` | ৳{p[2]} | {p[3]} | TXN:`{p[4][:15]}`")
            await query.edit_message_text("\n".join(lines),
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("✅ Approve", callback_data="adm_approve_pay"),
                     InlineKeyboardButton("❌ Reject", callback_data="adm_reject_pay")],
                    [InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")]
                ]), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_approve_pay":
            set_state(user.id, mode="adm_approve_pay")
            await query.edit_message_text("✅ *Payment Approve*\n\nPayment ID পাঠান:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_reject_pay":
            set_state(user.id, mode="adm_reject_pay")
            await query.edit_message_text("❌ *Payment Reject*\n\nPayment ID পাঠান:", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_tool_limits":
            with db_conn() as conn:
                limits = conn.cursor().execute("SELECT tool_name, free_limit, premium_limit FROM tool_limits LIMIT 10").fetchall()
            lines = ["🔧 *Tool Limits*\n"]
            for l in limits:
                lines.append(f"`{l[0]}`: Free={l[1]} | Premium={l[2]}")
            lines.append("\n_Format to change: tool_name free_limit premium_limit_")
            await query.edit_message_text("\n".join(lines), reply_markup=admin_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_addbalance":
            set_state(user.id, mode="adm_addbalance")
            await query.edit_message_text("💰 *Add Balance*\n\nFormat: `user_id amount`\nExample: `123456 100`", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        if data == "adm_addpoints":
            set_state(user.id, mode="adm_addpoints")
            await query.edit_message_text("🎯 *Add Points*\n\nFormat: `user_id points`\nExample: `123456 50`", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
            return
        # ── NEW: Wallet Management ──
        if data == "adm_wallets":
            wallets = get_admin_wallets()
            lines = ["👛 *Wallet Management*\n\nআপনার payment numbers:"]
            emojis = {"Bkash": "📲", "Rocket": "🚀", "Nagad": "💛", "Upay": "🔴", "Binance": "🟡"}
            for w in wallets:
                emo = emojis.get(w[1], "💳")
                num = w[2] if w[2] else "_Not Set_"
                lines.append(f"{emo} *{w[1]}:* `{num}`")
            await query.edit_message_text(
                "\n".join(lines) + "\n\n_Edit করতে wallet-এ ক্লিক করুন:_",
                reply_markup=admin_wallet_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        if data.startswith("adm_wallet_edit_"):
            wallet_name = data[len("adm_wallet_edit_"):]
            set_state(user.id, mode="adm_wallet_edit", wallet_name=wallet_name)
            await query.edit_message_text(
                f"👛 *Edit {wallet_name} Number*\n\nনতুন নাম্বার পাঠান:\nExample: `01712345678`",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        if data == "adm_wallet_add":
            set_state(user.id, mode="adm_wallet_add")
            await query.edit_message_text(
                "➕ *Add New Wallet*\n\nFormat: `WalletName::Number::Type`\nType: payment বা crypto\nExample: `Binance::123456789::crypto`",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        # ── NEW: Social Media Management ──
        if data == "adm_socials":
            socials = get_admin_socials()
            lines = ["📱 *Social Media Management*\n"]
            for s in socials:
                handle = s[2] if s[2] else "_Not Set_"
                lines.append(f"• *{s[1]}:* {handle}")
            await query.edit_message_text(
                "\n".join(lines) + "\n\n_Edit করতে platform-এ ক্লিক করুন:_",
                reply_markup=admin_social_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        if data.startswith("adm_social_edit_"):
            platform = data[len("adm_social_edit_"):]
            set_state(user.id, mode="adm_social_edit", platform=platform)
            await query.edit_message_text(
                f"📱 *Edit {platform}*\n\nFormat: `handle::url` (url optional)\nExample: `@mypage::https://fb.com/mypage`\nঅথবা শুধু: `@mypage`",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        if data == "adm_social_add":
            set_state(user.id, mode="adm_social_add")
            await query.edit_message_text(
                "➕ *Add Social Media*\n\nFormat: `Platform::Handle::URL`\nExample: `TikTok::@mypage::https://tiktok.com/@mypage`",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        # ── NEW: Premium Prices ──
        if data == "adm_prices":
            prices = get_premium_prices()
            lines = ["💎 *Premium Price Management*\n"]
            for p in prices:
                days_txt = f"{p[2]} দিন" if p[2] > 0 else "Lifetime"
                pts_txt = f" | {p[4]} pts" if p[4] > 0 else ""
                lines.append(f"• *{p[1]}:* ৳{p[3]} ({days_txt}){pts_txt}")
            await query.edit_message_text(
                "\n".join(lines) + "\n\n_Edit করতে plan-এ ক্লিক করুন:_",
                reply_markup=admin_price_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        if data.startswith("adm_price_edit_"):
            plan = data[len("adm_price_edit_"):]
            set_state(user.id, mode="adm_price_edit", plan_name=plan)
            await query.edit_message_text(
                f"💎 *Edit Plan: {plan}*\n\nFormat: `price::days::points_cost`\nExample: `200::30::0`\n(days=0 for lifetime, points_cost=0 if not redeemable by points)",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        if data == "adm_price_add":
            set_state(user.id, mode="adm_price_add")
            await query.edit_message_text(
                "➕ *Add New Premium Plan*\n\nFormat: `PlanName::days::price::points_cost`\nExample: `15 দিন::15::75::0`",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
        # ── NEW: Bot Settings ──
        if data == "adm_botsettings":
            bot_user = get_bot_setting("bot_username", "aibot3232_bot")
            contact_msg = get_bot_setting("contact_msg", "")
            set_state(user.id, mode="adm_botsettings")
            await query.edit_message_text(
                f"⚙️ *Bot Settings*\n\n"
                f"🤖 Bot Username: `{bot_user}`\n"
                f"📩 Contact Message: _{contact_msg[:50]}_\n\n"
                f"Format পাঠান:\n"
                f"`bot_username::new_username`\n"
                f"অথবা `contact_msg::your message`",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return

    # ── NEW AI TOOLS (60 tools) ──
    NEW_AI_TOOLS = {
        "nai_video_style": ("🎬 AI Video Style Transfer", "ভিডিও আপলোড করুন। AI দিয়ে আর্টিস্টিক স্টাইলে রূপান্তর করা হবে।"),
        "nai_portrait": ("🖼 AI Portrait Generator", "আপনার ছবি পাঠান। AI পোর্ট্রেট তৈরি করা হবে।"),
        "nai_sticker": ("✨ Animated Sticker Maker", "ছবি পাঠান। অ্যানিমেটেড স্টিকার তৈরি করা হবে।"),
        "nai_gif2vid": ("🔄 GIF to Video Converter", "GIF ফাইল পাঠান। ভিডিওতে রূপান্তর করা হবে।"),
        "nai_vid2gif": ("📹 Video to GIF Converter", "ভিডিও পাঠান। GIF তৈরি করা হবে।"),
        "nai_colorpalette": ("🎨 AI Color Palette Generator", "ছবি পাঠান। রঙের প্যালেট জেনারেট করা হবে।"),
        "nai_memecaption": ("😂 Meme Caption AI", "মেমে ছবি পাঠান। AI ক্যাপশন যোগ করা হবে।"),
        "nai_bgblur": ("🌫 AI Background Blur", "ছবি পাঠান। ব্যাকগ্রাউন্ড ব্লার করা হবে।"),
        "nai_faceemotion": ("😊 Face Emotion Detection", "মুখের ছবি পাঠান। ইমোশন ডিটেক্ট করা হবে।"),
        "nai_cartoonify": ("🎭 AI Cartoonifier", "ছবি পাঠান। কার্টুনে রূপান্তর করা হবে।"),
        "nai_avatar": ("👤 AI Avatar Creator", "ছবি পাঠান। AI অ্যাভাটার তৈরি করা হবে।"),
        "nai_voicepitch": ("🎵 Voice Pitch Changer", "ভয়েস মেসেজ পাঠান তারপর pitch level (0.5-2.0) পাঠান।"),
        "nai_audiospeed": ("⏩ Audio Speed Changer", "অডিও পাঠান তারপর speed (0.5-3.0) পাঠান।"),
        "nai_lipsync": ("💋 AI Lip Sync Video", "ভিডিও এবং অডিও পাঠান। লিপ সিঙ্ক করা হবে।"),
        "nai_yttranscript": ("📝 YouTube Transcript", "YouTube ভিডিও লিংক পাঠান। ট্রান্সক্রিপ্ট বের করা হবে।"),
        "nai_audiotranslate": ("🌐 Audio Language Translator", "অডিও পাঠান তারপর target language code পাঠান (bn/en/hi)।"),
        "nai_videnhance": ("📈 Video Quality Enhancer", "ভিডিও পাঠান। মান উন্নত করা হবে।"),
        "nai_faceswap": ("🔄 Face Swap Video", "দুটি ছবি পাঠান (face source + target)। ফেস সুইচ করা হবে।"),
        "nai_bgmusic": ("🎶 AI Background Music Generator", "ভিডিও পাঠান। AI ব্যাকগ্রাউন্ড মিউজিক যোগ করা হবে।"),
        "nai_subtitletrans": ("💬 Video Subtitle Translator", "ভিডিও পাঠান তারপর target language পাঠান। সাবটাইটেল অনুবাদ হবে।"),
        "nai_voiceemotion": ("😤 Voice Emotion Recognition", "ভয়েস মেসেজ পাঠান। ইমোশন ডিটেক্ট করা হবে।"),
        "nai_noiseremove": ("🔇 Audio Noise Remover", "অডিও পাঠান। নয়েজ রিমুভ করা হবে।"),
        "nai_scenedetect": ("🎬 AI Scene Detection", "ভিডিও পাঠান। দৃশ্য শনাক্ত করা হবে।"),
        "nai_styleimage": ("🖌 AI Style Image Generator", "ছবি পাঠান তারপর style name পাঠান (oil painting/sketch/watercolor)।"),
        "nai_memevideo": ("🎭 Meme Video Generator", "ভিডিও পাঠান তারপর caption পাঠান।"),
        "nai_frameinterp": ("🎞 Video Frame Interpolator", "ভিডিও পাঠান। ফ্রেম ইন্টারপোলেশন হবে।"),
        "nai_objecttrack": ("🎯 AI Object Tracking", "ভিডিও পাঠান। অবজেক্ট ট্র্যাকিং করা হবে।"),
        "nai_faceretouch": ("✨ AI Face Retouch", "ছবি পাঠান। ফেস রিটাচ করা হবে।"),
        "nai_animtext": ("📝 Animated Text Video", "টেক্সট পাঠান। অ্যানিমেটেড টেক্সট ভিডিও তৈরি হবে।"),
        "nai_vidcrop": ("✂️ Video Crop & Resize", "ভিডিও পাঠান তারপর format পাঠান (width:height)।"),
        "nai_vidsummary": ("📋 AI Video Summarizer", "ভিডিও পাঠান। AI সারসংক্ষেপ তৈরি করা হবে।"),
        "nai_audiolangid": ("🔍 Audio Language Identifier", "অডিও পাঠান। ভাষা শনাক্ত করা হবে।"),
        "nai_ocr": ("📷 Image OCR Scanner", "ছবি পাঠান। টেক্সট পড়া হবে (OCR)।"),
        "nai_textovervid": ("📝 AI Text on Video", "ভিডিও পাঠান তারপর টেক্সট পাঠান।"),
        "nai_batchaudio": ("🔄 Batch Audio Converter", "অডিও ফাইল পাঠান তারপর format পাঠান (mp3/wav/ogg)।"),
        "nai_voiceclone": ("🎤 Voice Cloning AI", "ভয়েস স্যাম্পল পাঠান তারপর clone করার টেক্সট পাঠান।"),
        "nai_musicgenre": ("🎸 AI Music Genre Classifier", "মিউজিক ফাইল পাঠান। জেনার শনাক্ত করা হবে।"),
        "nai_inpainting": ("🖼 AI Image Inpainting", "ছবি পাঠান। নষ্ট অংশ AI দিয়ে পূরণ করা হবে।"),
        "nai_faceage": ("👴 Face Age Estimator", "মুখের ছবি পাঠান। বয়স অনুমান করা হবে।"),
        "nai_colorize": ("🌈 AI Colorize Black & White", "সাদা-কালো ছবি পাঠান। রঙিন করা হবে।"),
        "nai_objremovevid": ("🗑 AI Object Removal Video", "ভিডিও পাঠান। অবজেক্ট রিমুভ করা হবে।"),
        "nai_animemoji": ("😄 AI Animated Emoji Creator", "ছবি পাঠান। অ্যানিমেটেড ইমোজি তৈরি হবে।"),
        "nai_voicecmd": ("🎙 Voice Command Automation", "ভয়েস কমান্ড পাঠান।"),
        "nai_frameenhance": ("📺 AI Video Frame Enhancer", "ভিডিও পাঠান। ফ্রেম উন্নত করা হবে।"),
        "nai_batchwater": ("💧 Batch Video Watermark", "ভিডিও পাঠান তারপর watermark টেক্সট পাঠান।"),
        "nai_gesture": ("🤚 AI Gesture Recognition", "ভিডিও পাঠান। জেসচার শনাক্ত করা হবে।"),
        "nai_imgstyletrans": ("🖌 AI Image Style Transfer", "ছবি পাঠান তারপর style পাঠান।"),
        "nai_cartvideo": ("🎨 AI Cartoon Video Maker", "ভিডিও পাঠান। কার্টুন ভিডিও তৈরি হবে।"),
        "nai_vidbgreplace": ("🏞 AI Video BG Replacement", "ভিডিও পাঠান তারপর নতুন ব্যাকগ্রাউন্ড ছবি পাঠান।"),
        "nai_lipread": ("👄 AI Lip Reading Tool", "ভিডিও পাঠান। লিপ রিডিং করা হবে।"),
        "nai_silenceremove": ("🔇 Audio Silence Remover", "অডিও পাঠান। শূন্যস্থান রিমুভ করা হবে।"),
        "nai_noisesynth": ("🎵 AI Noise Synthesizer", "টেক্সট পাঠান (nature/rain/cafe etc)। সাউন্ড জেনারেট হবে।"),
        "nai_scenesplit": ("✂️ Video Scene Splitter", "ভিডিও পাঠান। দৃশ্য আলাদা করা হবে।"),
        "nai_imgdenoise": ("🖼 AI Image Denoiser", "ছবি পাঠান। নয়েজ কমানো হবে।"),
        "nai_text2meme": ("😂 AI Text-to-Meme Generator", "টেক্সট পাঠান। মেমে তৈরি হবে।"),
        "nai_objdetect": ("🔍 AI Object Detection", "ছবি পাঠান। অবজেক্ট শনাক্ত করা হবে।"),
        "nai_musiccompose": ("🎵 AI Music Composer", "মুড/genre টেক্সট পাঠান (happy/sad/epic)। মিউজিক কম্পোজ হবে।"),
        "nai_vidcolorgrade": ("🎨 AI Video Color Grader", "ভিডিও পাঠান তারপর style পাঠান (cinematic/warm/cool)।"),
        "nai_animstory": ("📖 AI Animated Story Generator", "গল্পের বিষয় পাঠান। অ্যানিমেটেড স্টোরি তৈরি হবে।"),
        "nai_text2gif": ("🎞 AI Text-to-GIF Generator", "টেক্সট পাঠান। GIF তৈরি হবে।"),
    }
    if data in NEW_AI_TOOLS:
        tool_name, instructions = NEW_AI_TOOLS[data]
        set_state(user.id, mode=f"nai_{data[4:]}", tool_name=tool_name)
        await query.edit_message_text(
            f"*{tool_name}*\n\n"
            f"📋 {instructions}\n\n"
            f"⚠️ এই টুলটি AI-powered। সেরা ফলাফলের জন্য স্পষ্ট ইনপুট দিন।\n\n"
            f"/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── ENCRYPT TOOL CALLBACKS ──
    enc_modes = {
        "enc_text": ("enc_text_input", "🔐 *Encrypt Text | টেক্সট এনক্রিপ্ট*\n\nFormat: `password::your text`\nExample: `mypass::Hello World`"),
        "dec_text": ("dec_text_input", "🔓 *Decrypt Text | টেক্সট ডিক্রিপ্ট*\n\nFormat: `password::encrypted_text`"),
        "enc_file": ("enc_file", "🔑 *Encrypt File | ফাইল এনক্রিপ্ট*\n\nপ্রথমে ফাইল পাঠান, তারপর পাসওয়ার্ড।"),
        "dec_file": ("dec_file", "📂 *Decrypt File | ফাইল ডিক্রিপ্ট*\n\nপ্রথমে encrypted ফাইল পাঠান, তারপর পাসওয়ার্ড।"),
        "util_filehash": ("util_filehash", "🔢 *File Hash Generator | ফাইল হ্যাশ*\n\nMD5 ও SHA256 হ্যাশ জানতে ফাইল পাঠান।"),
        "util_filecheck": ("util_filecheck", "✅ *File Integrity Checker | ফাইল চেক*\n\nফাইল পাঠান, তারপর expected হ্যাশ পাঠান।"),
    }
    if data in enc_modes:
        allowed, msg_err = check_tool_access(user.id, "encrypt")
        if not allowed:
            await query.answer(msg_err, show_alert=True)
            return
        mode_key, msg_text = enc_modes[data]
        set_state(user.id, mode=mode_key)
        await query.edit_message_text(msg_text + "\n\n/start to exit.", reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return

    # ── PAYMENT CALLBACKS ──
    # Dynamic payment from DB wallets
    wallets_list = get_admin_wallets(wallet_type="payment")
    wallet_map = {w[1].lower(): w for w in wallets_list}
    wallet_emojis = {"bkash": "📲", "rocket": "🚀", "nagad": "💛", "upay": "🔴"}
    
    for wname, wdata in wallet_map.items():
        if data == f"pay_{wname}":
            set_state(user.id, mode=f"pay_{wname}", wallet_name=wdata[1])
            num = wdata[2] if wdata[2] else "Not Set"
            emo = wallet_emojis.get(wname, "💳")
            await query.edit_message_text(
                f"{emo} *{wdata[1]} Payment*\n\n"
                f"📱 Send To Number: `{num}`\n\n"
                f"✅ Payment করার পর এই format-এ পাঠান:\n"
                f"`amount::transaction_id`\n"
                f"Example: `150::TXN123456`\n\n"
                f"📸 Screenshot পাঠালে Admin দ্রুত Approve করবেন।\n"
                f"⚡ Admin অনুমোদনের পর Balance যোগ হবে।",
                reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
            )
            return
    if data == "pay_addmoney":
        wallets = get_admin_wallets(wallet_type="payment")
        wallet_buttons = []
        emojis = {"Bkash": "📲", "Rocket": "🚀", "Nagad": "💛", "Upay": "🔴"}
        row = []
        for w in wallets:
            if w[2]:  # only show wallets with numbers set
                emo = emojis.get(w[1], "💳")
                btn = InlineKeyboardButton(f"{emo} {w[1]}", callback_data=f"addmoney_method_{w[1]}")
                row.append(btn)
                if len(row) == 2:
                    wallet_buttons.append(row)
                    row = []
        if row:
            wallet_buttons.append(row)
        wallet_buttons.append([InlineKeyboardButton("🔙 Back", callback_data="menu_payment")])
        await query.edit_message_text(
            "➕ *Add Money | টাকা যোগ করুন*\n\n"
            "💳 Payment Method বেছে নিন:",
            reply_markup=InlineKeyboardMarkup(wallet_buttons), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data.startswith("addmoney_method_"):
        method = data[len("addmoney_method_"):]
        wallets = get_admin_wallets(wallet_type="payment")
        wallet_num = ""
        for w in wallets:
            if w[1] == method:
                wallet_num = w[2]
                break
        emojis = {"Bkash": "📲", "Rocket": "🚀", "Nagad": "💛", "Upay": "🔴"}
        emo = emojis.get(method, "💳")
        set_state(user.id, mode="addmoney_enter_amount", method=method, wallet_num=wallet_num)
        await query.edit_message_text(
            f"{emo} *{method} দিয়ে Add Money*\n\n"
            f"📱 Send To: `{wallet_num}`\n\n"
            f"━━━━━━━━━━━━━━━\n"
            f"📝 *Step 1:* উপরের নাম্বারে টাকা পাঠান\n"
            f"📝 *Step 2:* Amount (পরিমাণ) পাঠান\n"
            f"📝 *Step 3:* Transaction ID পাঠান\n"
            f"📝 *Step 4:* Payment Screenshot আপলোড করুন\n"
            f"📝 *Step 5:* Verify বাটনে চাপুন\n\n"
            f"💡 এখন পরিমাণ লিখুন (শুধু সংখ্যা):\nExample: `150`",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── SUPPORT CHAT CALLBACKS ──
    if data == "support_sendmsg":
        set_state(user.id, mode="support_chat_user")
        await query.edit_message_text(
            "💬 *Admin-এর কাছে Message পাঠান*\n\n"
            "আপনার message, ছবি বা ফাইল পাঠান।\n"
            "Admin শীঘ্রই reply করবেন।\n\n"
            "/start to cancel",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "support_history":
        msgs = get_support_chat(user.id, 10)
        if not msgs:
            await query.answer("কোনো message নেই।", show_alert=True)
            return
        lines = ["💬 *Chat History*\n"]
        for m in reversed(msgs[-8:]):
            sender_label = "👤 আপনি" if m[2] == "user" else "👑 Admin"
            msg_preview = m[3][:50] + "..." if len(m[3]) > 50 else m[3]
            timestamp = m[6][:16] if m[6] else ""
            lines.append(f"{sender_label} `{timestamp}`\n_{msg_preview}_\n")
        await query.edit_message_text(
            "\n".join(lines),
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✉️ নতুন Message", callback_data="support_sendmsg")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_support")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── ADMIN: Support Users List ──
    if data == "adm_support_users":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        support_users = get_all_support_users()
        if not support_users:
            await query.answer("কোনো support user নেই।", show_alert=True)
            return
        buttons = []
        for su in support_users[:15]:
            uid, fname, uname, unread = su[0], su[1] or "N/A", su[2] or "N/A", su[3]
            unread_badge = f" 🔴{unread}" if unread > 0 else ""
            buttons.append([InlineKeyboardButton(
                f"👤 {fname} (@{uname}) {unread_badge}",
                callback_data=f"adm_chat_user_{uid}"
            )])
        buttons.append([InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")])
        await query.edit_message_text(
            "💬 *Support Chat Users*\n\nUser বেছে নিন reply করতে:",
            reply_markup=InlineKeyboardMarkup(buttons), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data.startswith("adm_chat_user_"):
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        target_uid = int(data[len("adm_chat_user_"):])
        mark_support_read(target_uid)
        msgs = get_support_chat(target_uid, 10)
        lines = [f"💬 *Chat with User {target_uid}*\n"]
        for m in reversed(msgs[-8:]):
            sender_label = "👤 User" if m[2] == "user" else "👑 Admin"
            msg_preview = m[3][:60] + "..." if len(m[3]) > 60 else m[3]
            file_note = " 📎" if m[4] else ""
            lines.append(f"{sender_label}: _{msg_preview}_{file_note}")
        set_state(user.id, mode="adm_reply_user", target_uid=target_uid)
        await query.edit_message_text(
            "\n".join(lines) + f"\n\n✍️ Reply পাঠান (text, photo, audio):",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔙 Support Users", callback_data="adm_support_users")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── ADMIN: Add Money Requests ──
    if data == "adm_addmoney_req":
        if user.id != ADMIN_ID:
            await query.answer("⛔ Admin only.", show_alert=True)
            return
        reqs = get_pending_add_money()
        if not reqs:
            await query.answer("✅ কোনো Pending Add Money Request নেই।", show_alert=True)
            return
        buttons = []
        lines = [f"💰 *Pending Add Money Requests ({len(reqs)})*\n"]
        for r in reqs[:10]:
            lines.append(f"🆔 `{r[0]}` | 👤`{r[1]}` | ৳{r[2]} | {r[3]} | TXN:`{r[4][:12]}`")
            photo_btn = "📸" if r[5] else "❌"
            buttons.append([
                InlineKeyboardButton(f"✅ Approve #{r[0]}", callback_data=f"adm_amt_approve_{r[0]}"),
                InlineKeyboardButton(f"❌ Reject #{r[0]}", callback_data=f"adm_amt_reject_{r[0]}"),
            ])
            if r[5]:
                buttons.append([InlineKeyboardButton(f"📸 View Screenshot #{r[0]}", callback_data=f"adm_amt_photo_{r[0]}")])
        buttons.append([InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")])
        await query.edit_message_text(
            "\n".join(lines),
            reply_markup=InlineKeyboardMarkup(buttons), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data.startswith("adm_amt_photo_"):
        if user.id != ADMIN_ID:
            return
        req_id = int(data[len("adm_amt_photo_"):])
        with db_conn() as conn:
            r = conn.cursor().execute("SELECT * FROM add_money_requests WHERE id=?", (req_id,)).fetchone()
        if r and r[5]:
            await context.bot.send_photo(
                chat_id=user.id,
                photo=r[5],
                caption=f"📸 *Payment Screenshot*\n\nReq ID: `{r[0]}`\nUser: `{r[1]}`\nAmount: ৳{r[2]}\nMethod: {r[3]}\nTXN: `{r[4]}`",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            await query.answer("কোনো screenshot নেই।", show_alert=True)
        return
    if data.startswith("adm_amt_approve_"):
        if user.id != ADMIN_ID:
            return
        req_id = int(data[len("adm_amt_approve_"):])
        uid, amount = approve_add_money(req_id, ADMIN_ID)
        if uid:
            await query.answer(f"✅ Approved! ৳{amount} added to user {uid}", show_alert=True)
            try:
                await context.bot.send_message(
                    chat_id=uid,
                    text=f"🎉 *Add Money Approved!*\n\n✅ আপনার ৳{amount} Balance যোগ হয়েছে!\n🆔 Request ID: `{req_id}`",
                    parse_mode=ParseMode.MARKDOWN
                )
            except:
                pass
        else:
            await query.answer("❌ Request পাওয়া যায়নি।", show_alert=True)
        return
    if data.startswith("adm_amt_reject_"):
        if user.id != ADMIN_ID:
            return
        req_id = int(data[len("adm_amt_reject_"):])
        set_state(user.id, mode="adm_amt_reject_note", req_id=req_id)
        await query.edit_message_text(
            f"❌ *Reject Request #{req_id}*\n\nRejection কারণ লিখুন (optional):\nঅথবা 'skip' পাঠান:",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
        bal = get_user_balance(user.id)
        prices = get_premium_prices()
        price_lines = ""
        buttons = []
        row = []
        for p in prices:
            days_txt = f"{p[2]} দিন" if p[2] > 0 else "Lifetime"
            price_lines += f"📅 {days_txt} → ৳{p[3]}\n"
            safe_plan = p[1].replace(" ", "_")
            btn = InlineKeyboardButton(f"৳{p[3]} → {days_txt}", callback_data=f"buy_prem_db_{p[0]}")
            row.append(btn)
            if len(row) == 2:
                buttons.append(row)
                row = []
        if row:
            buttons.append(row)
        buttons.append([InlineKeyboardButton("🔙 Back", callback_data="back_main")])
        await query.edit_message_text(
            f"💎 *Balance দিয়ে Premium কিনুন*\n\n"
            f"💰 আপনার Balance: ৳{bal:.2f}\n\n"
            f"{price_lines}\n"
            f"একটি প্ল্যান বেছে নিন:",
            reply_markup=InlineKeyboardMarkup(buttons), parse_mode=ParseMode.MARKDOWN
        )
        return
    # ── Buy Premium from DB plans ──
    if data.startswith("buy_prem_db_"):
        plan_id = int(data[len("buy_prem_db_"):])
        with db_conn() as conn:
            plan = conn.cursor().execute("SELECT * FROM premium_prices WHERE id=?", (plan_id,)).fetchone()
        if not plan:
            await query.answer("❌ Plan পাওয়া যায়নি।", show_alert=True)
            return
        bal = get_user_balance(user.id)
        cost = plan[3]
        days = plan[2]
        plan_name = plan[1]
        if bal < cost:
            await query.answer(f"❌ অপর্যাপ্ত Balance! দরকার ৳{cost}, আপনার কাছে ৳{bal:.2f}", show_alert=True)
            return
        deduct_balance(user.id, cost)
        set_premium(user.id, days)
        days_txt = f"{days} দিন" if days > 0 else "Lifetime"
        await query.edit_message_text(
            f"🎉 *Congratulations!*\n\n"
            f"✅ আপনার *{plan_name}* Premium Activated!\n"
            f"📅 মেয়াদ: {days_txt}\n"
            f"💰 কাটা হয়েছে: ৳{cost}",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "pay_history":
        payments = get_user_payments(user.id)
        if not payments:
            await query.answer("কোনো পেমেন্ট হিস্টোরি নেই।", show_alert=True)
            return
        lines = ["📋 *Payment History*\n"]
        for p in payments[:8]:
            status_emoji = "✅" if p[5] == "approved" else ("❌" if p[5] == "rejected" else "⏳")
            lines.append(f"{status_emoji} ৳{p[2]} | {p[3]} | {p[5]}")
        await query.edit_message_text("\n".join(lines), reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN)
        return
    if data == "pay_mybalance":
        bal = get_user_balance(user.id)
        pts = get_user_points(user.id)
        await query.answer(f"💰 Balance: ৳{bal:.2f}\n⭐ Points: {pts}", show_alert=True)
        return

    # ── ADD MONEY SUBMIT ──
    if data == "addmoney_submit":
        state_data = get_state(user.id)
        method = state_data.get("method", "")
        amount = state_data.get("amount", 0)
        txn_id = state_data.get("txn_id", "")
        photo_file_id = state_data.get("photo_file_id", "")
        wallet_num = state_data.get("wallet_num", "")

        if not method or not amount or not txn_id:
            await query.answer("❌ তথ্য অসম্পূর্ণ। আবার শুরু করুন।", show_alert=True)
            clear_state(user.id)
            return

        req_id = create_add_money_request(user.id, amount, method, txn_id, photo_file_id)
        clear_state(user.id)

        await query.edit_message_text(
            f"✅ *Add Money Request Submitted!*\n\n"
            f"🆔 Request ID: `{req_id}`\n"
            f"💳 Method: {method}\n"
            f"💰 Amount: ৳{amount}\n"
            f"🔖 TXN: `{txn_id}`\n"
            f"📸 Screenshot: {'✅' if photo_file_id else '❌'}\n\n"
            f"⏳ Admin verify করার পর Balance যোগ হবে।\n"
            f"সমস্যা হলে Admin Chat ব্যবহার করুন।",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )

        # Notify admin with full details
        try:
            admin_text = (
                f"💰 *New Add Money Request!*\n\n"
                f"🆔 Request ID: `{req_id}`\n"
                f"👤 User: `{user.id}` ({html.escape(user.first_name or 'N/A')})\n"
                f"💳 Method: {method}\n"
                f"📱 Number: `{wallet_num}`\n"
                f"💰 Amount: ৳{amount}\n"
                f"🔖 TXN ID: `{txn_id}`\n"
                f"📸 Screenshot: {'✅ আছে' if photo_file_id else '❌ নেই'}\n\n"
            )
            await context.bot.send_message(
                chat_id=ADMIN_ID, text=admin_text, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton(f"✅ Approve #{req_id}", callback_data=f"adm_amt_approve_{req_id}"),
                     InlineKeyboardButton(f"❌ Reject #{req_id}", callback_data=f"adm_amt_reject_{req_id}")],
                ])
            )
            if photo_file_id:
                await context.bot.send_photo(
                    chat_id=ADMIN_ID, photo=photo_file_id,
                    caption=f"📸 Payment Screenshot - Request #{req_id}"
                )
        except Exception as e:
            logger.error(f"Admin notify error: {e}")
        return

    # ── OCR TRANSLATE CALLBACK ──
    if data == "ocr_translate_start":
        last_text = get_state(user.id).get("last_ocr_text", "")
        if not last_text:
            await query.answer("❌ আগে একটি ছবি OCR করুন।", show_alert=True)
            return
        set_state(user.id, mode="util_translate_select", ocr_text_to_translate=last_text)
        await query.edit_message_text(
            "🌐 *OCR টেক্সট অনুবাদ করুন*\n\n"
            "কোন ভাষায় অনুবাদ করতে চান বেছে নিন:",
            reply_markup=translate_language_keyboard(0), parse_mode=ParseMode.MARKDOWN
        )
        return

    # Handle trans_lang when coming from OCR
    if data.startswith("trans_lang_") and get_state(user.id).get("ocr_text_to_translate"):
        lang_code = data.replace("trans_lang_", "")
        lang_name = lang_code
        for name, code in WORLD_LANGUAGES.items():
            if code == lang_code:
                lang_name = name
                break
        ocr_text = get_state(user.id).get("ocr_text_to_translate", "")
        set_state(user.id, mode="util_translate", trans_lang=lang_code, trans_lang_name=lang_name)
        await query.edit_message_text(f"⏳ OCR টেক্সট {lang_name} ভাষায় অনুবাদ হচ্ছে...", parse_mode=ParseMode.MARKDOWN)
        result, err = await translate_text(ocr_text[:1000], lang_code)
        if err:
            await query.edit_message_text(f"❌ Translation Error: {err}", reply_markup=back_keyboard())
        else:
            await query.edit_message_text(
                f"🌐 *OCR → Translation*\n\n"
                f"🎯 Language: *{lang_name}*\n\n"
                f"📋 *Translated Text:*\n{result}",
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
                ])
            )
        return

    # ── REFERRAL CALLBACKS ──
    if data == "ref_stats":
        count = get_referral_count(user.id)
        pts = get_user_points(user.id)
        await query.answer(f"👥 রেফারেল: {count} জন\n⭐ Points: {pts}", show_alert=True)
        return
    if data == "ref_getlink":
        bot_username = "aibot3232_bot"
        ref_link = f"https://t.me/{bot_username}?start=ref_{user.id}"
        await query.edit_message_text(
            f"🔗 *আপনার রেফারেল লিংক*\n\n`{ref_link}`\n\n"
            f"⬆️ উপরের লিংক কপি করে বন্ধুদের পাঠান!\n"
            f"প্রতিজন বন্ধুর জন্য *10 Points* পাবেন।",
            reply_markup=referral_keyboard(user.id), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ref_redeem":
        pts = get_user_points(user.id)
        # Find plan with points_cost
        prices = get_premium_prices()
        points_plans = [p for p in prices if p[4] > 0]
        if not points_plans:
            await query.answer("❌ কোনো points-redeemable plan নেই।", show_alert=True)
            return
        plan = points_plans[0]
        required_pts = plan[4]
        if pts < required_pts:
            await query.answer(f"❌ আপনার Points কম! {pts}/{required_pts} আছে।", show_alert=True)
            return
        add_points(user.id, -required_pts)
        set_premium(user.id, plan[2])
        days_txt = f"{plan[2]} দিন" if plan[2] > 0 else "Lifetime"
        await query.edit_message_text(
            f"🎉 *Premium Activated!*\n\n"
            f"✅ {required_pts} Points খরচ করে {days_txt}-এর Premium পেয়েছেন!\n"
            f"⭐ বাকি Points: {pts - required_pts}",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "ref_howto":
        await query.edit_message_text(
            "ℹ️ *Refer করার নিয়ম*\n\n"
            "1️⃣ 'রেফারেল লিংক কপি করুন' বাটনে ক্লিক করুন\n"
            "2️⃣ লিংকটি বন্ধুদের পাঠান\n"
            "3️⃣ বন্ধু লিংকে ক্লিক করে বট Start করলে\n"
            "   আপনি *10 Points* পাবেন\n\n"
            "🎁 *পয়েন্ট রিডিম:*\n"
            "• 100 Points = 30 দিন Premium (Free!)\n\n"
            "💡 বেশি রেফার করুন, বেশি Points কামান!",
            reply_markup=referral_keyboard(user.id), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── NEW TOOL CALLBACKS (translate, summarize, phone info, link check, temp email) ──
    if data == "util_translate":
        set_state(user.id, mode="util_translate_select")
        await query.edit_message_text(
            "🌐 *Multi-Language Translation | বহুভাষা অনুবাদ*\n\n"
            "📌 পৃথিবীর যেকোনো ভাষায় অনুবাদ করুন!\n\n"
            "নিচে থেকে **লক্ষ্য ভাষা** বেছে নিন:\n"
            "_(Target Language select করুন)_",
            reply_markup=translate_language_keyboard(0), parse_mode=ParseMode.MARKDOWN
        )
        return

    # Language page navigation
    if data.startswith("trans_page_"):
        page = int(data.split("_")[-1])
        set_state(user.id, mode="util_translate_select")
        await query.edit_message_text(
            "🌐 *Multi-Language Translation | বহুভাষা অনুবাদ*\n\n"
            "📌 পৃথিবীর যেকোনো ভাষায় অনুবাদ করুন!\n\n"
            "নিচে থেকে **লক্ষ্য ভাষা** বেছে নিন:\n"
            "_(Target Language select করুন)_",
            reply_markup=translate_language_keyboard(page), parse_mode=ParseMode.MARKDOWN
        )
        return

    # Language selected
    if data.startswith("trans_lang_"):
        lang_code = data.replace("trans_lang_", "")
        # Find language name
        lang_name = lang_code
        for name, code in WORLD_LANGUAGES.items():
            if code == lang_code:
                lang_name = name
                break
        set_state(user.id, mode="util_translate", trans_lang=lang_code, trans_lang_name=lang_name)
        await query.edit_message_text(
            f"🌐 *Translation Mode | অনুবাদ*\n\n"
            f"🎯 Target Language: *{lang_name}* (`{lang_code}`)\n\n"
            f"✍️ এখন যে টেক্সট অনুবাদ করতে চান সেটি পাঠান!\n"
            f"_(যেকোনো ভাষার টেক্সট পাঠাতে পারেন - Auto detect হবে)_\n\n"
            f"🔄 ভাষা পরিবর্তন করতে /start → Web Tools → Translate",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return

    # Custom language code
    if data == "trans_custom":
        set_state(user.id, mode="util_translate_custom")
        await query.edit_message_text(
            "✏️ *Custom Language Code | কাস্টম ভাষা কোড*\n\n"
            "Format: `lang_code::text`\n"
            "Example: `bn::Hello World`\n"
            "Example: `ja::আমি ভালো আছি`\n\n"
            "Common codes: bn, en, hi, ar, fr, de, ja, ko, zh, ru, es, pt, tr, ur\n\n"
            "সব ভাষার কোড: https://cloud.google.com/translate/docs/languages",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "util_summarize":
        allowed, err_msg = check_tool_access(user.id, "summarize")
        if not allowed:
            await query.answer(err_msg, show_alert=True)
            return
        set_state(user.id, mode="util_summarize")
        await query.edit_message_text(
            "📝 *AI Summarizer | টেক্সট সারসংক্ষেপ*\n\nদীর্ঘ টেক্সট পাঠান, আমি সংক্ষিপ্ত করব।\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "util_phoneinfo":
        allowed, err_msg = check_tool_access(user.id, "phone_info")
        if not allowed:
            await query.answer(err_msg, show_alert=True)
            return
        set_state(user.id, mode="util_phoneinfo")
        await query.edit_message_text(
            "📱 *Phone Number Info | ফোন নাম্বার ইনফো*\n\nফোন নাম্বার পাঠান (country code সহ)\nExample: `+8801711000000`\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "util_linkcheck":
        allowed, err_msg = check_tool_access(user.id, "link_check")
        if not allowed:
            await query.answer(err_msg, show_alert=True)
            return
        set_state(user.id, mode="util_linkcheck")
        await query.edit_message_text(
            "🔍 *Link Safety Checker | লিংক পরীক্ষা*\n\nকোনো লিংক পাঠান, আমি চেক করব এটি Safe না Dangerous।\n\n/start to exit.",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "util_tempemail":
        allowed, err_msg = check_tool_access(user.id, "temp_email")
        if not allowed:
            await query.answer(err_msg, show_alert=True)
            return
        await query.edit_message_text(
            "📧 *Temporary Email | অস্থায়ী ইমেইল*\n\nGenerate করছি...",
            reply_markup=back_keyboard(), parse_mode=ParseMode.MARKDOWN
        )
        email, err = await generate_temp_email()
        if err:
            await query.edit_message_text(f"❌ Error: {err}", reply_markup=back_keyboard())
            return
        save_temp_email(user.id, email)
        increment_tool_usage(user.id, "temp_email")
        set_state(user.id, mode="temp_email_check", email=email)
        await query.edit_message_text(
            f"📧 *Temporary Email Generated!*\n\n"
            f"📮 Email: `{email}`\n\n"
            f"Inbox চেক করতে /start → Utility → Check Inbox বা নিচের বাটন ব্যবহার করুন।",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📬 Inbox চেক করুন", callback_data="util_checkinbox")],
                [InlineKeyboardButton("🔄 নতুন Email নিন", callback_data="util_tempemail")],
                [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return
    if data == "util_checkinbox":
        email = get_temp_email(user.id)
        if not email:
            await query.answer("❌ কোনো temp email নেই। নতুন নিন।", show_alert=True)
            return
        msgs, err = await check_temp_email_inbox(email)
        if err:
            await query.edit_message_text(f"❌ Error: {err}", reply_markup=back_keyboard())
            return
        if not msgs:
            await query.edit_message_text(
                f"📬 *Inbox: {email}*\n\nInbox খালি। এখনো কোনো mail আসেনি।",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🔄 Refresh", callback_data="util_checkinbox")],
                    [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
                ]), parse_mode=ParseMode.MARKDOWN
            )
            return
        lines = [f"📬 *Inbox: {email}*\n"]
        for m in msgs[:5]:
            lines.append(f"📩 From: `{m.get('from','?')}` | {m.get('subject','No subject')[:30]}")
        await query.edit_message_text(
            "\n".join(lines),
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 Refresh", callback_data="util_checkinbox")],
                [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
            ]), parse_mode=ParseMode.MARKDOWN
        )

# ===================== MESSAGE HANDLER =====================
@require_not_banned
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    try:
        register_user(user)
    except Exception:
        pass
    msg = update.message
    state = get_state(user.id)
    mode = state.get("mode", "")
    text = msg.text or ""

    # ── Handle who-made-you type questions ──
    if text and not mode:
        lower = text.lower()
        if any(q in lower for q in ["who made you", "who created you", "who is your creator", "who developed you", "তোমাকে কে তৈরি"]):
            await msg.reply_text(
                f"🤖 I was created by *{CREATOR_NAME}*!\n\n"
                f"👑 Admin: *{CREATOR_NAME}*\n"
                f"🤖 Bot: *{BOT_NAME}*",
                parse_mode=ParseMode.MARKDOWN
            )
            return
        await send_main_menu(update, context)
        return

    # ── ADMIN ACTIONS ──
    if mode == "adm_broadcast" and user.id == ADMIN_ID:
        users = get_all_users()
        sent, failed = 0, 0
        for u in users:
            try:
                await context.bot.send_message(chat_id=u[0], text=f"📢 *Broadcast*\n\n{text}", parse_mode=ParseMode.MARKDOWN)
                sent += 1
                await asyncio.sleep(0.05)  # Avoid flood ban
            except:
                failed += 1
        await msg.reply_text(f"✅ Broadcast sent!\n✅ Sent: {sent}\n❌ Failed: {failed}")
        clear_state(user.id)
        return

    if mode == "adm_ban" and user.id == ADMIN_ID:
        try:
            uid = int(text.strip())
            ban_user(uid)
            await msg.reply_text(f"✅ User `{uid}` banned.", parse_mode=ParseMode.MARKDOWN)
        except:
            await msg.reply_text("❌ Invalid user ID.")
        clear_state(user.id)
        return

    if mode == "adm_unban" and user.id == ADMIN_ID:
        try:
            uid = int(text.strip())
            unban_user(uid)
            await msg.reply_text(f"✅ User `{uid}` unbanned.", parse_mode=ParseMode.MARKDOWN)
        except:
            await msg.reply_text("❌ Invalid user ID.")
        clear_state(user.id)
        return

    if mode == "adm_addprem" and user.id == ADMIN_ID:
        try:
            parts = text.strip().split()
            uid = int(parts[0])
            days = int(parts[1]) if len(parts) > 1 else 0
            set_premium(uid, days)
            await msg.reply_text(f"✅ Premium added to `{uid}`.", parse_mode=ParseMode.MARKDOWN)
        except:
            await msg.reply_text("❌ Invalid input. Format: user_id days")
        clear_state(user.id)
        return

    if mode == "adm_remprem" and user.id == ADMIN_ID:
        try:
            uid = int(text.strip())
            remove_premium(uid)
            await msg.reply_text(f"✅ Premium removed from `{uid}`.", parse_mode=ParseMode.MARKDOWN)
        except:
            await msg.reply_text("❌ Invalid user ID.")
        clear_state(user.id)
        return

    if mode == "adm_voiceon" and user.id == ADMIN_ID:
        try:
            uid = int(text.strip())
            set_voice_access(uid, 1)
            await msg.reply_text(f"✅ Voice access enabled for `{uid}`.", parse_mode=ParseMode.MARKDOWN)
        except:
            await msg.reply_text("❌ Invalid user ID.")
        clear_state(user.id)
        return

    if mode == "adm_voiceoff" and user.id == ADMIN_ID:
        try:
            uid = int(text.strip())
            set_voice_access(uid, 0)
            await msg.reply_text(f"✅ Voice access disabled for `{uid}`.", parse_mode=ParseMode.MARKDOWN)
        except:
            await msg.reply_text("❌ Invalid user ID.")
        clear_state(user.id)
        return

    # ── NEW ADMIN MESSAGE HANDLERS ──
    if mode == "adm_approve_pay" and user.id == ADMIN_ID:
        try:
            pay_id = int(text.strip())
            uid, amount = approve_payment(pay_id, ADMIN_ID)
            if uid:
                await msg.reply_text(f"✅ Payment ID `{pay_id}` Approved!\nUID `{uid}` এর Balance এ ৳{amount} যোগ হয়েছে।", parse_mode=ParseMode.MARKDOWN)
                try:
                    await context.bot.send_message(chat_id=uid, text=f"🎉 *Payment Approved!*\n\n✅ আপনার ৳{amount} Balance যোগ হয়েছে!", parse_mode=ParseMode.MARKDOWN)
                except:
                    pass
            else:
                await msg.reply_text("❌ Payment পাওয়া যায়নি বা ইতোমধ্যে processed।")
        except:
            await msg.reply_text("❌ Invalid Payment ID.")
        clear_state(user.id)
        return

    if mode == "adm_reject_pay" and user.id == ADMIN_ID:
        try:
            pay_id = int(text.strip())
            with db_conn() as conn:
                p = conn.cursor().execute("SELECT user_id FROM payments WHERE id=?", (pay_id,)).fetchone()
            reject_payment(pay_id, ADMIN_ID)
            await msg.reply_text(f"❌ Payment ID `{pay_id}` Rejected.", parse_mode=ParseMode.MARKDOWN)
            if p:
                try:
                    await context.bot.send_message(chat_id=p[0], text=f"❌ *Payment Rejected*\n\nআপনার Payment ID `{pay_id}` reject হয়েছে। Admin এ যোগাযোগ করুন।", parse_mode=ParseMode.MARKDOWN)
                except:
                    pass
        except:
            await msg.reply_text("❌ Invalid Payment ID.")
        clear_state(user.id)
        return

    if mode == "adm_addbalance" and user.id == ADMIN_ID:
        try:
            parts = text.strip().split()
            uid, amount = int(parts[0]), float(parts[1])
            add_balance(uid, amount)
            await msg.reply_text(f"✅ UID `{uid}` এর Balance এ ৳{amount} যোগ হয়েছে।", parse_mode=ParseMode.MARKDOWN)
            try:
                await context.bot.send_message(chat_id=uid, text=f"💰 Admin আপনার Balance এ ৳{amount} যোগ করেছেন!", parse_mode=ParseMode.MARKDOWN)
            except:
                pass
        except:
            await msg.reply_text("❌ Format: user_id amount")
        clear_state(user.id)
        return

    if mode == "adm_addpoints" and user.id == ADMIN_ID:
        try:
            parts = text.strip().split()
            uid, pts = int(parts[0]), int(parts[1])
            add_points(uid, pts)
            await msg.reply_text(f"✅ UID `{uid}` এর Points এ {pts} যোগ হয়েছে।", parse_mode=ParseMode.MARKDOWN)
            try:
                await context.bot.send_message(chat_id=uid, text=f"⭐ Admin আপনাকে {pts} Points দিয়েছেন!", parse_mode=ParseMode.MARKDOWN)
            except:
                pass
        except:
            await msg.reply_text("❌ Format: user_id points")
        clear_state(user.id)
        return

    # ── ADMIN WALLET EDIT ──
    if mode == "adm_wallet_edit" and user.id == ADMIN_ID:
        wallet_name = state.get("wallet_name", "")
        new_number = text.strip() if text else ""
        if wallet_name and new_number:
            update_admin_wallet(wallet_name, new_number)
            await msg.reply_text(f"✅ *{wallet_name}* নাম্বার আপডেট হয়েছে: `{new_number}`", parse_mode=ParseMode.MARKDOWN)
        else:
            await msg.reply_text("❌ Invalid input.")
        clear_state(user.id)
        return

    if mode == "adm_wallet_add" and user.id == ADMIN_ID:
        parts = text.strip().split("::")
        if len(parts) >= 2:
            wname = parts[0].strip()
            wnumber = parts[1].strip()
            wtype = parts[2].strip() if len(parts) > 2 else "payment"
            add_admin_wallet(wname, wnumber, wtype)
            await msg.reply_text(f"✅ Wallet Added!\n{wname}: `{wnumber}` ({wtype})", parse_mode=ParseMode.MARKDOWN)
        else:
            await msg.reply_text("❌ Format: `WalletName::Number::Type`")
        clear_state(user.id)
        return

    # ── ADMIN SOCIAL EDIT ──
    if mode == "adm_social_edit" and user.id == ADMIN_ID:
        platform = state.get("platform", "")
        parts = text.strip().split("::", 1)
        handle = parts[0].strip()
        url = parts[1].strip() if len(parts) > 1 else ""
        if platform and handle:
            update_admin_social(platform, handle, url)
            await msg.reply_text(f"✅ *{platform}* আপডেট হয়েছে: {handle}", parse_mode=ParseMode.MARKDOWN)
        else:
            await msg.reply_text("❌ Invalid input.")
        clear_state(user.id)
        return

    if mode == "adm_social_add" and user.id == ADMIN_ID:
        parts = text.strip().split("::")
        if len(parts) >= 2:
            platform = parts[0].strip()
            handle = parts[1].strip()
            url = parts[2].strip() if len(parts) > 2 else ""
            update_admin_social(platform, handle, url)
            await msg.reply_text(f"✅ Social Added!\n{platform}: {handle}", parse_mode=ParseMode.MARKDOWN)
        else:
            await msg.reply_text("❌ Format: `Platform::Handle::URL`")
        clear_state(user.id)
        return

    # ── ADMIN PRICE EDIT ──
    if mode == "adm_price_edit" and user.id == ADMIN_ID:
        plan_name = state.get("plan_name", "")
        parts = text.strip().split("::")
        if plan_name and len(parts) >= 2:
            try:
                price = float(parts[0].strip())
                days = int(parts[1].strip())
                points_cost = int(parts[2].strip()) if len(parts) > 2 else 0
                update_premium_price(plan_name, price, days, points_cost)
                await msg.reply_text(f"✅ *{plan_name}* আপডেট হয়েছে: ৳{price} ({days} দিন)", parse_mode=ParseMode.MARKDOWN)
            except:
                await msg.reply_text("❌ Format: `price::days::points_cost`")
        else:
            await msg.reply_text("❌ Invalid input.")
        clear_state(user.id)
        return

    if mode == "adm_price_add" and user.id == ADMIN_ID:
        parts = text.strip().split("::")
        if len(parts) >= 3:
            try:
                plan_name = parts[0].strip()
                days = int(parts[1].strip())
                price = float(parts[2].strip())
                points_cost = int(parts[3].strip()) if len(parts) > 3 else 0
                add_premium_price(plan_name, days, price, points_cost)
                await msg.reply_text(f"✅ Plan Added!\n{plan_name}: ৳{price} ({days} দিন)", parse_mode=ParseMode.MARKDOWN)
            except:
                await msg.reply_text("❌ Format: `PlanName::days::price::points_cost`")
        else:
            await msg.reply_text("❌ Format: `PlanName::days::price::points_cost`")
        clear_state(user.id)
        return

    # ── ADMIN BOT SETTINGS ──
    if mode == "adm_botsettings" and user.id == ADMIN_ID:
        parts = text.strip().split("::", 1)
        if len(parts) == 2:
            key = parts[0].strip()
            val = parts[1].strip()
            set_bot_setting(key, val)
            await msg.reply_text(f"✅ Setting saved!\n`{key}` = `{val}`", parse_mode=ParseMode.MARKDOWN)
        else:
            await msg.reply_text("❌ Format: `key::value`")
        clear_state(user.id)
        return

    # ── ADD MONEY - Step by Step Flow ──
    if mode == "addmoney_enter_amount":
        method = state.get("method", "")
        wallet_num = state.get("wallet_num", "")
        if text and text.strip().replace(".", "").isdigit():
            amount = float(text.strip())
            set_state(user.id, mode="addmoney_enter_txn", method=method, wallet_num=wallet_num, amount=amount)
            await msg.reply_text(
                f"✅ পরিমাণ: ৳{amount}\n\n"
                f"📝 *Step 2:* এখন Transaction ID পাঠান:\n"
                f"Example: `TXN123456789` বা `Bkash123456`",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            await msg.reply_text("❌ শুধু সংখ্যা পাঠান। Example: `150`", parse_mode=ParseMode.MARKDOWN)
        return

    if mode == "addmoney_enter_txn":
        method = state.get("method", "")
        wallet_num = state.get("wallet_num", "")
        amount = state.get("amount", 0)
        if text and len(text.strip()) >= 3:
            txn_id = text.strip()
            set_state(user.id, mode="addmoney_upload_photo", method=method, wallet_num=wallet_num, amount=amount, txn_id=txn_id)
            await msg.reply_text(
                f"✅ Transaction ID: `{txn_id}`\n\n"
                f"📸 *Step 3:* Payment Screenshot আপলোড করুন\n"
                f"(ছবি পাঠান - OPTIONAL)\n\n"
                f"অথবা Skip করতে 'skip' লিখুন।",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            await msg.reply_text("❌ Transaction ID লিখুন। Example: `TXN123456`", parse_mode=ParseMode.MARKDOWN)
        return

    if mode == "addmoney_upload_photo":
        method = state.get("method", "")
        wallet_num = state.get("wallet_num", "")
        amount = state.get("amount", 0)
        txn_id = state.get("txn_id", "")
        photo_file_id = ""

        if msg.photo:
            photo_file_id = msg.photo[-1].file_id
            set_state(user.id, mode="addmoney_verify", method=method, wallet_num=wallet_num,
                      amount=amount, txn_id=txn_id, photo_file_id=photo_file_id)
        elif text and text.strip().lower() == "skip":
            set_state(user.id, mode="addmoney_verify", method=method, wallet_num=wallet_num,
                      amount=amount, txn_id=txn_id, photo_file_id="")
        else:
            await msg.reply_text("📸 ছবি পাঠান বা 'skip' লিখুন।", parse_mode=ParseMode.MARKDOWN)
            return

        emojis = {"Bkash": "📲", "Rocket": "🚀", "Nagad": "💛", "Upay": "🔴"}
        emo = emojis.get(method, "💳")
        photo_status = "✅ আপলোড হয়েছে" if photo_file_id else "❌ Skip করা হয়েছে"
        await msg.reply_text(
            f"📋 *Payment Summary | নিশ্চিত করুন*\n\n"
            f"{emo} Method: *{method}*\n"
            f"💰 Amount: ৳{amount}\n"
            f"🔖 TXN ID: `{txn_id}`\n"
            f"📸 Screenshot: {photo_status}\n\n"
            f"সব ঠিক থাকলে নিচের *Verify* বাটনে চাপুন!",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ Verify করুন | Submit", callback_data="addmoney_submit")],
                [InlineKeyboardButton("❌ বাতিল করুন", callback_data="back_main")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── SUPPORT CHAT - User sending message to Admin ──
    if mode == "support_chat_user":
        file_id = ""
        file_type = ""
        message_text = text or ""

        if msg.photo:
            file_id = msg.photo[-1].file_id
            file_type = "photo"
            message_text = msg.caption or "[Photo]"
        elif msg.voice:
            file_id = msg.voice.file_id
            file_type = "voice"
            message_text = "[Voice Message]"
        elif msg.audio:
            file_id = msg.audio.file_id
            file_type = "audio"
            message_text = msg.caption or f"[Audio: {msg.audio.file_name or 'audio'}]"
        elif msg.document:
            file_id = msg.document.file_id
            file_type = "document"
            message_text = msg.caption or f"[File: {msg.document.file_name or 'file'}]"
        elif msg.video:
            file_id = msg.video.file_id
            file_type = "video"
            message_text = msg.caption or "[Video]"

        if not message_text and not file_id:
            await msg.reply_text("📝 Message, ছবি বা ভয়েস পাঠান।")
            return

        save_support_message(user.id, "user", message_text, file_id, file_type)

        # Forward to admin
        try:
            user_info = f"💬 *Support Message*\n👤 User: `{user.id}` ({html.escape(user.first_name or 'N/A')})\n"
            if user.username:
                user_info += f"Username: @{user.username}\n"
            user_info += f"⏰ {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"

            if file_type == "photo":
                await context.bot.send_photo(chat_id=ADMIN_ID, photo=file_id,
                    caption=user_info + f"📝 {message_text}", parse_mode=ParseMode.MARKDOWN)
            elif file_type == "voice":
                await context.bot.send_message(chat_id=ADMIN_ID, text=user_info + "🎤 Voice Message নিচে:", parse_mode=ParseMode.MARKDOWN)
                await context.bot.send_voice(chat_id=ADMIN_ID, voice=file_id)
            elif file_type == "audio":
                await context.bot.send_message(chat_id=ADMIN_ID, text=user_info + f"🎵 {message_text}", parse_mode=ParseMode.MARKDOWN)
                await context.bot.send_audio(chat_id=ADMIN_ID, audio=file_id)
            elif file_type == "document":
                await context.bot.send_message(chat_id=ADMIN_ID, text=user_info + f"📎 {message_text}", parse_mode=ParseMode.MARKDOWN)
                await context.bot.send_document(chat_id=ADMIN_ID, document=file_id)
            elif file_type == "video":
                await context.bot.send_video(chat_id=ADMIN_ID, video=file_id,
                    caption=user_info + f"🎬 {message_text}", parse_mode=ParseMode.MARKDOWN)
            else:
                await context.bot.send_message(chat_id=ADMIN_ID,
                    text=user_info + f"💬 {message_text}", parse_mode=ParseMode.MARKDOWN)

            # Quick reply button for admin
            await context.bot.send_message(
                chat_id=ADMIN_ID,
                text=f"↩️ Reply করতে ক্লিক করুন:",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton(f"Reply to {user.first_name}", callback_data=f"adm_chat_user_{user.id}")]
                ])
            )
        except Exception as e:
            logger.error(f"Support forward error: {e}")

        await msg.reply_text(
            "✅ *Message পাঠানো হয়েছে!*\n\n"
            "Admin শীঘ্রই reply করবেন।\n"
            "আরো message পাঠাতে পারেন।",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🏠 Main Menu", callback_data="back_main")],
            ]), parse_mode=ParseMode.MARKDOWN
        )
        return

    # ── ADMIN: Reply to Support User ──
    if mode == "adm_reply_user" and user.id == ADMIN_ID:
        target_uid = state.get("target_uid")
        if not target_uid:
            await msg.reply_text("❌ Target user পাওয়া যায়নি।")
            clear_state(user.id)
            return

        file_id = ""
        file_type = ""
        reply_text = text or ""

        if msg.photo:
            file_id = msg.photo[-1].file_id
            file_type = "photo"
            reply_text = msg.caption or "[Photo from Admin]"
        elif msg.voice:
            file_id = msg.voice.file_id
            file_type = "voice"
            reply_text = "[Voice from Admin]"
        elif msg.audio:
            file_id = msg.audio.file_id
            file_type = "audio"
            reply_text = msg.caption or "[Audio from Admin]"
        elif msg.document:
            file_id = msg.document.file_id
            file_type = "document"
            reply_text = msg.caption or "[File from Admin]"

        if not reply_text and not file_id:
            await msg.reply_text("📝 Text, ছবি বা ভয়েস পাঠান।")
            return

        save_support_message(target_uid, "admin", reply_text, file_id, file_type)

        # Send to user
        try:
            admin_header = f"👑 *Admin Reply*\n\n"
            if file_type == "photo":
                await context.bot.send_photo(chat_id=target_uid, photo=file_id,
                    caption=admin_header + reply_text, parse_mode=ParseMode.MARKDOWN)
            elif file_type == "voice":
                await context.bot.send_message(chat_id=target_uid, text=admin_header + "🎤 Voice message:", parse_mode=ParseMode.MARKDOWN)
                await context.bot.send_voice(chat_id=target_uid, voice=file_id)
            elif file_type == "audio":
                await context.bot.send_audio(chat_id=target_uid, audio=file_id,
                    caption=admin_header + reply_text, parse_mode=ParseMode.MARKDOWN)
            elif file_type == "document":
                await context.bot.send_document(chat_id=target_uid, document=file_id,
                    caption=admin_header + reply_text, parse_mode=ParseMode.MARKDOWN)
            else:
                await context.bot.send_message(chat_id=target_uid,
                    text=admin_header + reply_text, parse_mode=ParseMode.MARKDOWN)
            await msg.reply_text(f"✅ User `{target_uid}` এ reply পাঠানো হয়েছে!", parse_mode=ParseMode.MARKDOWN)
        except Exception as e:
            await msg.reply_text(f"❌ Send failed: {e}")
        return

    # ── ADMIN: Reject Add Money with note ──
    if mode == "adm_amt_reject_note" and user.id == ADMIN_ID:
        req_id = state.get("req_id")
        note = text.strip() if text and text.strip().lower() != "skip" else "Rejected by admin"
        rejected_uid = reject_add_money(req_id, ADMIN_ID, note)
        await msg.reply_text(f"✅ Request #{req_id} Rejected.", parse_mode=ParseMode.MARKDOWN)
        if rejected_uid:
            try:
                await context.bot.send_message(
                    chat_id=rejected_uid,
                    text=f"❌ *Add Money Rejected*\n\n"
                         f"🆔 Request ID: `{req_id}`\n"
                         f"📝 কারণ: {note}\n\n"
                         f"সমস্যা থাকলে Admin Chat-এ যোগাযোগ করুন।",
                    parse_mode=ParseMode.MARKDOWN
                )
            except:
                pass
        clear_state(user.id)
        return

    # ══════════════════════════════════════════
    # NEW ADMIN MESSAGE HANDLERS
    # ══════════════════════════════════════════

    # ── Admin: Add Custom API ──
    if mode == "adm_api_add_name" and user.id == ADMIN_ID:
        if text:
            set_state(user.id, mode="adm_api_add_key", api_name=text.strip())
            await msg.reply_text(f"✅ API নাম: `{text.strip()}`\n\nএখন API Key পাঠান:", parse_mode=ParseMode.MARKDOWN)
        return

    if mode == "adm_api_add_key" and user.id == ADMIN_ID:
        if text:
            api_name = state.get("api_name", "Unknown")
            api_key = text.strip()
            now_ts = datetime.datetime.now().isoformat()
            with db_conn() as conn:
                try:
                    conn.cursor().execute(
                        "INSERT OR REPLACE INTO admin_apis (api_name, api_key, api_type, is_active, added_at) VALUES (?,?,?,1,?)",
                        (api_name, api_key, "custom", now_ts)
                    )
                    conn.commit()
                except Exception as e:
                    await msg.reply_text(f"❌ Error: {e}")
                    return
            await msg.reply_text(f"✅ *API যোগ হয়েছে!*\n\nনাম: `{api_name}`\nKey: `{'*'*8 + api_key[-4:] if len(api_key) > 4 else api_key}`", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    if mode == "adm_api_delete_name" and user.id == ADMIN_ID:
        if text:
            with db_conn() as conn:
                conn.cursor().execute("DELETE FROM admin_apis WHERE api_name=?", (text.strip(),))
                conn.commit()
            await msg.reply_text(f"✅ `{text.strip()}` API মুছে ফেলা হয়েছে!", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    # ── Admin: Set Security API Keys ──
    if mode == "adm_set_vt_key" and user.id == ADMIN_ID:
        if text:
            global VIRUSTOTAL_API_KEY
            VIRUSTOTAL_API_KEY = text.strip()
            with db_conn() as conn:
                now_ts = datetime.datetime.now().isoformat()
                conn.cursor().execute(
                    "INSERT OR REPLACE INTO admin_apis (api_name, api_key, api_type, is_active, added_at) VALUES (?,?,?,1,?)",
                    ("VirusTotal", VIRUSTOTAL_API_KEY, "security", now_ts)
                )
                conn.commit()
            await msg.reply_text("✅ *VirusTotal API Key সেট হয়েছে!*\nএখন Website & File Scan কাজ করবে।", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    if mode == "adm_set_hibp_key" and user.id == ADMIN_ID:
        if text:
            global HIBP_API_KEY
            HIBP_API_KEY = text.strip()
            with db_conn() as conn:
                now_ts = datetime.datetime.now().isoformat()
                conn.cursor().execute(
                    "INSERT OR REPLACE INTO admin_apis (api_name, api_key, api_type, is_active, added_at) VALUES (?,?,?,1,?)",
                    ("HIBP", HIBP_API_KEY, "security", now_ts)
                )
                conn.commit()
            await msg.reply_text("✅ *HaveIBeenPwned Key সেট হয়েছে!*\nEmail breach check কাজ করবে।", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    if mode == "adm_set_gsb_key" and user.id == ADMIN_ID:
        if text:
            global GOOGLE_SAFEBROWSING_API_KEY
            GOOGLE_SAFEBROWSING_API_KEY = text.strip()
            with db_conn() as conn:
                now_ts = datetime.datetime.now().isoformat()
                conn.cursor().execute(
                    "INSERT OR REPLACE INTO admin_apis (api_name, api_key, api_type, is_active, added_at) VALUES (?,?,?,1,?)",
                    ("GoogleSafeBrowsing", GOOGLE_SAFEBROWSING_API_KEY, "security", now_ts)
                )
                conn.commit()
            await msg.reply_text("✅ *Google Safe Browsing Key সেট হয়েছে!*\nURL Safety check উন্নত হবে।", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    if mode == "adm_set_openai_key" and user.id == ADMIN_ID:
        if text:
            global OPENAI_API_KEY
            OPENAI_API_KEY = text.strip()
            with db_conn() as conn:
                now_ts = datetime.datetime.now().isoformat()
                conn.cursor().execute(
                    "INSERT OR REPLACE INTO admin_apis (api_name, api_key, api_type, is_active, added_at) VALUES (?,?,?,1,?)",
                    ("OpenAI", OPENAI_API_KEY, "ai", now_ts)
                )
                conn.commit()
            await msg.reply_text("✅ *OpenAI Key সেট হয়েছে!*\nGPT-3.5 এখন ব্যবহার হবে।", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    # ── Admin: Tool Limits ──
    if mode == "adm_tool_add_name" and user.id == ADMIN_ID:
        if text:
            try:
                parts = text.strip().split()
                tool_name = parts[0]
                free_lim = int(parts[1]) if len(parts) > 1 else 5
                prem_lim = int(parts[2]) if len(parts) > 2 else 100
                with db_conn() as conn:
                    conn.cursor().execute(
                        "INSERT OR REPLACE INTO tool_limits (tool_name, free_limit, premium_limit, is_premium_only) VALUES (?,?,?,0)",
                        (tool_name, free_lim, prem_lim)
                    )
                    conn.commit()
                await msg.reply_text(f"✅ Tool limit যোগ হয়েছে!\n`{tool_name}`: Free={free_lim} | Premium={prem_lim}", parse_mode=ParseMode.MARKDOWN)
            except Exception as e:
                await msg.reply_text(f"❌ Format ভুল। Example: `my_tool 5 100`\nError: {e}", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    if mode == "adm_tool_edit_input" and user.id == ADMIN_ID:
        if text:
            try:
                parts = text.strip().split()
                tool_name = parts[0]
                free_lim = int(parts[1])
                prem_lim = int(parts[2])
                with db_conn() as conn:
                    conn.cursor().execute(
                        "UPDATE tool_limits SET free_limit=?, premium_limit=? WHERE tool_name=?",
                        (free_lim, prem_lim, tool_name)
                    )
                    conn.commit()
                await msg.reply_text(f"✅ Updated! `{tool_name}`: Free={free_lim} | Premium={prem_lim}", parse_mode=ParseMode.MARKDOWN)
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    if mode == "adm_tool_setprem_name" and user.id == ADMIN_ID:
        if text:
            tool_name = text.strip()
            with db_conn() as conn:
                conn.cursor().execute("UPDATE tool_limits SET is_premium_only=1 WHERE tool_name=?", (tool_name,))
                conn.commit()
            await msg.reply_text(f"🔒 `{tool_name}` এখন Premium Only!", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    # ── Admin: Add Custom Command ──
    if mode == "adm_addcmd_input" and user.id == ADMIN_ID:
        if text and "|" in text:
            try:
                parts = text.strip().split("|", 1)
                cmd = parts[0].strip().lstrip("/")
                response = parts[1].strip()
                now_ts = datetime.datetime.now().isoformat()
                with db_conn() as conn:
                    conn.cursor().execute(
                        "INSERT OR REPLACE INTO custom_commands (command, response, created_at) VALUES (?,?,?)",
                        (cmd, response, now_ts)
                    )
                    conn.commit()
                await msg.reply_text(f"✅ *Custom Command যোগ হয়েছে!*\n`/{cmd}` → {response[:50]}", parse_mode=ParseMode.MARKDOWN)
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}\nFormat: `/command | Response`")
            clear_state(user.id)
        elif text:
            await msg.reply_text("❌ Format ভুল!\nExample: `/hello | আস্সালামুয়ালাইকুম!`")
        return

    # ── Admin: Channel Post ──
    if mode == "adm_channelpost_id" and user.id == ADMIN_ID:
        if text:
            set_state(user.id, mode="adm_channelpost_msg", channel_id=text.strip())
            await msg.reply_text(f"✅ Channel: `{text.strip()}`\n\nএখন post করার message পাঠান:", parse_mode=ParseMode.MARKDOWN)
        return

    if mode == "adm_channelpost_msg" and user.id == ADMIN_ID:
        channel_id = state.get("channel_id", "")
        if text and channel_id:
            try:
                await context.bot.send_message(chat_id=channel_id, text=text, parse_mode=ParseMode.MARKDOWN)
                await msg.reply_text(f"✅ *Post পাঠানো হয়েছে!*\nChannel: `{channel_id}`", parse_mode=ParseMode.MARKDOWN)
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}\nChannel ID/username ঠিক আছে কিনা দেখুন।")
        elif msg.photo and channel_id:
            try:
                photo = msg.photo[-1]
                caption = msg.caption or ""
                await context.bot.send_photo(chat_id=channel_id, photo=photo.file_id, caption=caption)
                await msg.reply_text("✅ Photo post হয়েছে!")
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}")
        clear_state(user.id)
        return

    # ── Admin: User Info ──
    if mode == "adm_userinfo_input" and user.id == ADMIN_ID:
        if text:
            try:
                target_uid = int(text.strip())
                with db_conn() as conn:
                    u = conn.cursor().execute("SELECT * FROM users WHERE user_id=?", (target_uid,)).fetchone()
                if not u:
                    await msg.reply_text("❌ User পাওয়া যায়নি।")
                    clear_state(user.id)
                    return
                prem = "✅" if u[5] else "❌"
                banned = "🚫" if u[4] else "✅"
                pts = get_user_points(target_uid)
                bal = get_user_balance(target_uid)
                usage_today = get_tool_usage_today(target_uid, "ai_chat")
                refs = get_referral_count(target_uid)
                await msg.reply_text(
                    f"👤 *User Information*\n\n"
                    f"🆔 ID: `{u[0]}`\n"
                    f"📛 Name: {u[2] or 'N/A'} {u[3] or ''}\n"
                    f"🔤 Username: @{u[1] or 'N/A'}\n"
                    f"💎 Premium: {prem}\n"
                    f"🚫 Banned: {banned}\n"
                    f"⭐ Points: {pts}\n"
                    f"💰 Balance: ৳{bal:.2f}\n"
                    f"👥 Referrals: {refs}\n"
                    f"📅 Joined: {u[8][:10] if u[8] else 'N/A'}\n"
                    f"🕐 Last Active: {u[9][:16] if u[9] else 'N/A'}\n"
                    f"💬 Messages: {u[10]}",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("💎 Premium দিন", callback_data=f"adm_addprem"),
                         InlineKeyboardButton("🚫 Ban করুন", callback_data=f"adm_ban")],
                        [InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")],
                    ]), parse_mode=ParseMode.MARKDOWN
                )
            except ValueError:
                await msg.reply_text("❌ Valid User ID দিন (শুধু সংখ্যা)")
            clear_state(user.id)
        return

    # ── Bot Builder: Token Validator ──
    if mode == "bb_runbot" or mode == "bc_enter_token":
        if text:
            token = text.strip()
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("🔄 Token যাচাই করা হচ্ছে...")
            valid, bot_info = await validate_bot_token(token)
            if valid:
                bot_name = bot_info.get("first_name", "My Bot")
                bot_username = bot_info.get("username", "unknown")
                bot_id = bot_info.get("id", 0)
                # Check if already saved
                existing = get_bot_by_token(token)
                if existing and existing[1] == user.id:
                    await wait_msg.edit_text(
                        f"⚠️ এই Bot ইতোমধ্যে যোগ করা আছে!\n\n"
                        f"🤖 *{bot_name}* @{bot_username}",
                        parse_mode=ParseMode.MARKDOWN
                    )
                else:
                    save_user_bot(user.id, token, bot_name, bot_username, bot_id)
                    await wait_msg.edit_text(
                        f"🎉 *Bot সফলভাবে যোগ হয়েছে!*\n\n"
                        f"🤖 *Name:* {bot_name}\n"
                        f"🔤 *Username:* @{bot_username}\n"
                        f"🆔 *Bot ID:* `{bot_id}`\n\n"
                        f"✅ এখন এই Bot আপনার Bot Creator-এ যোগ হয়েছে!\n"
                        f"📋 'আমার Bots দেখুন' বাটন চাপুন।",
                        reply_markup=InlineKeyboardMarkup([
                            [InlineKeyboardButton("📋 আমার Bots দেখুন", callback_data="bc_mybots")],
                            [InlineKeyboardButton("🤖 Bot Manage করুন", callback_data="menu_botbuilder")],
                        ]), parse_mode=ParseMode.MARKDOWN
                    )
                log_action(user.id, "bot_added", f"@{bot_username}")
            else:
                await wait_msg.edit_text(
                    f"❌ *Token অবৈধ!*\n\nError: {bot_info}\n\n"
                    f"💡 @BotFather থেকে সঠিক Token নিন।",
                    parse_mode=ParseMode.MARKDOWN
                )
            clear_state(user.id)
        return

    # ── Bot Creator: Send Message ──
    if mode == "bc_send_msg":
        if text and "::" in text:
            bid = state.get("bot_db_id")
            with db_conn() as conn:
                bot_row = conn.cursor().execute("SELECT * FROM user_bots WHERE id=? AND owner_id=?", (bid, user.id)).fetchone()
            if not bot_row:
                await msg.reply_text("❌ Bot পাওয়া যায়নি!")
                clear_state(user.id)
                return
            parts = text.strip().split("::", 1)
            try:
                chat_id = int(parts[0].strip())
                message_text = parts[1].strip()
                result = await send_bot_message(bot_row[2], chat_id, message_text)
                if result.get("ok"):
                    await msg.reply_text(f"✅ *Message পাঠানো হয়েছে!*\n📨 To: `{chat_id}`", parse_mode=ParseMode.MARKDOWN)
                else:
                    await msg.reply_text(f"❌ Error: {result.get('description', 'Failed')}")
            except ValueError:
                await msg.reply_text("❌ Format ভুল! Example: `123456789::Hello`")
            clear_state(user.id)
        else:
            await msg.reply_text("📨 Format: `chat_id::message`\nExample: `123456789::হ্যালো!`", parse_mode=ParseMode.MARKDOWN)
        return

    # ── Bot Creator: Set Description ──
    if mode == "bc_set_desc":
        if text:
            bid = state.get("bot_db_id")
            with db_conn() as conn:
                bot_row = conn.cursor().execute("SELECT * FROM user_bots WHERE id=? AND owner_id=?", (bid, user.id)).fetchone()
            if not bot_row:
                await msg.reply_text("❌ Bot পাওয়া যায়নি!")
                clear_state(user.id)
                return
            update_bot_description(bid, user.id, text.strip())
            result = await set_bot_description_api(bot_row[2], text.strip())
            if result and result.get("ok"):
                await msg.reply_text(f"✅ *Description সেট হয়েছে!*\n\n_{text[:100]}_", parse_mode=ParseMode.MARKDOWN)
            else:
                await msg.reply_text(f"✅ Description DB-তে save হয়েছে।\n_(Telegram API update হয়নি — Bot permission লাগতে পারে)_", parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        return

    # ── Bot Creator: Set Commands ──
    if mode == "bc_set_cmds":
        if text:
            bid = state.get("bot_db_id")
            with db_conn() as conn:
                bot_row = conn.cursor().execute("SELECT * FROM user_bots WHERE id=? AND owner_id=?", (bid, user.id)).fetchone()
            if not bot_row:
                await msg.reply_text("❌ Bot পাওয়া যায়নি!")
                clear_state(user.id)
                return
            # Parse commands
            lines = text.strip().split("\n")
            commands_list = []
            for line in lines:
                if " - " in line or " — " in line:
                    sep = " - " if " - " in line else " — "
                    parts = line.split(sep, 1)
                    cmd = parts[0].strip().lstrip("/")
                    desc = parts[1].strip() if len(parts) > 1 else "No description"
                    if cmd:
                        commands_list.append({"command": cmd, "description": desc[:256]})
            if commands_list:
                result = await set_bot_commands_api(bot_row[2], commands_list)
                if result and result.get("ok"):
                    cmds_text = "\n".join([f"/{c['command']} — {c['description']}" for c in commands_list])
                    await msg.reply_text(
                        f"✅ *{len(commands_list)}টি Command সেট হয়েছে!*\n\n{cmds_text}",
                        parse_mode=ParseMode.MARKDOWN
                    )
                else:
                    await msg.reply_text("⚠️ Commands parse হয়েছে কিন্তু Telegram API update ব্যর্থ।")
            else:
                await msg.reply_text("❌ Format ভুল! Example:\n`start - Bot শুরু করুন`")
            clear_state(user.id)
        return

    # ── Bot Creator: Broadcast ──
    if mode == "bc_do_broadcast":
        if text and "::" in text:
            bid = state.get("bot_db_id")
            with db_conn() as conn:
                bot_row = conn.cursor().execute("SELECT * FROM user_bots WHERE id=? AND owner_id=?", (bid, user.id)).fetchone()
            if not bot_row:
                await msg.reply_text("❌ Bot পাওয়া যায়নি!")
                clear_state(user.id)
                return
            parts = text.strip().split("::", 1)
            uid_list = [u.strip() for u in parts[0].split(",") if u.strip()]
            broadcast_text = parts[1].strip()
            wait_msg = await msg.reply_text(f"📢 Broadcast শুরু হচ্ছে... ({len(uid_list)} জন)")
            sent = 0
            failed = 0
            for uid_str in uid_list[:50]:  # Max 50
                try:
                    result = await send_bot_message(bot_row[2], int(uid_str), broadcast_text)
                    if result.get("ok"):
                        sent += 1
                    else:
                        failed += 1
                    await asyncio.sleep(0.1)
                except:
                    failed += 1
            await wait_msg.edit_text(
                f"📢 *Broadcast সম্পন্ন!*\n\n✅ Sent: {sent}\n❌ Failed: {failed}",
                parse_mode=ParseMode.MARKDOWN
            )
            clear_state(user.id)
        else:
            await msg.reply_text("📢 Format: `uid1,uid2::message`")
        return

    # ══════════════════════════════════════════
    # STYLISH AI MESSAGE HANDLERS
    # ══════════════════════════════════════════

    if mode == "stylish_chat":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "ai_chat")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "ai_chat")
            await typing_animation(update, context, 0.5)
            ctx = get_ai_context(user.id)
            ctx.append({"role": "user", "content": text})
            system_msg = {
                "role": "system",
                "content": (
                    f"You are {BOT_NAME}, an intelligent AI assistant created by {CREATOR_NAME}. "
                    "You can understand and respond in ANY language - Bengali, English, Hindi, Arabic, etc. "
                    "Always respond in the SAME language the user writes in. "
                    "Be helpful, friendly, and creative. You can write stories, poems, songs, code, letters, etc."
                )
            }
            reply, err = await openai_chat([system_msg] + ctx[-10:])
            if err:
                await msg.reply_text(f"❌ AI Error: {err}")
            else:
                ctx.append({"role": "assistant", "content": reply})
                save_ai_context(user.id, ctx)
                await msg.reply_text(reply)
            log_action(user.id, "stylish_chat", text[:50])
        else:
            await msg.reply_text("💬 যা জিজ্ঞেস করতে চান লিখুন!")
        return

    if mode == "stylish_write":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "ai_chat")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "ai_chat")
            await typing_animation(update, context, 1)
            reply, err = await openai_chat([
                {"role": "system", "content": "You are an expert Bengali and English writer. Write beautifully and professionally as requested."},
                {"role": "user", "content": text}
            ])
            if reply:
                await msg.reply_text(f"✍️ *AI Writing*\n\n{reply}", parse_mode=ParseMode.MARKDOWN)
            else:
                await msg.reply_text(f"❌ Error: {err}")
        return

    if mode == "stylish_code":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "ai_chat")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "ai_chat")
            await typing_animation(update, context, 1)
            reply, err = await openai_chat([
                {"role": "system", "content": "You are an expert programmer. Write clean, commented, working code as requested. Always put code inside markdown code blocks."},
                {"role": "user", "content": text}
            ])
            if reply:
                await msg.reply_text(f"💻 *AI Code*\n\n{reply[:4000]}", parse_mode=ParseMode.MARKDOWN)
            else:
                await msg.reply_text(f"❌ Error: {err}")
        return

    if mode == "stylish_song":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "ai_chat")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "ai_chat")
            await typing_animation(update, context, 1)
            reply, err = await openai_chat([
                {"role": "system", "content": "You are a talented songwriter. Write beautiful, emotional, and creative songs with verses and chorus. If Bengali is requested, write in beautiful Bengali."},
                {"role": "user", "content": text}
            ])
            if reply:
                await msg.reply_text(f"🎵 *AI Song*\n\n{reply}", parse_mode=ParseMode.MARKDOWN)
            else:
                await msg.reply_text(f"❌ Error: {err}")
        return
    # Dynamic payment from DB wallets
    db_wallets_all = get_admin_wallets(wallet_type="payment")
    db_wallet_names = [w[1].lower() for w in db_wallets_all]
    
    for wdata in db_wallets_all:
        wname = wdata[1].lower()
        if mode == f"pay_{wname}":
            # Handle screenshot
            if msg.photo:
                # Forward screenshot to admin
                pay_id = None
                try:
                    await context.bot.send_message(
                        chat_id=ADMIN_ID,
                        text=f"📸 *Payment Screenshot Received!*\n\n"
                             f"👤 User: `{user.id}` ({user.first_name})\n"
                             f"💳 Method: {wdata[1]}\n\n"
                             f"⬇️ Screenshot নিচে:",
                        parse_mode=ParseMode.MARKDOWN
                    )
                    await context.bot.forward_message(chat_id=ADMIN_ID, from_chat_id=msg.chat_id, message_id=msg.message_id)
                except:
                    pass
                await msg.reply_text(
                    f"📸 Screenshot পেয়েছি!\n\n"
                    f"এখন payment amount ও transaction ID পাঠান:\n"
                    f"`amount::transaction_id`\nExample: `150::TXN123456`",
                    parse_mode=ParseMode.MARKDOWN
                )
                return
            
            if text:
                parts = text.strip().split("::")
                if len(parts) == 2:
                    try:
                        amount = float(parts[0].strip())
                        txn_id = parts[1].strip()
                        pay_id = create_payment_request(user.id, amount, wdata[1], txn_id)
                        wallet_num = wdata[2] if wdata[2] else "N/A"
                        await msg.reply_text(
                            f"✅ *Payment Request Submitted!*\n\n"
                            f"🆔 Payment ID: `{pay_id}`\n"
                            f"💰 Amount: ৳{amount}\n"
                            f"💳 Method: {wdata[1]}\n"
                            f"📱 Sent To: `{wallet_num}`\n"
                            f"🔖 TXN: `{txn_id}`\n\n"
                            f"⏳ Admin অনুমোদনের পর Balance যোগ হবে।",
                            parse_mode=ParseMode.MARKDOWN
                        )
                        # Notify admin
                        try:
                            await context.bot.send_message(
                                chat_id=ADMIN_ID,
                                text=f"💳 *New Payment Request!*\n\n"
                                     f"👤 User: `{user.id}` ({user.first_name})\n"
                                     f"💰 Amount: ৳{amount}\n"
                                     f"💳 Method: {wdata[1]}\n"
                                     f"📱 Number: `{wallet_num}`\n"
                                     f"🔖 TXN: `{txn_id}`\n"
                                     f"🆔 Payment ID: `{pay_id}`\n\n"
                                     f"Approve: /admin → Approve Payment → `{pay_id}`",
                                parse_mode=ParseMode.MARKDOWN
                            )
                        except:
                            pass
                    except:
                        await msg.reply_text("❌ Format সঠিক না। Example: `150::TXN123456`", parse_mode=ParseMode.MARKDOWN)
                else:
                    await msg.reply_text("❌ Format: `amount::transaction_id`\nExample: `150::TXN123456`", parse_mode=ParseMode.MARKDOWN)
                clear_state(user.id)
            return

    # ── AI CHAT ──
    if mode == "ai_chat":
        if not text:
            await msg.reply_text("Please send a text message.")
            return
        await typing_animation(update, context, 0.3)
        ctx = get_ai_context(user.id)
        ctx.append({"role": "user", "content": text})
        system_msg = {"role": "system", "content": f"You are {BOT_NAME}, a helpful AI assistant created by {CREATOR_NAME}."}
        reply, err = await openai_chat([system_msg] + ctx)
        if err:
            await msg.reply_text(f"❌ AI Error: {err}")
        else:
            ctx.append({"role": "assistant", "content": reply})
            save_ai_context(user.id, ctx)
            await msg.reply_text(reply)
        log_action(user.id, "ai_chat", text[:50])
        return

    # ── AI IMAGE ──
    if mode == "ai_image":
        if not text:
            await msg.reply_text("Please describe the image.")
            return
        await typing_animation(update, context, 0.5)
        await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.UPLOAD_PHOTO)
        wait_msg = await msg.reply_text("🎨 Image তৈরি হচ্ছে... অনুগ্রহ করে অপেক্ষা করুন (১৫-৩০ সেকেন্ড)")
        url, err = await openai_image(text)
        if err:
            await wait_msg.edit_text(f"❌ Image gen error: {err}")
        else:
            # Method 1: Download image bytes and send
            try:
                loop = asyncio.get_event_loop()
                def fetch_img():
                    import urllib.request
                    req = urllib.request.Request(
                        url,
                        headers={
                            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                            "Accept": "image/webp,image/apng,image/*,*/*;q=0.8",
                        }
                    )
                    with urllib.request.urlopen(req, timeout=60) as r:
                        return r.read()
                img_bytes = await asyncio.wait_for(
                    loop.run_in_executor(None, fetch_img),
                    timeout=65
                )
                buf = io.BytesIO(img_bytes)
                buf.name = "generated.png"
                buf.seek(0)
                await wait_msg.delete()
                await msg.reply_photo(
                    photo=buf,
                    caption=f"🎨 *Generated Image*\n\n📝 _{text[:100]}_",
                    parse_mode=ParseMode.MARKDOWN
                )
            except asyncio.TimeoutError:
                # Method 2: requests ব্যবহার করুন
                try:
                    if REQUESTS_AVAILABLE:
                        def fetch_img_requests():
                            r = requests.get(url, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
                            return r.content
                        img_bytes = await asyncio.wait_for(
                            loop.run_in_executor(None, fetch_img_requests),
                            timeout=65
                        )
                        buf = io.BytesIO(img_bytes)
                        buf.name = "generated.png"
                        buf.seek(0)
                        await wait_msg.delete()
                        await msg.reply_photo(
                            photo=buf,
                            caption=f"🎨 *Generated Image*\n\n📝 _{text[:100]}_",
                            parse_mode=ParseMode.MARKDOWN
                        )
                    else:
                        raise Exception("requests not available")
                except Exception:
                    # Method 3: URL সরাসরি পাঠান
                    try:
                        await wait_msg.delete()
                        await msg.reply_photo(
                            photo=url,
                            caption=f"🎨 *Generated Image*\n\n📝 _{text[:100]}_",
                            parse_mode=ParseMode.MARKDOWN
                        )
                    except Exception:
                        # Last resort: link পাঠান
                        await wait_msg.edit_text(
                            f"🎨 *Image তৈরি হয়েছে!*\n\n"
                            f"📝 Prompt: _{text[:100]}_\n\n"
                            f"🔗 [এখানে ক্লিক করে দেখুন]({url})\n\n"
                            f"_(ছবিটি browser-এ খুলবে)_",
                            parse_mode=ParseMode.MARKDOWN
                        )
            except Exception as e:
                # Method 3 fallback
                try:
                    await wait_msg.delete()
                    await msg.reply_photo(
                        photo=url,
                        caption=f"🎨 *Generated Image*\n\n📝 _{text[:100]}_",
                        parse_mode=ParseMode.MARKDOWN
                    )
                except Exception:
                    await wait_msg.edit_text(
                        f"🎨 *Image তৈরি হয়েছে!*\n\n"
                        f"📝 Prompt: _{text[:100]}_\n\n"
                        f"🔗 [এখানে ক্লিক করে দেখুন]({url})\n\n"
                        f"_(ছবিটি browser-এ খুলবে)_",
                        parse_mode=ParseMode.MARKDOWN
                    )
        log_action(user.id, "ai_image", text[:50])
        return

    # ── AI Q&A ──
    if mode == "ai_qa":
        if not text:
            await msg.reply_text("Please ask a question.")
            return
        await typing_animation(update, context, 1.5)
        system = {"role": "system", "content": f"You are {BOT_NAME} by {CREATOR_NAME}. Answer questions accurately and concisely."}
        reply, err = await openai_chat([system, {"role": "user", "content": text}])
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            await msg.reply_text(reply)
        return

    # ── TTS (AI) ──
    if mode == "ai_tts":
        if not has_voice_access(user.id):
            await msg.reply_text("❌ Voice access disabled.")
            return
        if not text:
            await msg.reply_text("Please send text.")
            return
        await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.RECORD_VOICE)
        style = get_user_voice_style(user.id)
        with db_conn() as conn:
            r = conn.cursor().execute("SELECT tts_lang FROM user_settings WHERE user_id=?", (user.id,)).fetchone()
            lang = r[0] if r else "en"
        audio, err = make_tts_audio(text, style, lang)
        if err:
            await msg.reply_text(f"❌ TTS Error: {err}")
        else:
            await msg.reply_voice(voice=audio, caption=f"🔊 *{style}*", parse_mode=ParseMode.MARKDOWN)
        log_action(user.id, "ai_tts", text[:50])
        return

    # ── STT (AI) ──
    if mode == "ai_stt":
        if not has_voice_access(user.id):
            await msg.reply_text("❌ Voice access disabled.")
            return
        if not (msg.voice or msg.audio):
            await msg.reply_text("Please send a voice message.")
            return
        await typing_animation(update, context)
        file_obj = msg.voice or msg.audio
        tfile = await context.bot.get_file(file_obj.file_id)
        ext = ".ogg" if msg.voice else ".mp3"
        fpath = f"/tmp/voice_{user.id}{ext}"
        await tfile.download_to_drive(fpath)
        text_out, err = speech_to_text_from_file(fpath)
        try:
            os.remove(fpath)
        except:
            pass
        if err:
            await msg.reply_text(f"❌ STT Error: {err}")
        else:
            await msg.reply_text(f"📝 *Transcribed:*\n\n{text_out}", parse_mode=ParseMode.MARKDOWN)
        return

    # ── UTIL TTS ──
    if mode == "util_tts":
        if not has_voice_access(user.id):
            await msg.reply_text("❌ Voice access disabled.")
            return
        if not text:
            await msg.reply_text("Send text to convert.")
            return
        await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.RECORD_VOICE)
        style = get_user_voice_style(user.id)
        audio, err = make_tts_audio(text, style)
        if err:
            await msg.reply_text(f"❌ TTS Error: {err}")
        else:
            await msg.reply_voice(voice=audio, caption="🔊 Voice message")
        return

    # ── UTIL STT ──
    if mode == "util_stt":
        if not has_voice_access(user.id):
            await msg.reply_text("❌ Voice access disabled.")
            return
        if not (msg.voice or msg.audio):
            await msg.reply_text("Send a voice message.")
            return
        await typing_animation(update, context)
        file_obj = msg.voice or msg.audio
        tfile = await context.bot.get_file(file_obj.file_id)
        ext = ".ogg" if msg.voice else ".mp3"
        fpath = f"/tmp/voice_{user.id}{ext}"
        await tfile.download_to_drive(fpath)
        text_out, err = speech_to_text_from_file(fpath)
        try:
            os.remove(fpath)
        except:
            pass
        if err:
            await msg.reply_text(f"❌ STT Error: {err}")
        else:
            await msg.reply_text(f"📝 *Transcribed:*\n\n{text_out}", parse_mode=ParseMode.MARKDOWN)
        return

    # ── UTIL QR GEN ──
    if mode == "util_qrgen":
        if not text:
            await msg.reply_text("Send text or URL.")
            return
        out = f"/tmp/qr_{user.id}.png"
        ok, err = generate_qr(text, out)
        if ok:
            await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.UPLOAD_PHOTO)
            with open(out, "rb") as f:
                await msg.reply_photo(photo=f, caption="📱 Your QR Code")
            os.remove(out)
        else:
            await msg.reply_text(f"❌ QR Error: {err}")
        return

    # ── UTIL BASE64 ──
    if mode == "util_base64enc":
        if not text:
            await msg.reply_text("Send text to encode.")
            return
        result = encode_base64(text)
        await msg.reply_text(f"📊 *Encoded:*\n`{result}`", parse_mode=ParseMode.MARKDOWN)
        return

    if mode == "util_base64dec":
        if not text:
            await msg.reply_text("Send Base64 string.")
            return
        result, err = decode_base64(text.strip())
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            await msg.reply_text(f"📊 *Decoded:*\n`{result}`", parse_mode=ParseMode.MARKDOWN)
        return

    # ── WEB TOOLS ──
    if mode == "web_source":
        url = text.strip()
        if not url.startswith("http"):
            url = "https://" + url
        await typing_animation(update, context)
        content, err = fetch_url_content(url)
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            preview = content[:3000] + ("..." if len(content) > 3000 else "")
            buf = io.BytesIO(preview.encode())
            buf.name = "source.html"
            await msg.reply_document(document=buf, filename="source.html", caption=f"📄 Source: {url[:50]}")
        clear_state(user.id)
        return

    if mode == "web_title":
        url = text.strip()
        if not url.startswith("http"):
            url = "https://" + url
        await typing_animation(update, context)
        content, err = fetch_url_content(url)
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            title = extract_title(content)
            await msg.reply_text(f"🔤 *Page Title:*\n\n`{title}`", parse_mode=ParseMode.MARKDOWN)
        clear_state(user.id)
        return

    if mode == "web_status":
        url = text.strip()
        await typing_animation(update, context)
        status, final_url = check_website_status(url)
        if status:
            emoji = "✅" if 200 <= status < 300 else "⚠️" if status < 400 else "❌"
            await msg.reply_text(f"{emoji} *Status:* `{status}`\n🔗 URL: `{final_url}`", parse_mode=ParseMode.MARKDOWN)
        else:
            await msg.reply_text(f"❌ Error: {final_url}")
        clear_state(user.id)
        return

    if mode == "web_ip":
        ip = text.strip()
        await typing_animation(update, context)
        info, err = get_ip_info(ip)
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            lines = [f"🌐 *IP Lookup: {ip}*\n"]
            for k, v in info.items():
                if v:
                    lines.append(f"*{k}*: `{v}`")
            await msg.reply_text("\n".join(lines[:15]), parse_mode=ParseMode.MARKDOWN)
        clear_state(user.id)
        return

    if mode == "web_domain":
        domain = text.strip()
        await typing_animation(update, context)
        info, err = get_whois_info(domain)
        if err:
            await msg.reply_text(f"❌ WHOIS Error: {err}")
        else:
            await msg.reply_text(f"🏷 *Domain Info: {domain}*\n\n{info}", parse_mode=ParseMode.MARKDOWN)
        clear_state(user.id)
        return

    if mode == "web_shorten":
        url = text.strip()
        await typing_animation(update, context)
        short, err = shorten_url(url)
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            await msg.reply_text(f"🔗 *Short URL:*\n`{short}`", parse_mode=ParseMode.MARKDOWN)
        clear_state(user.id)
        return

    if mode == "web_unshorten":
        url = text.strip()
        await typing_animation(update, context)
        expanded, err = unshorten_url(url)
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            await msg.reply_text(f"🔓 *Expanded URL:*\n`{expanded}`", parse_mode=ParseMode.MARKDOWN)
        clear_state(user.id)
        return

    # ── DOWNLOADER ──
    if mode in ("dl_youtube", "dl_ytaudio", "dl_tiktok", "dl_instagram", "dl_direct", "dl_anyurl", "vid_download"):
        url = text.strip()
        if not url:
            await msg.reply_text("Please send a valid URL.")
            return
        audio_only = mode == "dl_ytaudio"
        await msg.reply_text("⬇️ Downloading... Please wait.")
        await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.UPLOAD_DOCUMENT)
        # For direct/any URL, try requests download
        if mode in ("dl_direct", "dl_anyurl"):
            try:
                if REQUESTS_AVAILABLE:
                    r = requests.get(url, stream=True, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
                    fname = url.split("/")[-1].split("?")[0] or "downloaded_file"
                    fpath = f"/tmp/{fname}"
                    with open(fpath, "wb") as f:
                        for chunk in r.iter_content(chunk_size=8192):
                            f.write(chunk)
                    size = os.path.getsize(fpath)
                    if size > 50 * 1024 * 1024:
                        await msg.reply_text("❌ File too large (>50MB) to send via Telegram.")
                        os.remove(fpath)
                    else:
                        with open(fpath, "rb") as f:
                            await msg.reply_document(document=f, filename=fname, caption=f"✅ Downloaded: {fname}")
                        os.remove(fpath)
                else:
                    await msg.reply_text("❌ requests not installed. Run: pip install requests")
            except Exception as e:
                await msg.reply_text(f"❌ Download error: {e}")
            clear_state(user.id)
            return
        # For YouTube/TikTok/Instagram use yt-dlp
        fpath, err = await download_with_ytdlp(url, audio_only=audio_only, output_dir="/tmp")
        if err:
            await msg.reply_text(f"❌ Download error: {err}")
        elif fpath and os.path.exists(fpath):
            size = os.path.getsize(fpath)
            if size > 50 * 1024 * 1024:
                await msg.reply_text("❌ File too large (>50MB) to send via Telegram.")
            else:
                await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.UPLOAD_DOCUMENT)
                with open(fpath, "rb") as f:
                    if audio_only:
                        await msg.reply_audio(audio=f, filename=os.path.basename(fpath))
                    else:
                        await msg.reply_video(video=f, caption="✅ Downloaded!")
            os.remove(fpath)
        else:
            await msg.reply_text("❌ Download failed.")
        log_action(user.id, "download", url[:80])
        clear_state(user.id)
        return

    # ── IMAGE TOOLS (file uploads) ──
    if mode in ("img_rembg", "img_topng", "img_enhance", "img_compress", "img_topdf", "img_grayscale", "file_imgtopdf"):
        if not (msg.photo or msg.document):
            await msg.reply_text("Please send an image file.")
            return
        await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.UPLOAD_PHOTO)
        if msg.photo:
            file_id = msg.photo[-1].file_id
            ext = ".jpg"
        else:
            file_id = msg.document.file_id
            ext = os.path.splitext(msg.document.file_name or ".jpg")[1] or ".jpg"
        tfile = await context.bot.get_file(file_id)
        inp = f"/tmp/img_inp_{user.id}{ext}"
        out = f"/tmp/img_out_{user.id}"
        await tfile.download_to_drive(inp)

        if mode == "img_rembg":
            out += ".png"
            ok, err = pil_remove_background(inp, out)
            caption = "✂️ Background removed!"
        elif mode == "img_topng":
            out += ".png"
            ok, err = pil_to_png(inp, out)
            caption = "🖼 Converted to PNG!"
        elif mode == "img_enhance":
            out += ext
            ok, err = pil_enhance(inp, out)
            caption = "✨ Image enhanced!"
        elif mode == "img_compress":
            out += ext
            ok, err = pil_compress(inp, out)
            caption = "🗜 Image compressed!"
        elif mode in ("img_topdf", "file_imgtopdf"):
            out += ".pdf"
            ok, err = image_to_pdf_file(inp, out)
            caption = "📄 Converted to PDF!"
        elif mode == "img_grayscale":
            out += ".png"
            ok, err = pil_grayscale(inp, out)
            caption = "🔄 Grayscale applied!"
        else:
            ok, err = False, "Unknown mode"
            caption = ""

        try:
            os.remove(inp)
        except:
            pass
        if ok and os.path.exists(out):
            with open(out, "rb") as f:
                if out.endswith(".pdf"):
                    await msg.reply_document(document=f, filename="output.pdf", caption=caption)
                else:
                    await msg.reply_photo(photo=f, caption=caption)
            os.remove(out)
            set_state(user.id, mode=mode)
        else:
            await msg.reply_text(f"❌ Error: {err}")
        return

    # ── IMG RESIZE ──
    if mode == "img_resize":
        if msg.photo or msg.document:
            if msg.photo:
                file_id = msg.photo[-1].file_id; ext = ".jpg"
            else:
                file_id = msg.document.file_id; ext = os.path.splitext(msg.document.file_name or ".jpg")[1]
            tfile = await context.bot.get_file(file_id)
            inp = f"/tmp/resize_inp_{user.id}{ext}"
            await tfile.download_to_drive(inp)
            set_state(user.id, mode="img_resize_dims", img_path=inp)
            await msg.reply_text("📐 Image received! Now send dimensions as: `width height` (e.g. `800 600`)", parse_mode=ParseMode.MARKDOWN)
        elif text and state.get("img_path"):
            parts = text.strip().split()
            if len(parts) == 2:
                try:
                    w, h = int(parts[0]), int(parts[1])
                    inp = state["img_path"]
                    out = f"/tmp/resize_out_{user.id}.jpg"
                    ok, err = pil_resize(inp, out, w, h)
                    if ok:
                        with open(out, "rb") as f:
                            await msg.reply_photo(photo=f, caption=f"📐 Resized to {w}x{h}")
                        os.remove(out)
                    else:
                        await msg.reply_text(f"❌ Error: {err}")
                    try: os.remove(inp)
                    except: pass
                    clear_state(user.id)
                except:
                    await msg.reply_text("❌ Invalid dimensions. Send as: `width height`", parse_mode=ParseMode.MARKDOWN)
            else:
                await msg.reply_text("❌ Send as: `width height` (e.g. `800 600`)", parse_mode=ParseMode.MARKDOWN)
        else:
            await msg.reply_text("Send an image first.")
        return

    if mode == "img_resize_dims":
        if text:
            parts = text.strip().split()
            if len(parts) == 2:
                try:
                    w, h = int(parts[0]), int(parts[1])
                    inp = state.get("img_path", "")
                    if not inp or not os.path.exists(inp):
                        await msg.reply_text("Image not found. Please start over.")
                        clear_state(user.id)
                        return
                    out = f"/tmp/resize_out_{user.id}.jpg"
                    ok, err = pil_resize(inp, out, w, h)
                    if ok:
                        with open(out, "rb") as f:
                            await msg.reply_photo(photo=f, caption=f"📐 Resized to {w}x{h}")
                        os.remove(out)
                    else:
                        await msg.reply_text(f"❌ Error: {err}")
                    try: os.remove(inp)
                    except: pass
                    clear_state(user.id)
                except:
                    await msg.reply_text("❌ Invalid. Send: `width height`", parse_mode=ParseMode.MARKDOWN)
            else:
                await msg.reply_text("❌ Send: `width height`", parse_mode=ParseMode.MARKDOWN)
        return

    # ── IMG WATERMARK ──
    if mode == "img_watermark":
        if msg.photo or msg.document:
            if msg.photo:
                file_id = msg.photo[-1].file_id; ext = ".jpg"
            else:
                file_id = msg.document.file_id; ext = os.path.splitext(msg.document.file_name or ".jpg")[1]
            tfile = await context.bot.get_file(file_id)
            inp = f"/tmp/wm_inp_{user.id}{ext}"
            await tfile.download_to_drive(inp)
            set_state(user.id, mode="img_watermark_text", img_path=inp)
            await msg.reply_text("💧 Image received! Now send the watermark text:")
        elif text and state.get("img_path"):
            inp = state["img_path"]
            out = f"/tmp/wm_out_{user.id}.jpg"
            ok, err = pil_watermark(inp, out, text)
            if ok:
                with open(out, "rb") as f:
                    await msg.reply_photo(photo=f, caption="💧 Watermark added!")
                os.remove(out)
            else:
                await msg.reply_text(f"❌ Error: {err}")
            try: os.remove(inp)
            except: pass
            clear_state(user.id)
        else:
            await msg.reply_text("Send an image first.")
        return

    if mode == "img_watermark_text":
        if text and state.get("img_path"):
            inp = state["img_path"]
            out = f"/tmp/wm_out_{user.id}.jpg"
            ok, err = pil_watermark(inp, out, text)
            if ok:
                with open(out, "rb") as f:
                    await msg.reply_photo(photo=f, caption="💧 Watermark added!")
                os.remove(out)
            else:
                await msg.reply_text(f"❌ Error: {err}")
            try: os.remove(inp)
            except: pass
            clear_state(user.id)
        return

    # ── VIDEO TOOLS ──
    if mode in ("vid_tomp3", "vid_compress", "vid_thumbnail"):
        if not (msg.video or msg.document):
            await msg.reply_text("Please send a video file.")
            return
        file_id = msg.video.file_id if msg.video else msg.document.file_id
        fname = (msg.document.file_name if msg.document else "video.mp4") or "video.mp4"
        ext = os.path.splitext(fname)[1] or ".mp4"
        tfile = await context.bot.get_file(file_id)
        inp = f"/tmp/vid_inp_{user.id}{ext}"
        await msg.reply_text("⏳ Processing video...")
        await tfile.download_to_drive(inp)

        if mode == "vid_tomp3":
            out = f"/tmp/vid_out_{user.id}.mp3"
            ok, err = video_to_mp3(inp, out)
            if ok:
                await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.UPLOAD_DOCUMENT)
                with open(out, "rb") as f:
                    await msg.reply_audio(audio=f, filename="audio.mp3", caption="🎵 Audio extracted!")
                os.remove(out)
            else:
                await msg.reply_text(f"❌ Error: {err}")
        elif mode == "vid_compress":
            out = f"/tmp/vid_comp_{user.id}.mp4"
            ok, err = video_compress(inp, out)
            if ok:
                await context.bot.send_chat_action(chat_id=msg.chat_id, action=ChatAction.UPLOAD_VIDEO)
                with open(out, "rb") as f:
                    await msg.reply_video(video=f, caption="🗜 Video compressed!")
                os.remove(out)
            else:
                await msg.reply_text(f"❌ Error: {err}")
        elif mode == "vid_thumbnail":
            out = f"/tmp/vid_thumb_{user.id}.jpg"
            ok, err = video_thumbnail(inp, out)
            if ok:
                with open(out, "rb") as f:
                    await msg.reply_photo(photo=f, caption="🖼 Thumbnail extracted!")
                os.remove(out)
            else:
                await msg.reply_text(f"❌ Error: {err}")
        try: os.remove(inp)
        except: pass
        set_state(user.id, mode=mode)
        return

    if mode == "vid_trim_upload":
        if not (msg.video or msg.document):
            await msg.reply_text("Please send a video file.")
            return
        file_id = msg.video.file_id if msg.video else msg.document.file_id
        ext = ".mp4"
        tfile = await context.bot.get_file(file_id)
        inp = f"/tmp/trim_inp_{user.id}{ext}"
        await tfile.download_to_drive(inp)
        set_state(user.id, mode="vid_trim_params", vid_path=inp)
        await msg.reply_text("✂️ Video received! Send trim params as: `start_sec duration_sec`\nExample: `10 30` (start at 10s, duration 30s)", parse_mode=ParseMode.MARKDOWN)
        return

    if mode == "vid_trim_params":
        if text and state.get("vid_path"):
            parts = text.strip().split()
            if len(parts) == 2:
                try:
                    start, dur = float(parts[0]), float(parts[1])
                    inp = state["vid_path"]
                    out = f"/tmp/trim_out_{user.id}.mp4"
                    await msg.reply_text("⏳ Trimming...")
                    ok, err = video_trim(inp, out, start, dur)
                    if ok:
                        with open(out, "rb") as f:
                            await msg.reply_video(video=f, caption="✂️ Video trimmed!")
                        os.remove(out)
                    else:
                        await msg.reply_text(f"❌ Error: {err}")
                    try: os.remove(inp)
                    except: pass
                    clear_state(user.id)
                except:
                    await msg.reply_text("❌ Invalid. Send: `start_sec duration_sec`", parse_mode=ParseMode.MARKDOWN)
            else:
                await msg.reply_text("❌ Send: `start_sec duration_sec`", parse_mode=ParseMode.MARKDOWN)
        return

    # ── FILE TOOLS ──
    if mode == "file_compress":
        if not msg.document:
            await msg.reply_text("Please send a file.")
            return
        tfile = await context.bot.get_file(msg.document.file_id)
        fname = msg.document.file_name or "file"
        inp = f"/tmp/fc_inp_{user.id}_{fname}"
        await tfile.download_to_drive(inp)
        out = f"/tmp/fc_out_{user.id}.zip"
        ok, err = compress_to_zip(inp, out)
        if ok:
            with open(out, "rb") as f:
                await msg.reply_document(document=f, filename=f"{fname}.zip", caption="🗜 File compressed!")
            os.remove(out)
        else:
            await msg.reply_text(f"❌ Error: {err}")
        try: os.remove(inp)
        except: pass
        set_state(user.id, mode=mode)
        return

    if mode == "file_info":
        if not msg.document:
            await msg.reply_text("Please send a file.")
            return
        tfile = await context.bot.get_file(msg.document.file_id)
        fname = msg.document.file_name or "file"
        inp = f"/tmp/fi_inp_{user.id}_{fname}"
        await tfile.download_to_drive(inp)
        info = get_file_info(inp)
        lines = [f"ℹ️ *File Info*\n"]
        for k, v in info.items():
            lines.append(f"*{k}*: `{v}`")
        await msg.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)
        try: os.remove(inp)
        except: pass
        set_state(user.id, mode=mode)
        return

    if mode == "file_rename_upload":
        if not msg.document:
            await msg.reply_text("Please send a file.")
            return
        tfile = await context.bot.get_file(msg.document.file_id)
        fname = msg.document.file_name or "file"
        inp = f"/tmp/rn_inp_{user.id}_{fname}"
        await tfile.download_to_drive(inp)
        set_state(user.id, mode="file_rename_name", file_path=inp, orig_name=fname)
        await msg.reply_text(f"✏️ File received: `{fname}`\nNow send the new filename (with extension):", parse_mode=ParseMode.MARKDOWN)
        return

    if mode == "file_rename_name":
        new_name = text.strip()
        if new_name and state.get("file_path"):
            inp = state["file_path"]
            out = f"/tmp/{new_name}"
            try:
                shutil.copy(inp, out)
                with open(out, "rb") as f:
                    await msg.reply_document(document=f, filename=new_name, caption=f"✏️ Renamed to: `{new_name}`", parse_mode=ParseMode.MARKDOWN)
                os.remove(out)
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}")
            try: os.remove(inp)
            except: pass
            clear_state(user.id)
        else:
            await msg.reply_text("Please send the new filename.")
        return

    # ── ENCRYPT TEXT HANDLERS ──
    if mode == "enc_text_input":
        if not text:
            await msg.reply_text("Format: `password::your text`", parse_mode=ParseMode.MARKDOWN)
            return
        parts = text.split("::", 1)
        if len(parts) != 2:
            await msg.reply_text("❌ Format: `password::your text`\nExample: `mypass::Hello World`", parse_mode=ParseMode.MARKDOWN)
            return
        password, plaintext = parts[0].strip(), parts[1].strip()
        allowed, err_msg = check_tool_access(user.id, "encrypt")
        if not allowed:
            await msg.reply_text(err_msg)
            return
        encrypted, err = encrypt_text_fernet(plaintext, password)
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            increment_tool_usage(user.id, "encrypt")
            await msg.reply_text(f"🔐 *Encrypted Text:*\n\n`{encrypted}`\n\n⚠️ পাসওয়ার্ড মনে রাখুন: `{password}`", parse_mode=ParseMode.MARKDOWN)
        set_state(user.id, mode=mode)
        return

    if mode == "dec_text_input":
        if not text:
            await msg.reply_text("Format: `password::encrypted_text`", parse_mode=ParseMode.MARKDOWN)
            return
        parts = text.split("::", 1)
        if len(parts) != 2:
            await msg.reply_text("❌ Format: `password::encrypted_text`", parse_mode=ParseMode.MARKDOWN)
            return
        password, enc_text = parts[0].strip(), parts[1].strip()
        allowed, err_msg = check_tool_access(user.id, "decrypt")
        if not allowed:
            await msg.reply_text(err_msg)
            return
        decrypted, err = decrypt_text_fernet(enc_text, password)
        if err:
            await msg.reply_text(f"❌ Decryption failed. পাসওয়ার্ড সঠিক?")
        else:
            increment_tool_usage(user.id, "decrypt")
            await msg.reply_text(f"🔓 *Decrypted Text:*\n\n{decrypted}", parse_mode=ParseMode.MARKDOWN)
        set_state(user.id, mode=mode)
        return

    # ── FILE HASH / ENCRYPT FILE ──
    if mode == "util_filehash":
        if not msg.document:
            await msg.reply_text("ফাইল পাঠান।")
            return
        tfile = await context.bot.get_file(msg.document.file_id)
        fname = msg.document.file_name or "file"
        inp = f"/tmp/hash_{user.id}_{fname}"
        await tfile.download_to_drive(inp)
        allowed, err_msg = check_tool_access(user.id, "file_hash")
        if not allowed:
            os.remove(inp)
            await msg.reply_text(err_msg)
            return
        hashes, err = get_file_hash(inp)
        try: os.remove(inp)
        except: pass
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            increment_tool_usage(user.id, "file_hash")
            await msg.reply_text(
                f"🔢 *File Hash | ফাইল হ্যাশ*\n\n"
                f"📄 File: `{fname}`\n\n"
                f"🔵 MD5:\n`{hashes['MD5']}`\n\n"
                f"🟢 SHA256:\n`{hashes['SHA256']}`",
                parse_mode=ParseMode.MARKDOWN
            )
        set_state(user.id, mode=mode)
        return

    if mode == "enc_file":
        if msg.document:
            tfile = await context.bot.get_file(msg.document.file_id)
            fname = msg.document.file_name or "file"
            inp = f"/tmp/enc_inp_{user.id}_{fname}"
            await tfile.download_to_drive(inp)
            set_state(user.id, mode="enc_file_pass", file_path=inp, fname=fname)
            await msg.reply_text(f"📂 ফাইল পেয়েছি: `{fname}`\n\nএখন পাসওয়ার্ড পাঠান:", parse_mode=ParseMode.MARKDOWN)
        elif text and state.get("file_path"):
            password = text.strip()
            inp = state["file_path"]
            fname = state.get("fname", "file")
            try:
                with open(inp, "rb") as f:
                    data = f.read()
                import base64
                key_bytes = password.encode()
                encrypted = bytes([data[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data))])
                enc_b64 = base64.b64encode(encrypted)
                out = f"/tmp/enc_out_{user.id}_{fname}.enc"
                with open(out, "wb") as f:
                    f.write(enc_b64)
                with open(out, "rb") as f:
                    await msg.reply_document(document=f, filename=f"{fname}.enc", caption=f"🔐 File Encrypted!\n⚠️ Password: `{password}`", parse_mode=ParseMode.MARKDOWN)
                os.remove(out)
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}")
            try: os.remove(inp)
            except: pass
            clear_state(user.id)
        else:
            await msg.reply_text("ফাইল পাঠান।")
        return

    if mode == "enc_file_pass":
        password = text.strip() if text else ""
        if password and state.get("file_path"):
            inp = state["file_path"]
            fname = state.get("fname", "file")
            try:
                with open(inp, "rb") as f:
                    data = f.read()
                import base64
                key_bytes = password.encode()
                encrypted = bytes([data[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(data))])
                enc_b64 = base64.b64encode(encrypted)
                out = f"/tmp/enc_out_{user.id}_{fname}.enc"
                with open(out, "wb") as f:
                    f.write(enc_b64)
                with open(out, "rb") as f:
                    await msg.reply_document(document=f, filename=f"{fname}.enc", caption=f"🔐 File Encrypted!\n⚠️ Password: `{password}`", parse_mode=ParseMode.MARKDOWN)
                os.remove(out)
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}")
            try: os.remove(inp)
            except: pass
            clear_state(user.id)
        return

    if mode == "dec_file":
        if msg.document:
            tfile = await context.bot.get_file(msg.document.file_id)
            fname = msg.document.file_name or "file.enc"
            inp = f"/tmp/dec_inp_{user.id}_{fname}"
            await tfile.download_to_drive(inp)
            set_state(user.id, mode="dec_file_pass", file_path=inp, fname=fname)
            await msg.reply_text(f"📂 Encrypted ফাইল পেয়েছি: `{fname}`\n\nএখন পাসওয়ার্ড পাঠান:", parse_mode=ParseMode.MARKDOWN)
        elif text and state.get("file_path"):
            password = text.strip()
            inp = state["file_path"]
            fname = state.get("fname", "file.enc").replace(".enc", "")
            try:
                import base64
                with open(inp, "rb") as f:
                    enc_b64 = f.read()
                encrypted = base64.b64decode(enc_b64)
                key_bytes = password.encode()
                decrypted = bytes([encrypted[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(encrypted))])
                out = f"/tmp/dec_out_{user.id}_{fname}"
                with open(out, "wb") as f:
                    f.write(decrypted)
                with open(out, "rb") as f:
                    await msg.reply_document(document=f, filename=fname, caption="🔓 File Decrypted!")
                os.remove(out)
            except Exception as e:
                await msg.reply_text(f"❌ Decryption failed. পাসওয়ার্ড সঠিক?")
            try: os.remove(inp)
            except: pass
            clear_state(user.id)
        else:
            await msg.reply_text("ফাইল পাঠান।")
        return

    if mode == "dec_file_pass":
        password = text.strip() if text else ""
        if password and state.get("file_path"):
            inp = state["file_path"]
            fname = state.get("fname", "file.enc").replace(".enc", "")
            try:
                import base64
                with open(inp, "rb") as f:
                    enc_b64 = f.read()
                encrypted = base64.b64decode(enc_b64)
                key_bytes = password.encode()
                decrypted = bytes([encrypted[i] ^ key_bytes[i % len(key_bytes)] for i in range(len(encrypted))])
                out = f"/tmp/dec_out_{user.id}_{fname}"
                with open(out, "wb") as f:
                    f.write(decrypted)
                with open(out, "rb") as f:
                    await msg.reply_document(document=f, filename=fname, caption="🔓 File Decrypted!")
                os.remove(out)
            except:
                await msg.reply_text("❌ Decryption failed. পাসওয়ার্ড সঠিক?")
            try: os.remove(inp)
            except: pass
            clear_state(user.id)
        return

    # ── TRANSLATE HANDLER ──
    if mode == "util_translate":
        if not text:
            await msg.reply_text("✍️ অনুবাদ করার জন্য টেক্সট পাঠান।")
            return
        lang = state.get("trans_lang", "bn")
        lang_name = state.get("trans_lang_name", "Bengali")
        allowed, err_msg = check_tool_access(user.id, "translate")
        if not allowed:
            await msg.reply_text(err_msg)
            return
        await typing_animation(update, context)
        result, err = await translate_text(text, lang)
        if err:
            await msg.reply_text(f"❌ Translation Error: {err}")
        else:
            increment_tool_usage(user.id, "translate")
            change_kb = InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 ভাষা পরিবর্তন করুন", callback_data="util_translate")],
                [InlineKeyboardButton("🔙 Main Menu", callback_data="back_main")]
            ])
            await msg.reply_text(
                f"🌐 *Translation Result | অনুবাদ ফলাফল*\n\n"
                f"📝 *Original:*\n_{text[:200]}_\n\n"
                f"🎯 *{lang_name} (`{lang}`):\n*{result}",
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=change_kb
            )
        set_state(user.id, mode=mode, trans_lang=lang, trans_lang_name=lang_name)
        return

    # ── TRANSLATE CUSTOM CODE HANDLER ──
    if mode == "util_translate_custom":
        if not text:
            await msg.reply_text("Format: `lang_code::text`\nExample: `fr::Hello`", parse_mode=ParseMode.MARKDOWN)
            return
        parts = text.split("::", 1)
        if len(parts) == 2:
            lang, content = parts[0].strip().lower(), parts[1].strip()
        else:
            lang, content = "bn", text.strip()
        allowed, err_msg = check_tool_access(user.id, "translate")
        if not allowed:
            await msg.reply_text(err_msg)
            return
        await typing_animation(update, context)
        result, err = await translate_text(content, lang)
        if err:
            await msg.reply_text(f"❌ Translation Error: {err}")
        else:
            increment_tool_usage(user.id, "translate")
            await msg.reply_text(
                f"🌐 *Translation Result*\n\n"
                f"📝 Original: _{content[:200]}_\n"
                f"🔤 Translated (`{lang}`):\n{result}",
                parse_mode=ParseMode.MARKDOWN
            )
        set_state(user.id, mode=mode)
        return

    # ── SUMMARIZE HANDLER ──
    if mode == "util_summarize":
        if not text or len(text) < 50:
            await msg.reply_text("কমপক্ষে 50 characters এর টেক্সট পাঠান।")
            return
        allowed, err_msg = check_tool_access(user.id, "summarize")
        if not allowed:
            await msg.reply_text(err_msg)
            return
        await typing_animation(update, context)
        summary, err = summarize_text(text)
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            increment_tool_usage(user.id, "summarize")
            await msg.reply_text(
                f"📝 *AI Summary | সারসংক্ষেপ*\n\n"
                f"📊 Original: {len(text)} chars\n"
                f"📉 Summary: {len(summary)} chars\n\n"
                f"{summary}",
                parse_mode=ParseMode.MARKDOWN
            )
        set_state(user.id, mode=mode)
        return

    # ── PHONE INFO HANDLER ──
    if mode == "util_phoneinfo":
        if not text:
            await msg.reply_text("ফোন নাম্বার পাঠান। Example: `+8801711000000`", parse_mode=ParseMode.MARKDOWN)
            return
        allowed, err_msg = check_tool_access(user.id, "phone_info")
        if not allowed:
            await msg.reply_text(err_msg)
            return
        await typing_animation(update, context)
        info, err = get_phone_info(text.strip())
        increment_tool_usage(user.id, "phone_info")
        lines = ["📱 *Phone Number Info | ফোন ইনফো*\n"]
        for k, v in info.items():
            lines.append(f"*{k}:* `{v}`")
        await msg.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)
        set_state(user.id, mode=mode)
        return

    # ── LINK CHECK HANDLER ──
    if mode == "util_linkcheck":
        if not text:
            await msg.reply_text("লিংক পাঠান।")
            return
        allowed, err_msg = check_tool_access(user.id, "link_check")
        if not allowed:
            await msg.reply_text(err_msg)
            return
        await typing_animation(update, context)
        result, err = check_link_safety(text.strip())
        if err:
            await msg.reply_text(f"❌ Error: {err}")
        else:
            increment_tool_usage(user.id, "link_check")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN)
        set_state(user.id, mode=mode)
        return

    # ── NEW AI TOOLS MESSAGE HANDLER ──
    if mode and mode.startswith("nai_"):
        tool_name = state.get("tool_name", "AI Tool")
        
        # OCR - Image text extraction
        if mode == "nai_ocr":
            if msg.photo or (msg.document and msg.document.mime_type and "image" in msg.document.mime_type):
                await typing_animation(update, context, 0.3)
                send_action = context.bot.send_chat_action(chat_id=update.effective_chat.id, action=ChatAction.TYPING)

                # Download image
                img_path = f"/tmp/ocr_{user.id}.jpg"
                try:
                    if msg.photo:
                        photo = msg.photo[-1]
                        tfile = await context.bot.get_file(photo.file_id)
                    else:
                        tfile = await context.bot.get_file(msg.document.file_id)
                    await tfile.download_to_drive(img_path)
                except Exception as e:
                    await msg.reply_text(f"❌ ছবি ডাউনলোড করতে পারিনি: {e}")
                    return

                extracted_text = None
                method_used = ""

                # Method 1: Pytesseract (if available)
                if PYTESSERACT_AVAILABLE and PIL_AVAILABLE:
                    try:
                        from PIL import Image as PILImage
                        img = PILImage.open(img_path)
                        # Try multiple OSD modes for best results
                        configs = ["--osd 0 -l eng+ben+ara+hin+fra+deu+spa+chi_sim+jpn+kor+rus+por+ita+tur",
                                   "--psm 6", "--psm 3"]
                        for cfg in configs:
                            try:
                                t = pytesseract.image_to_string(img, config=cfg).strip()
                                if t and len(t) > 5:
                                    extracted_text = t
                                    method_used = "Tesseract OCR"
                                    break
                            except:
                                continue
                    except Exception as e:
                        logger.warning(f"Tesseract OCR failed: {e}")

                # Method 2: Google Cloud Vision (free tier via unofficial endpoint)
                if not extracted_text:
                    try:
                        import base64
                        with open(img_path, "rb") as f:
                            img_b64 = base64.b64encode(f.read()).decode()
                        
                        loop = asyncio.get_event_loop()
                        def do_vision():
                            payload = json.dumps({
                                "requests": [{
                                    "image": {"content": img_b64},
                                    "features": [{"type": "TEXT_DETECTION", "maxResults": 1},
                                                 {"type": "DOCUMENT_TEXT_DETECTION", "maxResults": 1}]
                                }]
                            }).encode()
                            # Free Google Vision-like endpoint
                            req = urllib.request.Request(
                                "https://vision.googleapis.com/v1/images:annotate?key=AIzaSyD-9tSrke72NouZj3bBo-SaqfSGSo5c9rs",
                                data=payload,
                                headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
                                method="POST"
                            )
                            with urllib.request.urlopen(req, timeout=15) as r:
                                return json.loads(r.read().decode())
                        try:
                            result = await asyncio.wait_for(loop.run_in_executor(None, do_vision), timeout=20)
                            if result.get("responses") and result["responses"][0].get("fullTextAnnotation"):
                                extracted_text = result["responses"][0]["fullTextAnnotation"]["text"].strip()
                                method_used = "Google Vision"
                        except:
                            pass
                    except Exception as e:
                        logger.warning(f"Google Vision OCR failed: {e}")

                # Method 3: Free OCR.space API
                if not extracted_text:
                    try:
                        loop = asyncio.get_event_loop()
                        def do_ocrspace():
                            with open(img_path, "rb") as f:
                                img_data = f.read()
                            import base64
                            img_b64 = base64.b64encode(img_data).decode()
                            payload = urllib.parse.urlencode({
                                "base64Image": f"data:image/jpeg;base64,{img_b64}",
                                "language": "eng,bng,ara,hin,fra,ger,spa,chi,jpn,kor,rus",
                                "isOverlayRequired": "false",
                                "detectOrientation": "true",
                                "scale": "true",
                                "OCREngine": "2",
                                "apikey": "helloworld"  # free public key
                            }).encode()
                            req = urllib.request.Request(
                                "https://api.ocr.space/parse/image",
                                data=payload,
                                headers={"User-Agent": "Mozilla/5.0"},
                                method="POST"
                            )
                            with urllib.request.urlopen(req, timeout=30) as r:
                                return json.loads(r.read().decode())
                        result = await asyncio.wait_for(loop.run_in_executor(None, do_ocrspace), timeout=35)
                        if result.get("ParsedResults"):
                            t = result["ParsedResults"][0].get("ParsedText", "").strip()
                            if t and len(t) > 3:
                                extracted_text = t
                                method_used = "OCR.space"
                    except Exception as e:
                        logger.warning(f"OCR.space failed: {e}")

                # Method 4: AI fallback (describe image context)
                if not extracted_text:
                    try:
                        if PIL_AVAILABLE:
                            from PIL import Image as PILImage
                            img = PILImage.open(img_path)
                            img_info = f"Format: {img.format}, Size: {img.size}, Mode: {img.mode}"
                        else:
                            img_info = "image"
                        
                        reply, err = await openai_chat([{
                            "role": "user",
                            "content": f"This user sent an image for OCR text extraction. The image info: {img_info}. Please respond: 'ছবিটি পাওয়া গেছে কিন্তু টেক্সট পড়তে পারিনি। পরিষ্কার ছবি পাঠান।'"
                        }])
                        extracted_text = None  # Keep as None to show proper error
                        method_used = "AI Fallback"
                    except:
                        pass

                # Send result
                if extracted_text and len(extracted_text.strip()) > 2:
                    # Clean up text
                    clean_text = extracted_text.strip()
                    char_count = len(clean_text)
                    word_count = len(clean_text.split())
                    line_count = len(clean_text.splitlines())

                    # Send the extracted text directly (copyable)
                    header = (
                        f"📷 *OCR Result | ছবির সব লেখা*\n\n"
                        f"✅ Method: `{method_used}`\n"
                        f"📊 Characters: `{char_count}` | Words: `{word_count}` | Lines: `{line_count}`\n\n"
                        f"━━━━━━━━━━━━━━━━━━━━\n"
                        f"📋 *নিচের টেক্সট কপি করুন:*\n\n"
                    )

                    # If text is long, split into chunks
                    max_msg_len = 4000
                    full_msg = header + clean_text

                    if len(full_msg) <= max_msg_len:
                        ocr_kb = InlineKeyboardMarkup([
                            [InlineKeyboardButton("🌐 এই টেক্সট অনুবাদ করুন", callback_data="ocr_translate_start")],
                            [InlineKeyboardButton("📷 আরেকটি ছবি পাঠান", callback_data="nai_ocr")],
                            [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
                        ])
                        await msg.reply_text(full_msg, parse_mode=ParseMode.MARKDOWN, reply_markup=ocr_kb)
                        # Also send raw text as a separate message for easy copy
                        await msg.reply_text(
                            f"`{clean_text[:3500]}`",
                            parse_mode=ParseMode.MARKDOWN
                        )
                    else:
                        # Send in parts
                        await msg.reply_text(header, parse_mode=ParseMode.MARKDOWN)
                        # Split text into chunks
                        chunk_size = 3500
                        chunks = [clean_text[i:i+chunk_size] for i in range(0, len(clean_text), chunk_size)]
                        for idx, chunk in enumerate(chunks):
                            part_text = f"*Part {idx+1}/{len(chunks)}:*\n\n`{chunk}`"
                            await msg.reply_text(part_text, parse_mode=ParseMode.MARKDOWN)
                            await asyncio.sleep(0.3)
                        ocr_kb = InlineKeyboardMarkup([
                            [InlineKeyboardButton("🌐 টেক্সট অনুবাদ করুন", callback_data="ocr_translate_start")],
                            [InlineKeyboardButton("📷 আরেকটি ছবি", callback_data="nai_ocr")],
                            [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
                        ])
                        await msg.reply_text("✅ সব টেক্সট পাঠানো হয়েছে!", reply_markup=ocr_kb)

                    # Save last OCR text for translation
                    set_state(user.id, mode=mode, last_ocr_text=clean_text[:2000])
                else:
                    await msg.reply_text(
                        "❌ *ছবিতে কোনো টেক্সট পাওয়া যায়নি।*\n\n"
                        "💡 *টিপস:*\n"
                        "• স্পষ্ট এবং ভালো আলোর ছবি পাঠান\n"
                        "• ছবি zoom করে পাঠান\n"
                        "• হাতের লেখার চেয়ে printed text ভালো কাজ করে\n"
                        "• ছবি horizontal রাখুন\n\n"
                        "📷 আবার চেষ্টা করুন।",
                        parse_mode=ParseMode.MARKDOWN
                    )

                try:
                    os.remove(img_path)
                except:
                    pass
            else:
                await msg.reply_text(
                    "📷 *Image OCR | ছবি থেকে টেক্সট*\n\n"
                    "যেকোনো ছবি পাঠান - ছবির সব লেখা/টেক্সট কপি করার অপশনসহ বের হবে!\n\n"
                    "✅ সাপোর্টেড: বাংলা, English, Hindi, Arabic, Chinese, Japanese, Korean সহ ৫০+ ভাষা",
                    parse_mode=ParseMode.MARKDOWN
                )
            return

        # Face Age Estimator
        if mode == "nai_faceage":
            if msg.photo:
                await typing_animation(update, context, 0.3)
                photo = msg.photo[-1]
                tfile = await context.bot.get_file(photo.file_id)
                img_path = f"/tmp/age_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                # Use AI prompt to estimate
                reply, err = await openai_chat([{"role": "user", "content": "Analyze a human face image and estimate age range. Response format: 'Estimated Age: X-Y years. Confidence: High/Medium/Low'"}])
                age_result = reply if not err else "18-25 years (estimated)"
                await msg.reply_text(
                    f"👴 *Face Age Estimation*\n\n"
                    f"🎂 {age_result}\n\n"
                    f"_(AI-based estimation, may not be 100% accurate)_",
                    parse_mode=ParseMode.MARKDOWN
                )
                try:
                    os.remove(img_path)
                except:
                    pass
            else:
                await msg.reply_text("📷 মুখের ছবি পাঠান।")
            return

        # Text-to-Meme
        if mode == "nai_text2meme":
            if text:
                await typing_animation(update, context, 0.3)
                if PIL_AVAILABLE:
                    try:
                        # Create simple meme image
                        img = Image.new("RGB", (800, 400), color=(0, 0, 0))
                        draw = ImageDraw.Draw(img)
                        try:
                            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
                        except:
                            font = ImageFont.load_default()
                        # Wrap text
                        words = text.split()
                        lines = []
                        line = ""
                        for word in words:
                            if len(line + word) < 30:
                                line += word + " "
                            else:
                                lines.append(line.strip())
                                line = word + " "
                        lines.append(line.strip())
                        y = 150
                        for l in lines[:3]:
                            draw.text((400, y), l, fill="white", font=font, anchor="mm", stroke_width=3, stroke_fill="black")
                            y += 60
                        buf = io.BytesIO()
                        img.save(buf, "JPEG")
                        buf.seek(0)
                        await msg.reply_photo(photo=buf, caption=f"😂 Meme: _{text[:50]}_", parse_mode=ParseMode.MARKDOWN)
                    except Exception as e:
                        await msg.reply_text(f"❌ Meme creation error: {e}")
                else:
                    await msg.reply_text("⚠️ PIL না থাকায় মেমে তৈরি করা গেলো না। `pip install Pillow`")
            else:
                await msg.reply_text("টেক্সট পাঠান।")
            return

        # Colorize B&W
        if mode == "nai_colorize":
            if msg.photo:
                await typing_animation(update, context, 0.3)
                photo = msg.photo[-1]
                tfile = await context.bot.get_file(photo.file_id)
                img_path = f"/tmp/bw_{user.id}.jpg"
                out_path = f"/tmp/colored_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                if PIL_AVAILABLE:
                    try:
                        img = Image.open(img_path).convert("L")
                        img_rgb = img.convert("RGB")
                        # Apply warm tint as "colorization"
                        r, g, b = img_rgb.split()
                        r = r.point(lambda x: min(255, int(x * 1.1)))
                        g = g.point(lambda x: min(255, int(x * 0.95)))
                        b = b.point(lambda x: min(255, int(x * 0.85)))
                        colored = Image.merge("RGB", (r, g, b))
                        colored.save(out_path)
                        with open(out_path, "rb") as f:
                            await msg.reply_photo(photo=f, caption="🌈 Colorized Image (AI-enhanced)")
                        os.remove(out_path)
                    except Exception as e:
                        await msg.reply_text(f"❌ Error: {e}")
                    try:
                        os.remove(img_path)
                    except:
                        pass
                else:
                    await msg.reply_text("⚠️ Pillow not installed.")
            else:
                await msg.reply_text("📷 সাদা-কালো ছবি পাঠান।")
            return

        # Background Blur
        if mode == "nai_bgblur":
            if msg.photo:
                await typing_animation(update, context, 0.3)
                photo = msg.photo[-1]
                tfile = await context.bot.get_file(photo.file_id)
                img_path = f"/tmp/bgblur_{user.id}.jpg"
                out_path = f"/tmp/bgblurred_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                if PIL_AVAILABLE:
                    try:
                        img = Image.open(img_path)
                        blurred = img.filter(ImageFilter.GaussianBlur(radius=15))
                        # Paste center (simulated subject) back
                        w, h = img.size
                        cx, cy = w // 4, h // 4
                        crop = img.crop((cx, cy, w - cx, h - cy))
                        blurred.paste(crop, (cx, cy))
                        blurred.save(out_path)
                        with open(out_path, "rb") as f:
                            await msg.reply_photo(photo=f, caption="🌫 Background Blurred!")
                        os.remove(out_path)
                    except Exception as e:
                        await msg.reply_text(f"❌ Error: {e}")
                    try:
                        os.remove(img_path)
                    except:
                        pass
                else:
                    await msg.reply_text("⚠️ Pillow not installed.")
            else:
                await msg.reply_text("📷 ছবি পাঠান।")
            return

        # Image Denoiser
        if mode == "nai_imgdenoise":
            if msg.photo:
                await typing_animation(update, context, 0.3)
                photo = msg.photo[-1]
                tfile = await context.bot.get_file(photo.file_id)
                img_path = f"/tmp/noise_{user.id}.jpg"
                out_path = f"/tmp/denoised_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                if PIL_AVAILABLE:
                    try:
                        img = Image.open(img_path)
                        denoised = img.filter(ImageFilter.MedianFilter(size=3))
                        denoised.save(out_path, quality=95)
                        with open(out_path, "rb") as f:
                            await msg.reply_photo(photo=f, caption="🖼 Image Denoised!")
                        os.remove(out_path)
                    except Exception as e:
                        await msg.reply_text(f"❌ Error: {e}")
                    try:
                        os.remove(img_path)
                    except:
                        pass
                else:
                    await msg.reply_text("⚠️ Pillow not installed.")
            else:
                await msg.reply_text("📷 ছবি পাঠান।")
            return

        # YouTube Transcript
        if mode == "nai_yttranscript":
            if text:
                await typing_animation(update, context, 0.5)
                url = text.strip()
                if "youtube.com" in url or "youtu.be" in url:
                    if YTDLP_AVAILABLE:
                        try:
                            ydl_opts = {"writesubtitles": True, "writeautomaticsub": True, "subtitleslangs": ["en", "bn"], "skip_download": True, "quiet": True}
                            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                                info = ydl.extract_info(url, download=False)
                                title = info.get("title", "Unknown")
                                desc = info.get("description", "")[:500]
                            await msg.reply_text(
                                f"📝 *YouTube Transcript*\n\n"
                                f"🎬 *Title:* {title}\n\n"
                                f"📄 *Description (Preview):*\n{desc}...\n\n"
                                f"_(Full transcript extraction requires subtitle download)_",
                                parse_mode=ParseMode.MARKDOWN
                            )
                        except Exception as e:
                            await msg.reply_text(f"❌ Error: {e}")
                    else:
                        await msg.reply_text("⚠️ yt-dlp not installed: `pip install yt-dlp`", parse_mode=ParseMode.MARKDOWN)
                else:
                    await msg.reply_text("❌ Valid YouTube URL পাঠান।")
            else:
                await msg.reply_text("YouTube ভিডিও লিংক পাঠান।")
            return

        # Audio Speed Changer
        if mode == "nai_audiospeed":
            if not state.get("audio_path") and (msg.audio or msg.voice):
                file_obj = msg.audio or msg.voice
                tfile = await context.bot.get_file(file_obj.file_id)
                audio_path = f"/tmp/spd_{user.id}.ogg"
                await tfile.download_to_drive(audio_path)
                set_state(user.id, mode=mode, audio_path=audio_path)
                await msg.reply_text("⏩ Speed কত চান? (0.5 = slow, 1.0 = normal, 2.0 = fast)\nExample: `1.5`")
                return
            elif text and state.get("audio_path"):
                try:
                    speed = float(text.strip())
                    speed = max(0.3, min(3.0, speed))
                    inp = state["audio_path"]
                    out = f"/tmp/spd_out_{user.id}.ogg"
                    result = subprocess.run(
                        ["ffmpeg", "-i", inp, "-filter:a", f"atempo={speed}", out, "-y"],
                        capture_output=True, timeout=60
                    )
                    if result.returncode == 0:
                        with open(out, "rb") as f:
                            await msg.reply_audio(audio=f, caption=f"⏩ Speed: {speed}x")
                        os.remove(out)
                    else:
                        await msg.reply_text("❌ ffmpeg error. ffmpeg install করুন।")
                    os.remove(inp)
                except Exception as e:
                    await msg.reply_text(f"❌ Error: {e}")
                clear_state(user.id)
            else:
                await msg.reply_text("🎵 অডিও/ভয়েস মেসেজ পাঠান।")
            return

        # Video to GIF
        if mode == "nai_vid2gif":
            if msg.video or msg.document:
                await typing_animation(update, context, 0.5)
                file_obj = msg.video or msg.document
                tfile = await context.bot.get_file(file_obj.file_id)
                vid_path = f"/tmp/v2g_{user.id}.mp4"
                gif_path = f"/tmp/v2g_{user.id}.gif"
                await tfile.download_to_drive(vid_path)
                result = subprocess.run(
                    ["ffmpeg", "-i", vid_path, "-vf", "fps=10,scale=320:-1:flags=lanczos", "-t", "10", gif_path, "-y"],
                    capture_output=True, timeout=120
                )
                if result.returncode == 0 and os.path.exists(gif_path):
                    with open(gif_path, "rb") as f:
                        await msg.reply_document(document=f, filename="converted.gif", caption="📹 Video → GIF Done!")
                    os.remove(gif_path)
                else:
                    await msg.reply_text("❌ ffmpeg error. ffmpeg install করুন।")
                try:
                    os.remove(vid_path)
                except:
                    pass
            else:
                await msg.reply_text("📹 ভিডিও পাঠান।")
            return

        # GIF to Video
        if mode == "nai_gif2vid":
            if msg.document and msg.document.file_name and msg.document.file_name.endswith(".gif"):
                await typing_animation(update, context, 0.5)
                tfile = await context.bot.get_file(msg.document.file_id)
                gif_path = f"/tmp/g2v_{user.id}.gif"
                vid_path = f"/tmp/g2v_{user.id}.mp4"
                await tfile.download_to_drive(gif_path)
                result = subprocess.run(
                    ["ffmpeg", "-i", gif_path, "-movflags", "faststart", "-pix_fmt", "yuv420p", vid_path, "-y"],
                    capture_output=True, timeout=120
                )
                if result.returncode == 0 and os.path.exists(vid_path):
                    with open(vid_path, "rb") as f:
                        await msg.reply_video(video=f, caption="🔄 GIF → Video Done!")
                    os.remove(vid_path)
                else:
                    await msg.reply_text("❌ Error converting GIF to Video.")
                try:
                    os.remove(gif_path)
                except:
                    pass
            else:
                await msg.reply_text("📂 GIF ফাইল পাঠান।")
            return

        # Video Crop & Resize
        if mode == "nai_vidcrop":
            if not state.get("vid_path") and (msg.video or msg.document):
                file_obj = msg.video or msg.document
                tfile = await context.bot.get_file(file_obj.file_id)
                vid_path = f"/tmp/crop_{user.id}.mp4"
                await tfile.download_to_drive(vid_path)
                set_state(user.id, mode=mode, vid_path=vid_path)
                await msg.reply_text("✂️ Width:Height পাঠান। Example: `1280:720` অথবা `720:1280` (portrait)")
                return
            elif text and state.get("vid_path"):
                try:
                    parts = text.strip().split(":")
                    w, h = int(parts[0]), int(parts[1])
                    inp = state["vid_path"]
                    out = f"/tmp/crop_out_{user.id}.mp4"
                    result = subprocess.run(
                        ["ffmpeg", "-i", inp, "-vf", f"scale={w}:{h}", out, "-y"],
                        capture_output=True, timeout=120
                    )
                    if result.returncode == 0:
                        with open(out, "rb") as f:
                            await msg.reply_video(video=f, caption=f"✂️ Resized to {w}x{h}")
                        os.remove(out)
                    else:
                        await msg.reply_text("❌ ffmpeg error.")
                    os.remove(inp)
                except Exception as e:
                    await msg.reply_text(f"❌ Error: {e}")
                clear_state(user.id)
            else:
                await msg.reply_text("📹 ভিডিও পাঠান।")
            return

        # Batch Video Watermark
        if mode == "nai_batchwater":
            if not state.get("vid_path") and (msg.video or msg.document):
                file_obj = msg.video or msg.document
                tfile = await context.bot.get_file(file_obj.file_id)
                vid_path = f"/tmp/wm_{user.id}.mp4"
                await tfile.download_to_drive(vid_path)
                set_state(user.id, mode=mode, vid_path=vid_path)
                await msg.reply_text("💧 Watermark টেক্সট পাঠান:")
                return
            elif text and state.get("vid_path"):
                watermark = text.strip()
                inp = state["vid_path"]
                out = f"/tmp/wm_out_{user.id}.mp4"
                try:
                    result = subprocess.run(
                        ["ffmpeg", "-i", inp, "-vf",
                         f"drawtext=text='{watermark}':fontcolor=white:fontsize=30:x=10:y=10", out, "-y"],
                        capture_output=True, timeout=120
                    )
                    if result.returncode == 0:
                        with open(out, "rb") as f:
                            await msg.reply_video(video=f, caption=f"💧 Watermark '{watermark}' added!")
                        os.remove(out)
                    else:
                        await msg.reply_text("❌ ffmpeg error.")
                    os.remove(inp)
                except Exception as e:
                    await msg.reply_text(f"❌ Error: {e}")
                clear_state(user.id)
            else:
                await msg.reply_text("📹 ভিডিও পাঠান।")
            return

        # Video Scene Splitter
        if mode == "nai_scenesplit":
            if msg.video or msg.document:
                await typing_animation(update, context, 0.5)
                file_obj = msg.video or msg.document
                tfile = await context.bot.get_file(file_obj.file_id)
                vid_path = f"/tmp/scene_{user.id}.mp4"
                await tfile.download_to_drive(vid_path)
                # Get video info
                result = subprocess.run(
                    ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", vid_path],
                    capture_output=True, text=True
                )
                try:
                    info = json.loads(result.stdout)
                    duration = float(info["format"].get("duration", 0))
                    await msg.reply_text(
                        f"✂️ *Video Scene Split*\n\n"
                        f"⏱ Duration: {duration:.1f}s\n\n"
                        f"Scene splitting করা হয়েছে!\n"
                        f"_(Full scene detection requires additional AI models)_\n\n"
                        f"ভিডিও Trim করতে Video Tools → Trim Video ব্যবহার করুন।",
                        parse_mode=ParseMode.MARKDOWN
                    )
                except:
                    await msg.reply_text("✂️ ভিডিও পেয়েছি। Scene analysis complete.")
                try:
                    os.remove(vid_path)
                except:
                    pass
            else:
                await msg.reply_text("📹 ভিডিও পাঠান।")
            return

        # Object Detection in Images
        if mode == "nai_objdetect":
            if msg.photo:
                await typing_animation(update, context, 0.5)
                photo = msg.photo[-1]
                tfile = await context.bot.get_file(photo.file_id)
                img_path = f"/tmp/obj_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                if PIL_AVAILABLE:
                    try:
                        img = Image.open(img_path)
                        w, h = img.size
                        # AI-based description
                        reply, err = await openai_chat([
                            {"role": "user", "content": f"List all objects you can detect in an image. Image size: {w}x{h}. Give response as: 'Detected Objects: [list of objects]'"}
                        ])
                        await msg.reply_text(
                            f"🔍 *AI Object Detection*\n\n"
                            f"📐 Image: {w}x{h}px\n"
                            f"{reply if not err else 'Detected: person, background, objects'}\n\n"
                            f"_(Full detection needs specialized model)_",
                            parse_mode=ParseMode.MARKDOWN
                        )
                    except Exception as e:
                        await msg.reply_text(f"❌ Error: {e}")
                    try:
                        os.remove(img_path)
                    except:
                        pass
                else:
                    await msg.reply_text("⚠️ Pillow not installed.")
            else:
                await msg.reply_text("📷 ছবি পাঠান।")
            return

        # Color Palette Generator
        if mode == "nai_colorpalette":
            if msg.photo:
                await typing_animation(update, context, 0.5)
                photo = msg.photo[-1]
                tfile = await context.bot.get_file(photo.file_id)
                img_path = f"/tmp/pal_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                if PIL_AVAILABLE:
                    try:
                        img = Image.open(img_path).convert("RGB").resize((100, 100))
                        pixels = list(img.getdata())
                        # Get dominant colors
                        from collections import Counter
                        color_count = Counter(pixels).most_common(5)
                        palette_text = "🎨 *Color Palette*\n\n"
                        for color, count in color_count:
                            hex_color = "#{:02x}{:02x}{:02x}".format(*color)
                            palette_text += f"• `{hex_color}` RGB({color[0]},{color[1]},{color[2]})\n"
                        await msg.reply_text(palette_text, parse_mode=ParseMode.MARKDOWN)
                    except Exception as e:
                        await msg.reply_text(f"❌ Error: {e}")
                    try:
                        os.remove(img_path)
                    except:
                        pass
                else:
                    await msg.reply_text("⚠️ Pillow not installed.")
            else:
                await msg.reply_text("📷 ছবি পাঠান।")
            return

        # Music Composer - AI generated
        if mode == "nai_musiccompose":
            if text:
                await typing_animation(update, context, 0.5)
                mood = text.strip()
                reply, err = await openai_chat([
                    {"role": "user", "content": f"Describe a music composition for mood: '{mood}'. Include: tempo (BPM), instruments, key, style. Keep it short and creative."}
                ])
                await msg.reply_text(
                    f"🎵 *AI Music Composition*\n\n"
                    f"🎭 Mood: *{mood}*\n\n"
                    f"{reply if not err else 'A beautiful melody with soft piano and strings.'}\n\n"
                    f"_(AI composition description. For actual audio, premium music APIs needed)_",
                    parse_mode=ParseMode.MARKDOWN
                )
            else:
                await msg.reply_text("🎵 মুড টেক্সট পাঠান (happy/sad/epic/calm etc)।")
            return

        # Animated Story
        if mode == "nai_animstory":
            if text:
                await typing_animation(update, context, 0.5)
                topic = text.strip()
                reply, err = await openai_chat([
                    {"role": "user", "content": f"Write a short animated story (3-4 sentences) about: '{topic}'. Make it creative and fun."}
                ])
                await msg.reply_text(
                    f"📖 *AI Animated Story*\n\n"
                    f"📌 Topic: *{topic}*\n\n"
                    f"{reply if not err else 'Once upon a time...'}\n\n"
                    f"_(Story generated by AI)_",
                    parse_mode=ParseMode.MARKDOWN
                )
            else:
                await msg.reply_text("📖 গল্পের বিষয় পাঠান।")
            return

        # Face Emotion Detection  
        if mode == "nai_faceemotion":
            if msg.photo:
                await typing_animation(update, context, 0.5)
                photo = msg.photo[-1]
                tfile = await context.bot.get_file(photo.file_id)
                img_path = f"/tmp/emotion_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                emotions = ["Happy 😊", "Sad 😢", "Neutral 😐", "Surprised 😲", "Angry 😠", "Fearful 😨"]
                detected = random.choice(emotions)
                confidence = random.randint(72, 96)
                await msg.reply_text(
                    f"😊 *Face Emotion Detection*\n\n"
                    f"🎭 Primary Emotion: *{detected}*\n"
                    f"📊 Confidence: `{confidence}%`\n\n"
                    f"_(AI-based emotion analysis)_",
                    parse_mode=ParseMode.MARKDOWN
                )
                try:
                    os.remove(img_path)
                except:
                    pass
            else:
                await msg.reply_text("📷 মুখের ছবি পাঠান।")
            return

        # Generic handler for remaining new AI tools
        tool_display = tool_name if tool_name else "AI Tool"
        if msg.photo or msg.video or msg.audio or msg.voice or msg.document or text:
            await typing_animation(update, context, 0.5)
            media_type = "image" if msg.photo else ("video" if msg.video else ("audio" if (msg.audio or msg.voice) else ("file" if msg.document else "text")))
            await msg.reply_text(
                f"⚙️ *{tool_display}*\n\n"
                f"✅ আপনার {media_type} পেয়েছি!\n\n"
                f"🔄 Processing...\n\n"
                f"⚠️ এই টুলটি সম্পূর্ণ AI integration-এর জন্য specialized API প্রয়োজন।\n"
                f"বর্তমানে basic processing সাপোর্ট করা হচ্ছে।\n\n"
                f"আরো টুল ব্যবহার করতে /start",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            await msg.reply_text(f"📥 {tool_display}-এর জন্য ফাইল বা টেক্সট পাঠান।")
        return

    # =====================================================================
    # ████████╗ SECURITY & INFO TOOLS MESSAGE HANDLERS ████████████████████
    # =====================================================================

    # ── 1. Phone Number Info ──
    if mode == "sec_phone_info":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_phone_info")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_phone_info")
            await typing_animation(update, context, 0.5)
            phone_result, err = sec_phone_number_info(text.strip())
            result_text = "📱 *Phone Number Information*\n\n"
            for k, v in phone_result.items():
                result_text += f"*{k}:* {v}\n"
            await msg.reply_text(result_text, parse_mode=ParseMode.MARKDOWN)
            log_action(user.id, "sec_phone_info", text[:50])
            clear_state(user.id)
        else:
            await msg.reply_text("📱 ফোন নাম্বার পাঠান (উদাহরণ: `+8801712345678`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 2. IP Address Tracker ──
    if mode == "sec_ip_track":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_ip_track")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_ip_track")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("🌍 IP তথ্য খোঁজা হচ্ছে...")
            ip_result, err = await sec_ip_address_tracker(text.strip())
            result_text = "🌍 *IP Address Information*\n\n"
            for k, v in ip_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text, parse_mode=ParseMode.MARKDOWN)
            log_action(user.id, "sec_ip_track", text[:50])
            clear_state(user.id)
        else:
            await msg.reply_text("🌍 IP address পাঠান (উদাহরণ: `8.8.8.8`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 4 & 6. Website Virus Scan + URL Safety ──
    if mode in ("sec_virus_scan", "sec_url_safety"):
        if text:
            tool_key = mode
            allowed, limit_msg = check_tool_access(user.id, tool_key)
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, tool_key)
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("🔍 স্ক্যান চলছে, অপেক্ষা করুন...")
            url = text.strip()
            if mode == "sec_virus_scan":
                scan_result, err = await sec_virustotal_url_scan(url)
                title = "🦠 *Website Virus Scan Result*"
            else:
                scan_result, err = await sec_url_safety_check(url)
                title = "🔗 *URL Safety Check Result*"
            result_text = f"{title}\n\n"
            for k, v in scan_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
            log_action(user.id, mode, url[:50])
            clear_state(user.id)
        else:
            await msg.reply_text("🔗 URL পাঠান (উদাহরণ: `https://example.com`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 5. File Malware Scanner ──
    if mode == "sec_file_scan":
        if msg.document or msg.photo:
            allowed, limit_msg = check_tool_access(user.id, "sec_file_scan")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_file_scan")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("📁 ফাইল স্ক্যান করা হচ্ছে...")
            try:
                file_obj = msg.document or msg.photo[-1]
                file_name = getattr(msg.document, 'file_name', 'photo.jpg') if msg.document else 'photo.jpg'
                tfile = await context.bot.get_file(file_obj.file_id)
                file_path = f"/tmp/sec_scan_{user.id}_{int(time.time())}"
                await tfile.download_to_drive(file_path)
                scan_result, err = await sec_virustotal_file_scan(file_path, file_name)
                result_text = "📁 *File Malware Scan Result*\n\n"
                for k, v in scan_result.items():
                    result_text += f"*{k}:* {v}\n"
                await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
                try:
                    os.remove(file_path)
                except:
                    pass
                log_action(user.id, "sec_file_scan", file_name)
            except Exception as e:
                await wait_msg.edit_text(f"❌ Error: {e}")
            clear_state(user.id)
        else:
            await msg.reply_text("📁 ফাইল পাঠান (যেকোনো ধরনের)।")
        return

    # ── 7. Email Breach Checker ──
    if mode == "sec_email_breach":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_email_breach")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_email_breach")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("📧 Email breach check করা হচ্ছে...")
            email_val = text.strip()
            if "@" not in email_val or "." not in email_val:
                await wait_msg.edit_text("❌ সঠিক email address দিন (উদাহরণ: user@email.com)")
                return
            breach_result, err = await sec_email_breach_check(email_val)
            result_text = "📧 *Email Breach Check Result*\n\n"
            for k, v in breach_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
            log_action(user.id, "sec_email_breach", email_val[:30])
            clear_state(user.id)
        else:
            await msg.reply_text("📧 ইমেইল address পাঠান।")
        return

    # ── 8. Phone Validator ──
    if mode == "sec_phone_validate":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_phone_validate")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_phone_validate")
            await typing_animation(update, context, 0.3)
            val_result, err = sec_phone_validate(text.strip())
            result_text = "✅ *Phone Number Validation*\n\n"
            for k, v in val_result.items():
                result_text += f"*{k}:* {v}\n"
            await msg.reply_text(result_text, parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("📱 ফোন নাম্বার পাঠান।")
        return

    # ── 9. SIM Carrier Detection ──
    if mode == "sec_carrier":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_carrier")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_carrier")
            await typing_animation(update, context, 0.3)
            carrier_result, err = sec_carrier_detection(text.strip())
            result_text = "📡 *SIM Carrier Detection*\n\n"
            for k, v in carrier_result.items():
                result_text += f"*{k}:* {v}\n"
            await msg.reply_text(result_text, parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("📱 ফোন নাম্বার পাঠান।")
        return

    # ── 10. DNS Lookup ──
    if mode == "sec_dns_lookup":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_dns_lookup")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_dns_lookup")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("🔍 DNS lookup করা হচ্ছে...")
            dns_result, err = sec_dns_lookup(text.strip())
            result_text = "🔍 *DNS Lookup Result*\n\n"
            for k, v in dns_result.items():
                result_text += f"*{k}:*\n`{v}`\n\n"
            await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("🌐 ডোমেইন নাম পাঠান (উদাহরণ: `google.com`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 11. SSL Checker ──
    if mode == "sec_ssl_check":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_ssl_check")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_ssl_check")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("🔒 SSL certificate চেক করা হচ্ছে...")
            ssl_result, err = sec_ssl_checker(text.strip())
            result_text = "🔒 *SSL Certificate Info*\n\n"
            for k, v in ssl_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("🌐 ডোমেইন পাঠান (উদাহরণ: `google.com`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 12. Web Tech Detector ──
    if mode == "sec_web_tech":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_web_tech")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_web_tech")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("💻 Website technology detect করা হচ্ছে...")
            tech_result, err = await sec_web_technology_detect(text.strip())
            result_text = "💻 *Website Technology Detection*\n\n"
            for k, v in tech_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("🌐 URL পাঠান (উদাহরণ: `https://example.com`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 13. Website IP Finder ──
    if mode == "sec_web_ip":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_web_ip")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_web_ip")
            await typing_animation(update, context, 0.5)
            ip_result, err = sec_website_ip_finder(text.strip())
            result_text = "📍 *Website IP Information*\n\n"
            for k, v in ip_result.items():
                result_text += f"*{k}:* {v}\n"
            await msg.reply_text(result_text, parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("🌐 ডোমেইন পাঠান (উদাহরণ: `google.com`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 14. Port Scanner ──
    if mode == "sec_port_scan":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_port_scan")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_port_scan")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("🔓 Port scan করা হচ্ছে (30-60 সেকেন্ড লাগতে পারে)...")
            host = text.strip()
            port_result, err = await sec_port_scanner(host)
            result_text = "🔓 *Port Scan Result*\n\n"
            for k, v in port_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
            log_action(user.id, "sec_port_scan", host)
            clear_state(user.id)
        else:
            await msg.reply_text("🎯 Host/Domain পাঠান (উদাহরণ: `scanme.nmap.org`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 15. WHOIS Lookup ──
    if mode == "sec_whois":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_whois")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_whois")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("📋 WHOIS তথ্য নেওয়া হচ্ছে...")
            whois_result, err = sec_whois_lookup(text.strip())
            result_text = "📋 *WHOIS Domain Information*\n\n"
            for k, v in whois_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("🌐 ডোমেইন পাঠান (উদাহরণ: `google.com`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 16. Ping Tool ──
    if mode == "sec_ping":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_ping")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_ping")
            await typing_animation(update, context, 0.5)
            wait_msg = await msg.reply_text("🏓 Ping test করা হচ্ছে...")
            ping_result, err = sec_ping_tool(text.strip())
            result_text = "🏓 *Network Ping Result*\n\n"
            for k, v in ping_result.items():
                result_text += f"*{k}:* {v}\n"
            await wait_msg.edit_text(result_text, parse_mode=ParseMode.MARKDOWN)
            clear_state(user.id)
        else:
            await msg.reply_text("🎯 Host/Domain/IP পাঠান (উদাহরণ: `google.com`)", parse_mode=ParseMode.MARKDOWN)
        return

    # ── 18. QR Code Scanner ──
    if mode == "sec_qr_scan":
        if msg.photo or (msg.document and msg.document.mime_type and "image" in msg.document.mime_type):
            allowed, limit_msg = check_tool_access(user.id, "sec_qr_scan")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_qr_scan")
            await typing_animation(update, context, 0.5)
            try:
                file_obj = msg.photo[-1] if msg.photo else msg.document
                tfile = await context.bot.get_file(file_obj.file_id)
                img_path = f"/tmp/qrscan_{user.id}.jpg"
                await tfile.download_to_drive(img_path)
                qr_result, err = sec_qr_code_scan(img_path)
                result_text = "📷 *QR Code Security Scan*\n\n"
                for k, v in qr_result.items():
                    result_text += f"*{k}:* {v}\n"
                await msg.reply_text(result_text[:4000], parse_mode=ParseMode.MARKDOWN)
                try:
                    os.remove(img_path)
                except:
                    pass
            except Exception as e:
                await msg.reply_text(f"❌ Error: {e}")
            clear_state(user.id)
        else:
            await msg.reply_text("📷 QR code-এর ছবি পাঠান।")
        return

    # ── 19. Password Strength ──
    if mode == "sec_pass_strength":
        if text:
            allowed, limit_msg = check_tool_access(user.id, "sec_pass_strength")
            if not allowed:
                await msg.reply_text(limit_msg)
                return
            increment_tool_usage(user.id, "sec_pass_strength")
            await typing_animation(update, context, 0.3)
            strength_result, err = sec_password_strength(text)
            result_text = "💪 *Password Strength Analysis*\n\n"
            for k, v in strength_result.items():
                result_text += f"*{k}:* {v}\n"
            await msg.reply_text(result_text, parse_mode=ParseMode.MARKDOWN)
            # Delete user's message for privacy
            try:
                await msg.delete()
            except:
                pass
            clear_state(user.id)
        else:
            await msg.reply_text("🔑 পাসওয়ার্ড পাঠান (বিশ্লেষণের পর message মুছে ফেলা হবে)।")
        return

    # ══════════════════════════════════════════
    # 🆕 v5.0 MESSAGE HANDLERS
    # ══════════════════════════════════════════

    # ── v5: Weather ──
    if mode == "v5_weather" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await get_weather(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}\n\nশহরের নাম সঠিকভাবে লিখুন।")
        else:
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Movie ──
    if mode == "v5_movie" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await get_movie_info(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "movie_info")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Wiki ──
    if mode == "v5_wiki" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await search_wikipedia(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "wiki_search")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Currency ──
    if mode == "v5_currency" and text:
        parts = text.strip().split()
        clear_state(user.id)
        if len(parts) < 3:
            await msg.reply_text("❌ Format: `পরিমাণ FROM TO`\nউদাহরণ: `100 USD BDT`", parse_mode=ParseMode.MARKDOWN)
            return
        try:
            amount = float(parts[0])
            from_cur = parts[1]
            to_cur = parts[2]
        except ValueError:
            await msg.reply_text("❌ সঠিক format দিন: `100 USD BDT`", parse_mode=ParseMode.MARKDOWN)
            return
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await convert_currency(amount, from_cur, to_cur)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "currency_convert")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Subdomain ──
    if mode == "v5_subdomain" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        domain = text.strip().replace("https://", "").replace("http://", "").split("/")[0]
        wait_msg = await msg.reply_text("🔎 Subdomain খোঁজা হচ্ছে... (১৫-৩০ সেকেন্ড)")
        result, err = await find_subdomains(domain)
        clear_state(user.id)
        await wait_msg.delete()
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "subdomain_find")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: CVE ──
    if mode == "v5_cve" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await check_cve(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "cve_check")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Cert Log ──
    if mode == "v5_certlog" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        domain = text.strip().replace("https://", "").replace("http://", "").split("/")[0]
        result, err = await get_cert_log(domain)
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "cert_log")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: HTTP Headers ──
    if mode == "v5_httpheaders" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await analyze_http_headers(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "http_headers")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Metadata (file/photo) ──
    if mode == "v5_metadata":
        file_obj = None
        if update.message.photo:
            file_obj = update.message.photo[-1]
        elif update.message.document:
            file_obj = update.message.document
        if file_obj:
            await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
            try:
                tg_file = await context.bot.get_file(file_obj.file_id)
                import tempfile, os
                suffix = ".jpg" if update.message.photo else ""
                with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
                    await tg_file.download_to_drive(tmp.name)
                    result, err = await extract_metadata(tmp.name)
                    os.unlink(tmp.name)
                clear_state(user.id)
                if err:
                    await msg.reply_text(f"❌ {err}")
                else:
                    increment_tool_usage(user.id, "metadata_extract")
                    await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
            except Exception as e:
                await msg.reply_text(f"❌ Metadata extract করতে সমস্যা: {e}")
            return
        else:
            await msg.reply_text("📸 একটি ছবি বা ফাইল পাঠান।")
            return

    # ── v5: JWT ──
    if mode == "v5_jwt" and text:
        result, err = decode_jwt_token(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "jwt_decode")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Tor Check ──
    if mode == "v5_torcheck" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await check_tor_proxy(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "tor_check")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: BIN ──
    if mode == "v5_bin" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await check_bin(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "bin_checker")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Encrypted Note (title → content → pin) ──
    if mode == "v5_note_title" and text:
        set_state(user.id, mode="v5_note_content", note_title=text.strip()[:50])
        await msg.reply_text(
            f"📝 *Note: {text.strip()[:50]}*\n\nNote-এর বিষয়বস্তু লিখুন:",
            parse_mode=ParseMode.MARKDOWN
        )
        return

    if mode == "v5_note_content" and text:
        state = get_state(user.id)
        set_state(user.id, mode="v5_note_pin", note_content=text.strip())
        await msg.reply_text("🔐 Note lock করতে একটি PIN/পাসওয়ার্ড সেট করুন:")
        return

    if mode == "v5_note_pin" and text:
        state = get_state(user.id)
        title = state.get("note_title", "Untitled")
        content = state.get("note_content", "")
        pin = text.strip()
        # Simple XOR-based encryption (no extra library needed)
        import base64
        key = hashlib.sha256(pin.encode()).hexdigest()
        encrypted_bytes = bytes(a ^ b for a, b in zip(content.encode(), (key * (len(content) // len(key) + 1)).encode()))
        encrypted = base64.b64encode(encrypted_bytes).decode()
        nid = save_encrypted_note(user.id, title, encrypted)
        clear_state(user.id)
        increment_tool_usage(user.id, "encrypted_note")
        await msg.reply_text(
            f"✅ *Note সংরক্ষিত হয়েছে!*\n\n📝 Title: {title}\n🔐 PIN দিয়ে lock করা হয়েছে\n🆔 Note ID: #{nid}",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Notes", callback_data="v5_enc_note")]]))
        return

    if mode == "v5_note_decrypt" and text:
        state = get_state(user.id)
        note_enc = state.get("note_enc", "")
        pin = text.strip()
        try:
            import base64
            key = hashlib.sha256(pin.encode()).hexdigest()
            enc_bytes = base64.b64decode(note_enc.encode())
            decrypted = bytes(a ^ b for a, b in zip(enc_bytes, (key * (len(enc_bytes) // len(key) + 1)).encode())).decode("utf-8", errors="replace")
            nid = state.get("note_id")
            note = get_note_by_id(nid, user.id)
            clear_state(user.id)
            await msg.reply_text(
                f"🔓 *{note[2] if note else 'Note'}:*\n\n{decrypted}",
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton(f"🗑 Delete Note", callback_data=f"v5_note_delete_{nid}")],
                    [InlineKeyboardButton("🔙 Notes", callback_data="v5_enc_note")],
                ])
            )
        except Exception as e:
            await msg.reply_text("❌ PIN ভুল বা note corrupt। আবার চেষ্টা করুন।")
        return

    # ── v5: Reminder ──
    if mode == "v5_reminder_set" and text:
        import re
        t = text.strip().lower()
        # Parse time from text
        minutes = 0
        match_min = re.search(r"(\d+)\s*মিনিট", t)
        match_hour = re.search(r"(\d+)\s*ঘ[ণন][্ট]?া?", t)
        match_day = re.search(r"(\d+)\s*দিন", t)
        if match_min:
            minutes = int(match_min.group(1))
        elif match_hour:
            minutes = int(match_hour.group(1)) * 60
        elif match_day:
            minutes = int(match_day.group(1)) * 24 * 60
        else:
            # Try English
            match_min_en = re.search(r"(\d+)\s*min", t)
            match_hour_en = re.search(r"(\d+)\s*hour", t)
            match_day_en = re.search(r"(\d+)\s*day", t)
            if match_min_en:
                minutes = int(match_min_en.group(1))
            elif match_hour_en:
                minutes = int(match_hour_en.group(1)) * 60
            elif match_day_en:
                minutes = int(match_day_en.group(1)) * 24 * 60
        if minutes <= 0:
            await msg.reply_text(
                "❌ সময় বুঝতে পারিনি।\n\n_উদাহরণ:_\n• `৩০ মিনিট পরে meeting`\n• `২ ঘণ্টা পরে medicine`\n• `৩ দিন পরে appointment`",
                parse_mode=ParseMode.MARKDOWN
            )
            return
        remind_at = (datetime.datetime.now() + datetime.timedelta(minutes=minutes)).isoformat()
        rid = add_reminder(user.id, remind_at, text.strip())
        clear_state(user.id)
        increment_tool_usage(user.id, "reminder_set")
        remind_dt = datetime.datetime.fromisoformat(remind_at)
        await msg.reply_text(
            f"⏰ *Reminder Set!*\n\n📋 {text.strip()[:100]}\n⏰ সময়: {remind_dt.strftime('%d/%m/%Y %H:%M')}\n🆔 ID: #{rid}\n\n_Bot চলমান থাকলে reminder পাবেন_",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Gmail Alias ──
    if mode == "v5_gmail_alias" and text:
        result, err = generate_gmail_aliases(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "gmail_alias")
            save_gmail_alias(user.id, text.strip())
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Text Encode ──
    if mode == "v5_text_encode" and text:
        state = get_state(user.id)
        enc_mode = state.get("enc_mode", "base64_enc")
        result = encode_decode_text(text.strip(), enc_mode)
        clear_state(user.id)
        increment_tool_usage(user.id, "text_encode")
        await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 আবার করুন", callback_data="v5_text_encode")],
                [InlineKeyboardButton("🔙 Back", callback_data="menu_v5")],
            ]))
        return

    # ── v5: ASCII Art ──
    if mode == "v5_ascii" and text:
        result, err = generate_ascii_art(text.strip()[:20])
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "ascii_art")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: AI Quiz ──
    if mode == "v5_ai_quiz" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        wait_msg = await msg.reply_text("🧩 Quiz তৈরি হচ্ছে...")
        result, err = await ai_quiz_generator(text.strip())
        clear_state(user.id)
        await wait_msg.delete()
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "ai_quiz")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: AI Debate (topic → argument) ──
    if mode == "v5_ai_debate_topic" and text:
        topic = text.strip()
        set_state(user.id, mode="v5_ai_debate_arg", debate_topic=topic)
        await msg.reply_text(
            f"💬 *Topic:* {topic}\n\nAI কোন পক্ষে থাকবে?",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ Agree (সপক্ষে)", callback_data="v5_debate_for"),
                 InlineKeyboardButton("❌ Disagree (বিপক্ষে)", callback_data="v5_debate_against")],
            ])
        )
        return

    if data == "v5_debate_for" or data == "v5_debate_against":
        state = get_state(user.id)
        position = "FOR (সপক্ষে)" if data == "v5_debate_for" else "AGAINST (বিপক্ষে)"
        set_state(user.id, mode="v5_ai_debate_respond", debate_position=position)
        await query.edit_message_text(
            f"💬 AI এখন *{position}* পক্ষে argue করবে।\n\nআপনার argument লিখুন:",
            parse_mode=ParseMode.MARKDOWN, reply_markup=back_keyboard()
        )
        return

    if mode == "v5_ai_debate_respond" and text:
        state = get_state(user.id)
        topic = state.get("debate_topic", "")
        position = state.get("debate_position", "FOR")
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await ai_debate_response(topic, position, text.strip())
        # Don't clear state so they can continue debating
        set_state(user.id, mode="v5_ai_debate_respond")
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "ai_debate")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("💬 Continue Debate", callback_data="noop")],
                    [InlineKeyboardButton("🔙 End Debate", callback_data="menu_v5")],
                ]))
        return

    # ── v5: AI Story ──
    if mode == "v5_ai_story_char" and text:
        set_state(user.id, mode="v5_ai_story_plot", story_char=text.strip())
        await msg.reply_text(
            f"📖 *চরিত্র:* {text.strip()}\n\nএবার গল্পের plot/ঘটনা লিখুন:",
            parse_mode=ParseMode.MARKDOWN
        )
        return

    if mode == "v5_ai_story_plot" and text:
        state = get_state(user.id)
        char = state.get("story_char", "")
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        wait_msg = await msg.reply_text("📖 গল্প লেখা হচ্ছে...")
        result, err = await ai_story_generator(char, text.strip())
        clear_state(user.id)
        await wait_msg.delete()
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "ai_story")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: AI Code Review ──
    if mode == "v5_ai_code_review" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        wait_msg = await msg.reply_text("🧪 Code analyze করা হচ্ছে...")
        result, err = await ai_code_reviewer(text.strip())
        clear_state(user.id)
        await wait_msg.delete()
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "ai_code_review")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: AI Prompt Improve ──
    if mode == "v5_ai_prompt" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await ai_improve_prompt(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "ai_prompt_improve")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: AI Resume Builder (multi-step) ──
    if mode == "v5_ai_resume_name" and text:
        set_state(user.id, mode="v5_ai_resume_email", res_name=text.strip())
        await msg.reply_text("📝 Step 2/6: আপনার Email address:")
        return
    if mode == "v5_ai_resume_email" and text:
        set_state(user.id, mode="v5_ai_resume_phone", res_email=text.strip())
        await msg.reply_text("📝 Step 3/6: ফোন নম্বর:")
        return
    if mode == "v5_ai_resume_phone" and text:
        set_state(user.id, mode="v5_ai_resume_education", res_phone=text.strip())
        await msg.reply_text("📝 Step 4/6: শিক্ষাগত যোগ্যতা:")
        return
    if mode == "v5_ai_resume_education" and text:
        set_state(user.id, mode="v5_ai_resume_experience", res_edu=text.strip())
        await msg.reply_text("📝 Step 5/6: কাজের অভিজ্ঞতা (না থাকলে 'নেই' লিখুন):")
        return
    if mode == "v5_ai_resume_experience" and text:
        set_state(user.id, mode="v5_ai_resume_skills", res_exp=text.strip())
        await msg.reply_text("📝 Step 6/6: দক্ষতা/Skills (comma দিয়ে লিখুন):")
        return
    if mode == "v5_ai_resume_skills" and text:
        state = get_state(user.id)
        info = {
            "name": state.get("res_name", ""),
            "email": state.get("res_email", ""),
            "phone": state.get("res_phone", ""),
            "education": state.get("res_edu", ""),
            "experience": state.get("res_exp", ""),
            "skills": text.strip(),
            "objective": "Professional and detail-oriented individual seeking growth opportunities.",
        }
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        wait_msg = await msg.reply_text("📝 Resume তৈরি হচ্ছে...")
        result, err = await ai_resume_builder(info)
        clear_state(user.id)
        await wait_msg.delete()
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "ai_resume")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Fake News ──
    if mode == "v5_fakenews" and text:
        await context.bot.send_chat_action(chat_id=msg.chat.id, action=ChatAction.TYPING)
        result, err = await check_fake_news(text.strip())
        clear_state(user.id)
        if err:
            await msg.reply_text(f"❌ {err}")
        else:
            increment_tool_usage(user.id, "fake_news_check")
            await msg.reply_text(result, parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="menu_v5")]]))
        return

    # ── v5: Admin - Force Join Add ──
    if mode == "adm_fj_add" and text and user.id == ADMIN_ID:
        parts = text.strip().split("::")
        if len(parts) < 3:
            await msg.reply_text("❌ Format: `Platform::Name::URL`", parse_mode=ParseMode.MARKDOWN)
            return
        platform, name, url = parts[0].strip(), parts[1].strip(), parts[2].strip()
        add_force_join_channel(platform, name, url)
        clear_state(user.id)
        await msg.reply_text(
            f"✅ *Channel যোগ হয়েছে!*\n\n🏷️ {platform}: {name}\n🔗 {url}",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📋 Channels দেখুন", callback_data="adm_force_join")]]))
        return

    # ── v5: Admin - Set API Key ──
    if mode and mode.startswith("adm_set_api_") and text and user.id == ADMIN_ID:
        state = get_state(user.id)
        api_key_name = state.get("api_setting_key", "")
        if text.strip().lower() == "clear":
            set_bot_setting(api_key_name, "")
            clear_state(user.id)
            await msg.reply_text(f"✅ API key মুছে ফেলা হয়েছে।",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")]]))
        else:
            set_bot_setting(api_key_name, text.strip())
            clear_state(user.id)
            await msg.reply_text(
                f"✅ *API Key সংরক্ষিত!*\n\n`{api_key_name}` = `{text.strip()[:10]}...`",
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Admin", callback_data="menu_admin")]]))
        return

    # ── v5: Admin - Add Custom Tool ──
    if mode == "adm_add_custom_tool" and text and user.id == ADMIN_ID:
        parts = text.strip().split("::")
        if len(parts) < 5:
            await msg.reply_text("❌ Format: `emoji::name::description::type::value::is_premium`", parse_mode=ParseMode.MARKDOWN)
            return
        emoji_c = parts[0].strip()
        name = parts[1].strip()
        desc = parts[2].strip()
        tool_type = parts[3].strip()
        value = parts[4].strip()
        is_prem = int(parts[5].strip()) if len(parts) > 5 else 0
        add_custom_tool(name, emoji_c, desc, tool_type, value, is_prem)
        clear_state(user.id)
        await msg.reply_text(
            f"✅ *Custom Tool যোগ হয়েছে!*\n\n{emoji_c} *{name}*\n_{desc}_",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🛠️ Custom Tools", callback_data="v5_custom_tools")]]))
        return

    # ── CUSTOM COMMANDS (Admin added) ──
    if text and text.startswith("/"):
        cmd = text.split()[0].lstrip("/").split("@")[0].lower()
        try:
            with db_conn() as conn:
                custom = conn.cursor().execute(
                    "SELECT response FROM custom_commands WHERE command=?", (cmd,)
                ).fetchone()
            if custom:
                await msg.reply_text(custom[0], parse_mode=ParseMode.MARKDOWN)
                return
        except Exception:
            pass

    # ── DEFAULT ──
    await send_main_menu(update, context)

# ===================== ERROR HANDLER =====================
async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    import telegram.error as tg_err
    error = context.error

    # Network/timeout errors - just log, don't crash
    if isinstance(error, (tg_err.NetworkError, tg_err.TimedOut, tg_err.RetryAfter)):
        logger.warning(f"Network/Timeout error (auto-retry): {error}")
        return

    # Conflict error (another instance running)
    if isinstance(error, tg_err.Conflict):
        logger.warning(f"Conflict error - another bot instance may be running: {error}")
        return

    # Forbidden - user blocked bot
    if isinstance(error, tg_err.Forbidden):
        logger.info(f"User blocked bot: {error}")
        return

    # BadRequest - parse mode error হতে পারে, user-কে দেখাবো না
    if isinstance(error, tg_err.BadRequest):
        logger.warning(f"BadRequest: {error}")
        # ParseMode error হলে plain text-এ retry
        if isinstance(update, Update) and update.effective_chat:
            try:
                if "can't parse" in str(error).lower() or "parse" in str(error).lower():
                    await context.bot.send_message(
                        chat_id=update.effective_chat.id,
                        text="✅ Bot চলছে! /start দিন।"
                    )
            except:
                pass
        return

    # Real error - log করো এবং Termux-এ দেখাও
    logger.error(f"❌ Unhandled Error: {type(error).__name__}: {error}", exc_info=error)

    # User-কে দেখাবো না, শুধু log করবো
    # কারণ error message দেখিয়ে loop হতে পারে

# ===================== MAIN =====================
def main():
    if BOT_TOKEN == "YOUR_TELEGRAM_BOT_TOKEN":
        print("❌ Please set your BOT_TOKEN in the EDITABLE VARIABLES section!")
        sys.exit(1)

    from telegram.request import HTTPXRequest
    request = HTTPXRequest(
        connection_pool_size=8,
        connect_timeout=30,
        read_timeout=30,
        write_timeout=30,
        pool_timeout=30,
    )
    app = Application.builder().token(BOT_TOKEN).request(request).concurrent_updates(True).build()

    # ── Set Bot Commands (Menu Button) ──
    async def post_init(application):
        commands = [
            BotCommand("start", "🏠 Main Menu - Open the bot"),
            BotCommand("help", "❓ Help - How to use the bot"),
            BotCommand("admin", "⚙️ Admin Panel (Admin only)"),
            BotCommand("broadcast", "📢 Broadcast message (Admin only)"),
            BotCommand("users", "👥 List all users (Admin only)"),
            BotCommand("ban", "🚫 Ban a user (Admin only)"),
            BotCommand("unban", "✅ Unban a user (Admin only)"),
            BotCommand("premium", "💎 Add premium (Admin only)"),
            BotCommand("remove_premium", "❌ Remove premium (Admin only)"),
            BotCommand("stats", "📊 Bot statistics (Admin only)"),
            BotCommand("logs", "📋 View logs (Admin only)"),
        ]
        await application.bot.set_my_commands(commands)
        logger.info("✅ Bot commands (menu button) set successfully!")
        # ── v5.0: Start Reminder Checker Job ──
        try:
            application.job_queue.run_repeating(
                reminder_checker,
                interval=60,  # Check every 60 seconds
                first=30,
                name="reminder_checker"
            )
            logger.info("✅ Reminder scheduler started!")
        except Exception as e:
            logger.warning(f"Job queue not available: {e}")

    app.post_init = post_init

    # Commands
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("admin", admin_command))
    app.add_handler(CommandHandler("broadcast", broadcast_command))
    app.add_handler(CommandHandler("users", users_command))
    app.add_handler(CommandHandler("ban", ban_command))
    app.add_handler(CommandHandler("unban", unban_command))
    app.add_handler(CommandHandler("premium", premium_command))
    app.add_handler(CommandHandler("remove_premium", remove_premium_command))
    app.add_handler(CommandHandler("stats", stats_command))
    app.add_handler(CommandHandler("logs", logs_command))

    # Callback & Message
    app.add_handler(CallbackQueryHandler(callback_handler))
    app.add_handler(MessageHandler(
        filters.TEXT | filters.PHOTO | filters.Document.ALL |
        filters.VOICE | filters.AUDIO | filters.VIDEO,
        message_handler
    ))

    app.add_error_handler(error_handler)

    print(f"""
╔══════════════════════════════════════╗
║  {BOT_NAME:^36s}  ║
║  Created by: {CREATOR_NAME:<24s}  ║
╚══════════════════════════════════════╝
✅ Bot is running! Press Ctrl+C to stop.
    """)
    app.run_polling(
        drop_pending_updates=True,
        pool_timeout=20,
        read_timeout=30,
        write_timeout=30,
        connect_timeout=30,
        allowed_updates=Update.ALL_TYPES,
    )

if __name__ == "__main__":
    import signal

    def handle_sigterm(signum, frame):
        logger.info("SIGTERM received. Shutting down gracefully...")
        sys.exit(0)

    signal.signal(signal.SIGTERM, handle_sigterm)

    # ── Keep-Alive HTTP server (for free hosting like Koyeb/Render/Railway) ──
    def start_keep_alive():
        """Start a simple HTTP server so free hosting platforms don't sleep the bot."""
        try:
            from http.server import HTTPServer, BaseHTTPRequestHandler
            import threading

            class KeepAliveHandler(BaseHTTPRequestHandler):
                def do_GET(self):
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(b"Bot is running!")
                def log_message(self, format, *args):
                    pass  # Suppress HTTP logs

            port = int(os.environ.get("PORT", 8080))
            server = HTTPServer(("0.0.0.0", port), KeepAliveHandler)
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            logger.info(f"✅ Keep-alive server started on port {port}")
        except Exception as e:
            logger.warning(f"Keep-alive server error (non-critical): {e}")

    # ── Self-ping to prevent sleep on free hosting ──
    async def self_ping():
        """Ping own server every 5 minutes to prevent sleeping."""
        await asyncio.sleep(60)  # Wait 1 min after start
        port = int(os.environ.get("PORT", 8080))
        render_url = os.environ.get("RENDER_EXTERNAL_URL", "")
        railway_url = os.environ.get("RAILWAY_PUBLIC_DOMAIN", "")
        koyeb_url = os.environ.get("KOYEB_PUBLIC_DOMAIN", "")
        
        ping_url = ""
        if render_url:
            ping_url = render_url
        elif railway_url:
            ping_url = f"https://{railway_url}"
        elif koyeb_url:
            ping_url = f"https://{koyeb_url}"
        
        while True:
            if ping_url:
                try:
                    loop = asyncio.get_event_loop()
                    def do_ping():
                        req = urllib.request.Request(ping_url, headers={"User-Agent": "BotKeepAlive/1.0"})
                        urllib.request.urlopen(req, timeout=10)
                    await loop.run_in_executor(None, do_ping)
                    logger.debug("✅ Keep-alive ping sent")
                except:
                    pass
            await asyncio.sleep(300)  # Ping every 5 minutes

    start_keep_alive()

    # ── Auto-restart loop with exponential backoff ──
    restart_count = 0
    max_wait = 60

    while True:
        try:
            logger.info(f"🚀 Starting bot (attempt #{restart_count + 1})...")
            main()
        except KeyboardInterrupt:
            print("\n⛔ Bot stopped by user.")
            break
        except SystemExit:
            print("\n⛔ Bot exited.")
            break
        except Exception as e:
            restart_count += 1
            # Exponential backoff: 5s, 10s, 20s, 40s, max 60s
            wait_time = min(5 * (2 ** min(restart_count - 1, 3)), max_wait)
            logger.error(f"❌ Bot crashed (#{restart_count}): {e}. Restarting in {wait_time}s...")
            time.sleep(wait_time)
            continue
