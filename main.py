import os
import random
import string
import time
import json
import re
import traceback
import asyncio
from telethon import TelegramClient, events, functions, types, Button
from telethon.errors import FloodWaitError, SessionPasswordNeededError, AuthKeyUnregisteredError, QueryIdInvalidError
from telethon.tl.types import Channel, User, Chat, InputReportReasonSpam, InputReportReasonViolence, InputReportReasonPornography, InputReportReasonChildAbuse, InputReportReasonOther
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)
import sys
sys.stderr = open(os.devnull, 'w')

BOT_lord = '7953964868:AAGSnCdGUMAi8Uu01iHzzjvSqVj0L1BLscM' # توكن بوتك
apilord = 12570153 # api id
apilord2 = '83549df526de9de2d518df1c17ef2410' #api hash
ownlord = [7973454052] # استبدل وحط ايدي حسابك

client = TelegramClient('bot_session', apilord, apilord2).start(bot_token=BOT_lord)

sf = "lord_sessions"
os.makedirs(sf, exist_ok=True)
kf = "lord_keys.json"

def ld(uid):
    dr = os.path.join(sf, str(uid))
    if not os.path.exists(dr):
        return []
    
    ss = []
    for f in os.listdir(dr):
        if f.endswith('.session') and not f.endswith('.session-journal.session'):
            sp = os.path.join(dr, f)
            if os.path.exists(sp):
                ss.append(sp)
    return ss

us = {}
ks = {}

if os.path.exists(kf):
    with open(kf, "r") as f:
        ks = json.load(f)

def sv():
    with open(kf, "w") as f:
        json.dump(ks, f, indent=4)

def glordk():
    pfx = "TEAM-lord-"
    rp = ''.join(random.choices(
        string.ascii_uppercase + string.digits,
        k=6
    ))
    return pfx + rp

def ex(lk):
    pt = r'https://t\.me/([^/]+)/?(\d+)?'
    mt = re.match(pt, lk)
    if mt:
        return mt.group(1)
    return None

def exlord(lk):
    pt = r'https://t\.me/[^/]+/(\d+)'
    mt = re.match(pt, lk)
    if mt:
        return int(mt.group(1))
    return None

async def vl(sp):
    try:
        uc = TelegramClient(sp, apilord, apilord2)
        await uc.connect()
        
        if not await uc.is_user_authorized():
            await uc.disconnect()
            return False
            
        await uc.disconnect()
        return True
    except Exception as e:
        return False

class rm:
    def __init__(self):
        self.rt = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "pornography",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "violence",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "spam",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "child_abuse",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "custom",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "custom",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "custom"
        }
        self.rm = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "Pornographic content",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "Violent content",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "Spam content",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "Child abuse",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "Drug promotion",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "Personal info leak",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "Other violations"
        }

    def gr(self, rt):
        if rt == "pornography":
            return InputReportReasonPornography()
        elif rt == "violence":
            return InputReportReasonViolence()
        elif rt == "spam":
            return InputReportReasonSpam()
        elif rt == "child_abuse":
            return InputReportReasonChildAbuse()
        else:
            return InputReportReasonOther()

    async def sr(self, sp, cl, rt, cm=None):
        if not await vl(sp):
            return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            
        try:
            uc = TelegramClient(sp, apilord, apilord2)
            await uc.connect()
            
            if not await uc.is_user_authorized():
                await uc.disconnect()
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
                
            un = ex(cl)
            if not un:
                await uc.disconnect()
                return False, "𓆩 𝐈𝐍𝐕 𝐋𝐍𝐊 𓆪"

            try:
                ct = await uc.get_entity(un)
                if not isinstance(ct, (Channel, Chat)):
                    await uc.disconnect()
                    return False, "𓆩 𝐍𝐎𝐓 𝐂𝐇/𝐂𝐇𝐀𝐓 𓆪"

                rt2 = self.rt.get(rt, "custom")
                mg = cm if cm else self.rm.get(rt, "Violation")
                
                await uc(functions.messages.ReportRequest(
                    peer=ct,
                    reason=self.gr(rt2),
                    message=mg,
                    id=[0]
                ))
                await uc.disconnect()
                return True, "𓆩 𝐒𝐔𝐂𝐂𝐄𝐒𝐒 𓆪"
            except FloodWaitError as e:
                await uc.disconnect()
                return False, f"𓆩 𝐅𝐋𝐎𝐎𝐃 𝐖𝐀𝐈𝐓 {e.seconds}s 𓆪"
            except Exception as e:
                await uc.disconnect()
                return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"
        except AuthKeyUnregisteredError:
            try:
                os.remove(sp)
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            except:
                return False, "𓆩 𝐄𝐑𝐑 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪"
        except Exception as e:
            return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"

    async def str(self, cl, uid, rt, nr, dl, cm=None):
        sl = ld(uid)
        if not sl:
            return "𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪"

        sc = 0
        fl = 0
        rs = []

        ad = False
        
        async def abl(msg):
            txt = "𓆩 𝐥𝐨𝐯𝐞 Lord 𓆪"
            while not ad:
                for i in range(1, len(txt) + 1):
                    try:
                        await msg.edit(buttons=[[Button.inline(txt[:i], b"love")]])
                        await asyncio.sleep(0.1)
                    except:
                        pass
                await asyncio.sleep(0.5)

        bts = [[Button.inline("𓆩 𓆪", b"love")]]
        am = await client.send_message(uid, "𓆩 𝐑𝐏𝐓𝐍𝐆... 𓆪", buttons=bts)
        asyncio.create_task(abl(am))

        for _ in range(nr):
            sp = random.choice(sl)
            s, m = await self.sr(sp, cl, rt, cm)
            if s:
                sc += 1
            else:
                fl += 1
                rs.append(m)
            await asyncio.sleep(dl)

        ad = True
        await client.delete_messages(uid, am.id)
        
        r = f"𓆩 𝐑𝐒 𓆪\n𓆩 𝐒𝐔𝐂 𓆪 {sc}\n𓆩 𝐅𝐀𝐈𝐋 𓆪 {fl}"
        if rs:
            r += "\n𓆩 𝐄𝐑𝐑𝐒 𓆪: " + ", ".join(set(rs))
        return r

r1 = rm()

class a1:
    def __init__(self):
        self.rt = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "pornography",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "violence",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "spam",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "child_abuse",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "custom",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "custom",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "custom"
        }
        self.rm = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "Pornographic content",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "Violent content",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "Spam activity",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "Child abuse",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "Drug promotion",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "Personal info leak",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "Other violations"
        }

    def gr(self, rt):
        if rt == "pornography":
            return InputReportReasonPornography()
        elif rt == "violence":
            return InputReportReasonViolence()
        elif rt == "spam":
            return InputReportReasonSpam()
        elif rt == "child_abuse":
            return InputReportReasonChildAbuse()
        else:
            return InputReportReasonOther()

    async def sr(self, sp, ai, rt, cm=None):
        if not await vl(sp):
            return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            
        try:
            uc = TelegramClient(sp, apilord, apilord2)
            await uc.connect()
            
            if not await uc.is_user_authorized():
                await uc.disconnect()
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
                
            try:
                if ai.isdigit():
                    pr = await uc.get_entity(int(ai))
                elif ai.startswith('@'):
                    pr = await uc.get_entity(ai)
                else:
                    try:
                        pr = await uc.get_entity('@' + ai)
                    except:
                        try:
                            pr = await uc.get_entity(int(ai))
                        except:
                            await uc.disconnect()
                            return False, "𓆩 𝐈𝐍𝐕 𝐈𝐃 𓆪"

                if not isinstance(pr, User):
                    await uc.disconnect()
                    return False, "𓆩 𝐍𝐎𝐓 𝐔𝐒𝐄𝐑 𓆪"
                if not hasattr(pr, 'access_hash'):
                    await uc.disconnect()
                    return False, "𓆩 𝐈𝐍𝐕 𝐏𝐄𝐄𝐑 𓆪"
                if isinstance(pr, User) and pr.bot:
                    await uc.disconnect()
                    return False, "𓆩 𝐂𝐀𝐍'𝐓 𝐑𝐏𝐓 𝐁𝐎𝐓 𓆪"

                rt2 = self.rt.get(rt, "custom")
                mg = cm if cm else self.rm.get(rt, "Violation")
                
                await uc(functions.account.ReportPeerRequest(
                    peer=pr,
                    reason=self.gr(rt2),
                    message=mg
                ))
                await uc.disconnect()
                return True, "𓆩 𝐒𝐔𝐂𝐂𝐄𝐒𝐒 𓆪"
            except FloodWaitError as e:
                await uc.disconnect()
                return False, f"𓆩 𝐅𝐋𝐎𝐎𝐃 𝐖𝐀𝐈𝐓 {e.seconds}s 𓆪"
            except Exception as e:
                await uc.disconnect()
                return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"
        except AuthKeyUnregisteredError:
            try:
                os.remove(sp)
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            except:
                return False, "𓆩 𝐄𝐑𝐑 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪"
        except Exception as e:
            return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"

    async def str(self, ai, uid, rt, nr, dl, cm=None):
        sl = ld(uid)
        if not sl:
            return "𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪"

        sc = 0
        fl = 0
        rs = []

        ad = False
        
        async def abl(msg):
            txt = "𓆩 𝐥𝐨𝐯𝐞 Lord 𓆪"
            while not ad:
                for i in range(1, len(txt) + 1):
                    try:
                        await msg.edit(buttons=[[Button.inline(txt[:i], b"love")]])
                        await asyncio.sleep(0.1)
                    except:
                        pass
                await asyncio.sleep(0.5)

        bts = [[Button.inline("𓆩 𓆪", b"love")]]
        am = await client.send_message(uid, "𓆩 𝐑𝐏𝐓𝐍𝐆... 𓆪", buttons=bts)
        asyncio.create_task(abl(am))

        for _ in range(nr):
            sp = random.choice(sl)
            s, m = await self.sr(sp, ai, rt, cm)
            if s:
                sc += 1
            else:
                fl += 1
                rs.append(m)
            await asyncio.sleep(dl)

        ad = True
        await client.delete_messages(uid, am.id)
        
        r = f"𓆩 𝐑𝐒 𓆪\n𓆩 𝐒𝐔𝐂 𓆪 {sc}\n𓆩 𝐅𝐀𝐈𝐋 𓆪 {fl}"
        if rs:
            r += "\n𓆩 𝐄𝐑𝐑𝐒 𓆪: " + ", ".join(set(rs))
        return r

r2 = a1()

class lordb1:
    def __init__(self):
        self.rt = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "pornography",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "violence",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "spam",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "child_abuse",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "custom",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "custom",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "custom"
        }
        self.rm = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "Pornographic bot",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "Violent content bot",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "Spam bot",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "Child abuse bot",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "Drug bot",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "Personal info bot",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "Other violations"
        }

    def gr(self, rt):
        if rt == "pornography":
            return InputReportReasonPornography()
        elif rt == "violence":
            return InputReportReasonViolence()
        elif rt == "spam":
            return InputReportReasonSpam()
        elif rt == "child_abuse":
            return InputReportReasonChildAbuse()
        else:
            return InputReportReasonOther()

    async def sr(self, sp, bu, rt, cm=None):
        if not await vl(sp):
            return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            
        try:
            uc = TelegramClient(sp, apilord, apilord2)
            await uc.connect()
            
            if not await uc.is_user_authorized():
                await uc.disconnect()
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
                
            try:
                if not bu.startswith('@'):
                    bu = '@' + bu
                
                ur = await uc.get_entity(bu)
                if not (isinstance(ur, User) and ur.bot):
                    await uc.disconnect()
                    return False, "𓆩 𝐍𝐎𝐓 𝐁𝐎𝐓 𓆪"

                rt2 = self.rt.get(rt, "custom")
                mg = cm if cm else self.rm.get(rt, "Violation")
                
                await uc(functions.account.ReportPeerRequest(
                    peer=ur,
                    reason=self.gr(rt2),
                    message=mg
                ))
                await uc.disconnect()
                return True, "𓆩 𝐒𝐔𝐂𝐂𝐄𝐒𝐒 𓆪"
            except FloodWaitError as e:
                await uc.disconnect()
                return False, f"𓆩 𝐅𝐋𝐎𝐎𝐃 𝐖𝐀𝐈𝐓 {e.seconds}s 𓆪"
            except Exception as e:
                await uc.disconnect()
                return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"
        except AuthKeyUnregisteredError:
            try:
                os.remove(sp)
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            except:
                return False, "𓆩 𝐄𝐑𝐑 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪"
        except Exception as e:
            return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"

    async def str(self, bu, uid, rt, nr, dl, cm=None):
        sl = ld(uid)
        if not sl:
            return "𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪"

        sc = 0
        fl = 0
        rs = []

        ad = False
        
        async def abl(msg):
            txt = "𓆩 𝐥𝐨𝐯𝐞 Lord "
            while not ad:
                for i in range(1, len(txt) + 1):
                    try:
                        await msg.edit(buttons=[[Button.inline(txt[:i], b"love")]])
                        await asyncio.sleep(0.1)
                    except:
                        pass
                await asyncio.sleep(0.5)

        bts = [[Button.inline("𓆩 𓆪", b"love")]]
        am = await client.send_message(uid, "𓆩 𝐑𝐏𝐓𝐍𝐆... 𓆪", buttons=bts)
        asyncio.create_task(abl(am))

        for _ in range(nr):
            sp = random.choice(sl)
            s, m = await self.sr(sp, bu, rt, cm)
            if s:
                sc += 1
            else:
                fl += 1
                rs.append(m)
            await asyncio.sleep(dl)

        ad = True
        await client.delete_messages(uid, am.id)
        
        r = f"𓆩 𝐑𝐒 𓆪\n𓆩 𝐒𝐔𝐂 𓆪 {sc}\n𓆩 𝐅𝐀𝐈𝐋 𓆪 {fl}"
        if rs:
            r += "\n𓆩 𝐄𝐑𝐑𝐒 𓆪: " + ", ".join(set(rs))
        return r

r3 = lordb1()

class m4:
    def __init__(self):
        self.rt = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "pornography",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "violence",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "spam",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "child_abuse",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "custom",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "custom",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "custom"
        }
        self.rm = {
            "𓆩 𝐏𝐎𝐑𝐍 𓆪": "Pornographic message",
            "𓆩 𝐕𝐈𝐎𝐋 𓆪": "Violent message",
            "𓆩 𝐒𝐏𝐀𝐌 𓆪": "Spam message",
            "𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪": "Child abuse message",
            "𓆩 𝐃𝐑𝐔𝐆 𓆪": "Drug message",
            "𓆩 𝐏𝐄𝐑𝐒 𓆪": "Personal info message",
            "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪": "Other violations"
        }

    def gr(self, rt):
        if rt == "pornography":
            return InputReportReasonPornography()
        elif rt == "violence":
            return InputReportReasonViolence()
        elif rt == "spam":
            return InputReportReasonSpam()
        elif rt == "child_abuse":
            return InputReportReasonChildAbuse()
        else:
            return InputReportReasonOther()

    async def sr(self, sp, ml, rt, cm=None):
        if not await vl(sp):
            return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            
        try:
            uc = TelegramClient(sp, apilord, apilord2)
            await uc.connect()
            
            if not await uc.is_user_authorized():
                await uc.disconnect()
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
                
            un = ex(ml)
            mid = exlord(ml)
            
            if not un or not mid:
                await uc.disconnect()
                return False, "𓆩 𝐈𝐍𝐕 𝐋𝐍𝐊 𓆪"

            try:
                ct = await uc.get_entity(un)
                if not isinstance(ct, (Channel, Chat)):
                    await uc.disconnect()
                    return False, "𓆩 𝐍𝐎𝐓 𝐂𝐇/𝐂𝐇𝐀𝐓 𓆪"

                rt2 = self.rt.get(rt, "custom")
                mg = cm if cm else self.rm.get(rt, "Violation")
                
                await uc(functions.messages.ReportRequest(
                    peer=ct,
                    reason=self.gr(rt2),
                    message=mg,
                    id=[mid]
                ))
                await uc.disconnect()
                return True, "𓆩 𝐒𝐔𝐂𝐂𝐄𝐒𝐒 𓆪"
            except FloodWaitError as e:
                await uc.disconnect()
                return False, f"𓆩 𝐅𝐋𝐎𝐎𝐃 𝐖𝐀𝐈𝐓 {e.seconds}s 𓆪"
            except Exception as e:
                await uc.disconnect()
                return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"
        except AuthKeyUnregisteredError:
            try:
                os.remove(sp)
                return False, "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪"
            except:
                return False, "𓆩 𝐄𝐑𝐑 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪"
        except Exception as e:
            return False, f"𓆩 𝐄𝐑𝐑 𓆪: {str(e)}"

    async def str(self, ml, uid, rt, nr, dl, cm=None):
        sl = ld(uid)
        if not sl:
            return "𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪"

        sc = 0
        fl = 0
        rs = []

        ad = False
        
        async def abl(msg):
            txt = "𓆩 𝐥𝐨𝐯𝐞  Lord𓆪"
            while not ad:
                for i in range(1, len(txt) + 1):
                    try:
                        await msg.edit(buttons=[[Button.inline(txt[:i], b"love")]])
                        await asyncio.sleep(0.1)
                    except:
                        pass
                await asyncio.sleep(0.5)

        bts = [[Button.inline("𓆩 𓆪", b"love")]]
        am = await client.send_message(uid, "𓆩 𝐑𝐏𝐓𝐍𝐆... 𓆪", buttons=bts)
        asyncio.create_task(abl(am))

        for _ in range(nr):
            sp = random.choice(sl)
            s, m = await self.sr(sp, ml, rt, cm)
            if s:
                sc += 1
            else:
                fl += 1
                rs.append(m)
            await asyncio.sleep(dl)

        ad = True
        await client.delete_messages(uid, am.id)
        
        r = f"𓆩 𝐑𝐒 𓆪\n𓆩 𝐒𝐔𝐂 𓆪 {sc}\n𓆩 𝐅𝐀𝐈𝐋 𓆪 {fl}"
        if rs:
            r += "\n𓆩 𝐄𝐑𝐑𝐒 𓆪: " + ", ".join(set(rs))
        return r

r4 = m4()

async def wb(ev, tx, bs):
    mg = ev
    for i in range(1, len(tx) + 1):
        try:
            nb = []
            for row in bs:
                nr = []
                for button in row:
                    if hasattr(button, 'text') and button.text == "منور بوت لورد 🇮🇶":
                        nr.append(Button.inline(tx[:i], button.data))
                    else:
                        nr.append(button)
                nb.append(nr)
            
            await ev.edit(mg.text, buttons=nb)
        except Exception as e:
            pass
        await asyncio.sleep(0.1)

def gm1():
    return [
        [Button.inline("𓆩 𝐏𝐎𝐑𝐍 𓆪", b"report_type_PORN"),
        Button.inline("𓆩 𝐕𝐈𝐎𝐋 𓆪", b"report_type_VIOL")],
        [Button.inline("𓆩 𝐒𝐏𝐀𝐌 𓆪", b"report_type_SPAM"),
        Button.inline("𓆩 𝐂𝐇𝐈𝐋𝐃 𓆪", b"report_type_CHILD")],
        [Button.inline("𓆩 𝐃𝐑𝐔𝐆 𓆪", b"report_type_DRUG"),
        Button.inline("𓆩 𝐏𝐄𝐑𝐒 𓆪", b"report_type_PERS")],
        [Button.inline("𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪", b"report_type_OTHER")],
        [Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"back")]
    ]

def gm2(uid):
    hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
    bs = []
    
    if uid in ownlord:
        bs.extend([
            [Button.inline("منور بوت لورد 🇮🇶", b"start")],
            [
                Button.inline("𓆩 𝐊𝐄𝐘𝐒 𓆪", b"menu_keys"),
                Button.inline("𓆩 𝐒𝐄𝐒𝐇 𓆪", b"menu_sesh")
            ],
            [Button.inline("𓆩 𝐑𝐏𝐓 𝐓𝐘𝐏 𓆪", b"rep_types")],
            [
                Button.inline("𓆩 𝐑𝐏𝐓 𝐂𝐇 𓆪", b"rep_ch"),
                Button.inline("𓆩 𝐑𝐏𝐓 𝐀𝐂𝐂 𓆪", b"rep_acc")
            ],
            [
                Button.inline("𓆩 𝐑𝐏𝐓 𝐁𝐎𝐓 𓆪", b"rep_bot"),
                Button.inline("𓆩 𝐑𝐏𝐓 𝐌𝐒𝐆 𓆪", b"rep_msg")
            ],
            [Button.url("𓆩 𝐃𝐄𝐕 𓆪", "https://t.me/issLord")]
        ])
    elif hk:
        bs.extend([
            [Button.inline("منور بوت لورد 🇮🇶", b"start")],
            [Button.inline("𓆩 𝐌𝐘 𝐒𝐄𝐒𝐒𝐇 𓆪", b"show_sesh")],
            [Button.inline("𓆩 𝐑𝐏𝐓 𝐓𝐘𝐏 𓆪", b"rep_types")],
            [
                Button.inline("𓆩 𝐑𝐏𝐓 𝐂𝐇 𓆪", b"rep_ch"),
                Button.inline("𓆩 𝐑𝐏𝐓 𝐀𝐂𝐂 𓆪", b"rep_acc")
            ],
            [
                Button.inline("𓆩 𝐑𝐏𝐓 𝐁𝐎𝐓 𓆪", b"rep_bot"),
                Button.inline("𓆩 𝐑𝐏𝐓 𝐌𝐒𝐆 𓆪", b"rep_msg")
            ],
            [Button.url("𓆩 𝐃𝐄𝐕 𓆪", "https://t.me/ISSLORD")]
        ])
    else:
        bs.extend([
            [Button.inline("𓆩 𝐔𝐒𝐄 𝐊𝐄𝐘 𓆪", b"use_key")],
            [Button.url("𓆩 𝐃𝐄𝐕 𓆪", "https://t.me/issLord")]
        ])
    
    return bs

def gm3():
    return [
        [Button.inline("𓆩 𝐂𝐑𝐄 𝐒𝐄𝐒𝐇 𓆪", b"c_sesh")],
        [Button.inline("𓆩 𝐒𝐇𝐖 𝐌𝐘 𝐒𝐄𝐒𝐇 𓆪", b"show_sesh")],
        [Button.inline("𓆩 𝐂𝐇𝐊 𝐒𝐄𝐒𝐇 𓆪", b"chk_sesh")],
        [Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"back")]
    ]

def gm4(uid):
    sl = ld(uid)
    bs = []
    
    if sl:
        bs.append([Button.inline("𓆩 𝐆𝐋𝐒𝐇 𝐋𝐒𝐓 𓆪", b"none")])
        for sp in sl:
            sn = os.path.basename(sp)
            bs.append([Button.inline(f"𓆩 {sn} 𓆪", f"u_sesh_{sn}".encode())])
    
    bs.extend([
        [Button.inline("𓆩 𝐂𝐑𝐄 𝐒𝐄𝐒𝐒𝐇 𓆪", b"u_c_sesh")],
        [Button.inline("𓆩 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪", b"u_del_sesh")],
        [Button.inline("𓆩 𝐂𝐇𝐊 𝐒𝐄𝐒𝐇 𓆪", b"u_chk_sesh")],
        [Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"back")]
    ])
    
    return bs

def gm5():
    return [
        [Button.inline("𓆩 𝐆𝐄𝐍 𝐊𝐄𝐘 𓆪", b"gen_key")],
        [Button.inline("𓆩 𝐒𝐇𝐖 𝐊𝐄𝐘𝐒 𓆪", b"show_keys")],
        [Button.inline("𓆩 𝐃𝐄𝐋 𝐊𝐄𝐘 𓆪", b"del_key")],
        [Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"back")]
    ]

def glordm6():
    ak = [k for k, v in ks.items() if v["user"] is not None]
    bs = []
    for k in ak:
        uid = ks[k]["user"]
        bs.append([Button.inline(f"𓆩 {k} → {uid} 𓆪", f"keyinfo_{k}".encode())])
    bs.append([Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"menu_keys")])
    return bs

def gm7():
    return [
        [Button.inline("𓆩 𝐘𝐄𝐒 𓆪", b"msg_yes")],
        [Button.inline("𓆩 𝐍𝐎 𓆪", b"msg_no")]
    ]

def gm8():
    return [
        [Button.inline("𓆩 𝐘𝐄𝐒 𓆪", b"sesh_replace_yes")],
        [Button.inline("𓆩 𝐍𝐎 𓆪", b"sesh_replace_no")]
    ]

async def cs(ph, sp, uid, ev):
    try:
        if os.path.exists(sp):
            msg = await ev.respond(
                "𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐈𝐒𝐓 𓆪\n𓆩 𝐑𝐄𝐏𝐋𝐀𝐂𝐄? 𓆪",
                buttons=gm8()
            )
            us[uid] = {
                "action": "sesh_replace",
                "phone": ph,
                "session": sp,
                "message_id": msg.id
            }
            return
            
        uc = TelegramClient(sp, apilord, apilord2)
        await uc.connect()
        
        if not await uc.is_user_authorized():
            sc = await uc.send_code_request(ph)
            await ev.respond("𓆩 𝐂𝐎𝐃 𝐒𝐍𝐓 𓆪\n𓆩 𝐄𝐍𝐓 𝐂𝐎𝐃 𓆪 (12345):")
            us[uid] = {
                "action": "code",
                "phone": ph,
                "session": sp,
                "phone_code_hash": sc.phone_code_hash,
                "client": uc
            }
            
            dr = os.path.join(sf, str(uid))
            os.makedirs(dr, exist_ok=True)
        else:
            await uc.disconnect()
            await ev.respond("𓆩 𝐒𝐄𝐒𝐇 𝐀𝐂𝐓 𓆪")
    except Exception as e:
        await ev.respond(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}")
        if 'uc' in locals():
            await uc.disconnect()

async def p1(ev, ud):
    try:
        cd = ev.text.replace(" ", "")
        if not cd.isdigit() or len(cd) != 5:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐂𝐎𝐃 𓆪\n𓆩 𝐄𝐍𝐓 𝟓 𝐃𝐈𝐆𝐈𝐓𝐒 𓆪 (12345)")
            return
        
        uc = ud["client"]
        
        try:
            await uc.sign_in(
                phone=ud["phone"],
                code=cd,
                phone_code_hash=ud["phone_code_hash"]
            )
            
            await ev.reply("𓆩 𝐒𝐄𝐒𝐇 𝐀𝐂𝐓 𓆪")
            await uc.disconnect()
            us.pop(ev.sender_id, None)
            
        except SessionPasswordNeededError:
            await ev.reply("𓆩 𝐄𝐍𝐓 𝟐𝐅𝐀 𓆪")
            us[ev.sender_id]["action"] = "fa2"
            
        except Exception as e:
            await ev.reply(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}")
            await uc.disconnect()
            us.pop(ev.sender_id, None)
            
    except Exception as e:
        await ev.reply(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}")
        us.pop(ev.sender_id, None)

async def p2(ev, ud):
    try:
        pw = ev.text
        uc = ud["client"]
        
        try:
            await uc.sign_in(password=pw)
            await ev.reply("𓆩 𝐒𝐄𝐒𝐇 𝐀𝐂𝐓 𓆪")
        except Exception as e:
            await ev.reply(f"𓆩 𝟐𝐅𝐀 𝐄𝐑𝐑 𓆪\n{str(e)}")
        finally:
            await uc.disconnect()
            us.pop(ev.sender_id, None)
        
    except Exception as e:
        await ev.reply(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}")
        if 'uc' in locals() and uc:
            await uc.disconnect()
        us.pop(ev.sender_id, None)

@client.on(events.NewMessage(pattern='/start'))
async def g1(ev):
    try:
        uid = ev.sender_id
        wt = """
        𓆩 𝐖𝐄𝐋𝐂 𓆪
        ᡕᠵ᠊ᡃ⁠⁠⁠⁠ ⸝⁠⁠⁠᠊߯᠆ࠣ࠘ᡁࠣ࠘᠊᠊ࠢ࠘𐡏 『 𝕃 𝕆 ℝ 𝔻 』🇮🇶 
        """
        bs = gm2(uid)
        sm = await ev.reply(wt, buttons=bs)
        asyncio.create_task(wb(sm, "منور بوت لورد 🇮🇶", bs))
    except Exception as e:
        pass

@client.on(events.NewMessage(pattern='/vip'))
async def g2(ev):
    uid = ev.sender_id
    if uid in ownlord:
        await ev.reply("𓆩 𝐄𝐍𝐓 𝐊𝐄𝐘 𓆪")
        us[uid] = {"action": "act_vip"}

@client.on(events.NewMessage(func=lambda e: e.is_private))
async def h1(ev):
    uid = ev.sender_id
    ud = us.get(uid, {})
    
    if ud.get("action") == "act_vip":
        k = ev.text.strip()
        if k in ks:
            ks[k]["user"] = uid
            sv()
            await ev.reply(f"𓆩 𝐕𝐈𝐏 𝐀𝐂𝐓 𓆪\nKey: {k}")
            await ev.respond("منور بوت لورد 🇮🇶", buttons=gm2(uid))
        else:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐊𝐄𝐘 𓆪")
        us.pop(uid, None)
    
    elif ud.get("action") == "use_key":
        k = ev.text.strip()
        if k in ks and ks[k]["user"] is None:
            ks[k]["user"] = uid
            sv()
            await ev.reply(f"𓆩 𝐕𝐈𝐏 𝐀𝐂𝐓 𓆪\nKey: {k}")
            await ev.respond("منور بوت لورد 🇮🇶", buttons=gm2(uid))
        else:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐊𝐄𝐘 𓆪")
        us.pop(uid, None)
    
    elif ud.get("action") == "phone":
        ph = ev.text
        dr = os.path.join(sf, str(uid))
        os.makedirs(dr, exist_ok=True)
        sn = f"session.{ph.replace('+', '')}.session"
        sp = os.path.join(dr, sn)
        
        await cs(ph, sp, uid, ev)
    
    elif ud.get("action") == "u_phone":
        ph = ev.text
        dr = os.path.join(sf, str(uid))
        os.makedirs(dr, exist_ok=True)
        sn = f"user.session.{ph.replace('+', '')}.session"
        sp = os.path.join(dr, sn)
        
        await cs(ph, sp, uid, ev)
    
    elif ud.get("action") == "code":
        await p1(ev, ud)
    
    elif ud.get("action") == "u_code":
        await p1(ev, ud)
    
    elif ud.get("action") == "fa2":
        await p2(ev, ud)
    
    elif ud.get("action") == "u_fa2":
        await p2(ev, ud)
    
    elif ud.get("action") == "rep_link":
        lk = ev.text.strip()
        if not lk.startswith("https://t.me/"):
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐋𝐍𝐊 𓆪\nMust start with https://t.me/")
            return
        
        us[uid]["link"] = lk
        await ev.reply("𓆩 𝐄𝐍𝐓 𝐍𝐔𝐌 𝐑𝐏𝐓𝐒 𓆪:")
        us[uid]["action"] = "num"
    
    elif ud.get("action") == "num":
        try:
            nr = int(ev.text.strip())
            if nr < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪 (Minimum 1)")
                return
            
            us[uid]["num_reports"] = nr
            await ev.reply("𓆩 𝐄𝐍𝐓 𝐃𝐄𝐋𝐀𝐘 𓆪 (seconds):")
            us[uid]["action"] = "delay"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪")
    
    elif ud.get("action") == "delay":
        try:
            dl = int(ev.text.strip())
            if dl < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪 (Minimum 1)")
                return
            
            us[uid]["delay"] = dl
            msg = await ev.reply("𓆩 𝐀𝐃𝐃 𝐂𝐔𝐒𝐓 𝐌𝐒𝐆? 𓆪", buttons=gm7())
            us[uid]["custom_msg_id"] = msg.id
            us[uid]["action"] = "msg_opt"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪")
    
    elif ud.get("action") == "msg_txt":
        cm = ev.text.strip()
        if len(cm) > 4096:
            await ev.reply("𓆩 𝐌𝐒𝐆 𝐓𝐎𝐎 𝐋𝐎𝐍𝐆 𓆪 (max 4096 chars)")
            return
        
        us[uid]["custom_message"] = cm
        
        rt = us[uid]["report_type"]
        lk = us[uid]["link"]
        nr = us[uid]["num_reports"]
        dl = us[uid]["delay"]
        cm = us[uid].get("custom_message")
        
        rs = await r1.str(
            lk, uid, rt, 
            nr, dl, cm
        )
        await ev.respond(rs)
        us.pop(uid, None)
    
    elif ud.get("action") == "acc_id":
        ai = ev.text.strip()
        us[uid]["account_id"] = ai
        await ev.reply("𓆩 𝐄𝐍𝐓 𝐍𝐔𝐌 𝐑𝐏𝐓𝐒 𓆪:")
        us[uid]["action"] = "num_acc"
    
    elif ud.get("action") == "num_acc":
        try:
            nr = int(ev.text.strip())
            if nr < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪 (Minimum 1)")
                return
            
            us[uid]["num_reports"] = nr
            await ev.reply("𓆩 𝐄𝐍𝐓 𝐃𝐄𝐋𝐀𝐘 𓆪 (seconds):")
            us[uid]["action"] = "delay_acc"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪")
    
    elif ud.get("action") == "delay_acc":
        try:
            dl = int(ev.text.strip())
            if dl < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪 (Minimum 1)")
                return
            
            us[uid]["delay"] = dl
            msg = await ev.reply("𓆩 𝐀𝐃𝐃 𝐂𝐔𝐒𝐓 𝐌𝐒𝐆? 𓆪", buttons=gm7())
            us[uid]["custom_msg_id"] = msg.id
            us[uid]["action"] = "msg_opt_acc"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪")
    
    elif ud.get("action") == "msg_txt_acc":
        cm = ev.text.strip()
        if len(cm) > 4096:
            await ev.reply("𓆩 𝐌𝐒𝐆 𝐓𝐎𝐎 𝐋𝐎𝐍𝐆 𓆪 (max 4096 chars)")
            return
        
        us[uid]["custom_message"] = cm
        
        rt = us[uid]["report_type"]
        ai = us[uid]["account_id"]
        nr = us[uid]["num_reports"]
        dl = us[uid]["delay"]
        cm = us[uid].get("custom_message")
        
        rs = await r2.str(
            ai, uid, rt, 
            nr, dl, cm
        )
        await ev.respond(rs)
        us.pop(uid, None)
    
    elif ud.get("action") == "bot_un":
        bu = ev.text.strip()
        us[uid]["bot_username"] = bu
        await ev.reply("𓆩 𝐄𝐍𝐓 𝐍𝐔𝐌 𝐑𝐏𝐓𝐒 𓆪:")
        us[uid]["action"] = "num_bot"
    
    elif ud.get("action") == "num_bot":
        try:
            nr = int(ev.text.strip())
            if nr < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪 (Minimum 1)")
                return
            
            us[uid]["num_reports"] = nr
            await ev.reply("𓆩 𝐄𝐍𝐓 𝐃𝐄𝐋𝐀𝐘 𓆪 (seconds):")
            us[uid]["action"] = "delay_bot"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪")
    
    elif ud.get("action") == "delay_bot":
        try:
            dl = int(ev.text.strip())
            if dl < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪 (Minimum 1)")
                return
            
            us[uid]["delay"] = dl
            msg = await ev.reply("𓆩 𝐀𝐃𝐃 𝐂𝐔𝐒𝐓 𝐌𝐒𝐆? 𓆪", buttons=gm7())
            us[uid]["custom_msg_id"] = msg.id
            us[uid]["action"] = "msg_opt_bot"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪")
    
    elif ud.get("action") == "msg_txt_bot":
        cm = ev.text.strip()
        if len(cm) > 4096:
            await ev.reply("𓆩 𝐌𝐒𝐆 𝐓𝐎𝐎 𝐋𝐎𝐍𝐆 𓆪 (max 4096 chars)")
            return
        
        us[uid]["custom_message"] = cm
        
        rt = us[uid]["report_type"]
        bu = us[uid]["bot_username"]
        nr = us[uid]["num_reports"]
        dl = us[uid]["delay"]
        cm = us[uid].get("custom_message")
        
        rs = await r3.str(
            bu, uid, rt, 
            nr, dl, cm
        )
        await ev.respond(rs)
        us.pop(uid, None)
    
    elif ud.get("action") == "msg_link":
        ml = ev.text.strip()
        us[uid]["message_link"] = ml
        await ev.reply("𓆩 𝐄𝐍𝐓 𝐍𝐔𝐌 𝐑𝐏𝐓𝐒 𓆪:")
        us[uid]["action"] = "num_msg"
    
    elif ud.get("action") == "num_msg":
        try:
            nr = int(ev.text.strip())
            if nr < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪 (Minimum 1)")
                return
            
            us[uid]["num_reports"] = nr
            await ev.reply("𓆩 𝐄𝐍𝐓 𝐃𝐄𝐋𝐀𝐘 𓆪 (seconds):")
            us[uid]["action"] = "delay_msg"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐍𝐔𝐌 𓆪")
    
    elif ud.get("action") == "delay_msg":
        try:
            dl = int(ev.text.strip())
            if dl < 1:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪 (Minimum 1)")
                return
            
            us[uid]["delay"] = dl
            msg = await ev.reply("𓆩 𝐀𝐃𝐃 𝐂𝐔𝐒𝐓 𝐌𝐒𝐆? 𓆪", buttons=gm7())
            us[uid]["custom_msg_id"] = msg.id
            us[uid]["action"] = "msg_opt_msg"
        except ValueError:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐃𝐄𝐋𝐀𝐘 𓆪")
    
    elif ud.get("action") == "msg_txt_msg":
        cm = ev.text.strip()
        if len(cm) > 4096:
            await ev.reply("𓆩 𝐌𝐒𝐆 𝐓𝐎𝐎 𝐋𝐎𝐍𝐆 𓆪 (max 4096 chars)")
            return
        
        us[uid]["custom_message"] = cm
        
        rt = us[uid]["report_type"]
        ml = us[uid]["message_link"]
        nr = us[uid]["num_reports"]
        dl = us[uid]["delay"]
        cm = us[uid].get("custom_message")
        
        rs = await r4.str(
            ml, uid, rt, 
            nr, dl, cm
        )
        await ev.respond(rs)
        us.pop(uid, None)
    
    elif ud.get("action") == "gen_key":
        if uid in ownlord:
            k = glordk()
            ks[k] = {"user": None, "created": time.time()}
            sv()
            await ev.reply(f"𓆩 𝐍𝐄𝐖 𝐊𝐄𝐘 𓆪\n{k}")
        us.pop(uid, None)
    
    elif ud.get("action") == "del_key":
        if uid in ownlord:
            k = ev.text.strip()
            if k in ks:
                del ks[k]
                sv()
                await ev.reply(f"𓆩 𝐃𝐄𝐋 𝐊𝐄𝐘 𓆪\n{k}")
            else:
                await ev.reply("𓆩 𝐈𝐍𝐕 𝐊𝐄𝐘 𓆪")
        us.pop(uid, None)
    
    elif ud.get("action") == "u_del_sesh":
        sn = ev.text.strip()
        dr = os.path.join(sf, str(uid))
        sp = os.path.join(dr, sn)
        
        if os.path.exists(sp):
            try:
                os.remove(sp)
                await ev.reply(f"𓆩 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪\n{sn}")
            except Exception as e:
                await ev.reply(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}")
        else:
            await ev.reply("𓆩 𝐈𝐍𝐕 𝐒𝐄𝐒𝐇 𓆪")
        
        us.pop(uid, None)

@client.on(events.CallbackQuery)
async def h2(ev):
    uid = ev.sender_id
    d = ev.data.decode()
    
    try:
        if d == "start":
            try:
                await ev.answer("منور بوت لورد 🇮🇶", alert=True)
            except QueryIdInvalidError:
                pass
        
        elif d == "use_key":
            await ev.respond("𓆩 𝐄𝐍𝐓 𝐊𝐄𝐘 𓆪")
            us[uid] = {"action": "use_key"}
        
        elif d == "menu_sesh":
            if uid in ownlord:
                try:
                    await ev.edit(buttons=gm3())
                except QueryIdInvalidError:
                    pass
        
        elif d == "show_sesh":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            if hk or uid in ownlord:
                try:
                    await ev.edit(buttons=gm4(uid))
                except QueryIdInvalidError:
                    pass
            else:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
        
        elif d == "menu_keys":
            if uid in ownlord:
                try:
                    await ev.edit(buttons=gm5())
                except QueryIdInvalidError:
                    pass
        
        elif d == "rep_types":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            if hk or uid in ownlord:
                try:
                    await ev.edit(buttons=gm1())
                except QueryIdInvalidError:
                    pass
            else:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
        
        elif d.startswith("report_type_"):
            rt = d.replace("report_type_", "")
            us[uid] = {"report_type": rt}
            try:
                await ev.answer(f"𓆩 𝐓𝐘𝐏 𝐒𝐄𝐓 𓆪: {rt}", alert=True)
                await ev.edit(buttons=gm2(uid))
            except QueryIdInvalidError:
                pass
        
        elif d == "c_sesh":
            if uid in ownlord:
                await ev.respond("𓆩 𝐄𝐍𝐓 𝐏𝐇𝐍 𓆪 (+123456789):")
                us[uid] = {"action": "phone"}
        
        elif d == "u_c_sesh":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            if hk or uid in ownlord:
                await ev.respond("𓆩 𝐄𝐍𝐓 𝐏𝐇𝐍 𓆪 (+123456789):")
                us[uid] = {"action": "u_phone"}
            else:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
        
        elif d == "u_del_sesh":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            if hk or uid in ownlord:
                await ev.respond("𓆩 𝐄𝐍𝐓 𝐒𝐄𝐒𝐇 𝐍𝐀𝐌 𓆪:")
                us[uid] = {"action": "u_del_sesh"}
            else:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
        
        elif d == "gen_key":
            if uid in ownlord:
                k = glordk()
                ks[k] = {"user": None, "created": time.time()}
                sv()
                await ev.respond(f"𓆩 𝐍𝐄𝐖 𝐊𝐄𝐘 𓆪\n{k}")
        
        elif d == "show_keys":
            if uid in ownlord:
                if ks:
                    try:
                        await ev.edit(buttons=glordm6())
                    except QueryIdInvalidError:
                        pass
                else:
                    try:
                        await ev.answer("𓆩 𝐍𝐎 𝐊𝐄𝐘𝐒 𓆪", alert=True)
                    except QueryIdInvalidError:
                        pass
        
        elif d == "del_key":
            if uid in ownlord:
                await ev.respond("𓆩 𝐄𝐍𝐓 𝐊𝐄𝐘 𓆪")
                us[uid] = {"action": "del_key"}
        
        elif d.startswith("keyinfo_"):
            if uid in ownlord:
                k = d.replace("keyinfo_", "")
                if k in ks:
                    ki = ks[k]
                    try:
                        await ev.answer(
                            f"Key: {k}\nUser: {ki['user']}\nCreated: {time.ctime(ki['created'])}",
                            alert=True
                        )
                    except QueryIdInvalidError:
                        pass
        
        elif d == "show_sesh":
            if uid in ownlord:
                sl = ld(uid)
                if sl:
                    bs = []
                    for sp in sl:
                        sn = os.path.basename(sp)
                        bs.append([
                            Button.inline(
                                f"𓆩 {sn} 𓆪", 
                                f"view_session_{uid}_{sn}".encode()
                            )
                        ])
                    bs.append([Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"menu_sesh")])
                    try:
                        await ev.edit(buttons=bs)
                    except QueryIdInvalidError:
                        pass
                else:
                    try:
                        await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                    except QueryIdInvalidError:
                        pass
        
        elif d == "chk_sesh":
            if uid in ownlord:
                await ev.respond("𓆩 𝐂𝐇𝐊 𝐒𝐄𝐒𝐇... 𓆪")
                bn = []
                sl = ld(uid)
                for sp in sl:
                    if not await vl(sp):
                        bn.append(sp)
                
                if bn:
                    bs = []
                    for sp in bn:
                        sn = os.path.basename(sp)
                        bs.append([
                            Button.inline(f"🗑 {sn}", f"d_sesh_{sn}".encode())
                        ])
                    bs.append([Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"menu_sesh")])
                    try:
                        await ev.edit("𓆩 𝐒𝐄𝐒𝐇 𝐌𝐓 𓆪", buttons=bs)
                    except QueryIdInvalidError:
                        pass
                else:
                    await ev.respond("𓆩 𝐀𝐋𝐋 𝐀𝐂𝐓 𓆪")
        
        elif d.startswith("d_sesh_"):
            if uid in ownlord:
                sn = d.replace("d_sesh_", "")
                sp = os.path.join(sf, str(uid), sn)
                if os.path.exists(sp):
                    try:
                        os.remove(sp)
                        try:
                            await ev.answer(f"𓆩 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪\n{sn}", alert=True)
                            await ev.edit(buttons=gm3())
                        except QueryIdInvalidError:
                            pass
                    except Exception as e:
                        try:
                            await ev.answer(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}", alert=True)
                        except QueryIdInvalidError:
                            pass
                else:
                    try:
                        await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                    except QueryIdInvalidError:
                        pass
        
        elif d == "u_chk_sesh":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            if hk or uid in ownlord:
                sl = ld(uid)
                if not sl:
                    try:
                        await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                    except QueryIdInvalidError:
                        pass
                    return
                
                bn = []
                for sp in sl:
                    if not await vl(sp):
                        bn.append(sp)
                
                if bn:
                    bs = []
                    for sp in bn:
                        sn = os.path.basename(sp)
                        bs.append([
                            Button.inline(f"🗑 {sn}", f"u_d_sesh_{sn}".encode())
                        ])
                    bs.append([Button.inline("𓆩 𝐁𝐀𝐂𝐊 𓆪", b"show_sesh")])
                    try:
                        await ev.edit("𓆩 𝐒𝐄𝐒𝐇 𝐌𝐓 𓆪", buttons=bs)
                    except QueryIdInvalidError:
                        pass
                else:
                    try:
                        await ev.answer("𓆩 𝐀𝐋𝐋 𝐀𝐂𝐓 𓆪", alert=True)
                    except QueryIdInvalidError:
                        pass
            else:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
        
        elif d.startswith("u_d_sesh_"):
            sn = d.replace("u_d_sesh_", "")
            sp = os.path.join(sf, str(uid), sn)
            if os.path.exists(sp):
                try:
                    os.remove(sp)
                    try:
                        await ev.answer(f"𓆩 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪\n{sn}", alert=True)
                        await ev.edit(buttons=gm4(uid))
                    except QueryIdInvalidError:
                        pass
                except Exception as e:
                    try:
                        await ev.answer(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}", alert=True)
                    except QueryIdInvalidError:
                        pass
            else:
                try:
                    await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
        
        elif d.startswith("view_session_"):
            if uid in ownlord:
                ps = d.replace("view_session_", "").split("_")
                uid2 = ps[0]
                sn = "_".join(ps[1:])
                sp = os.path.join(sf, uid2, sn)
                
                if os.path.exists(sp):
                    try:
                        uc = TelegramClient(sp, apilord, apilord2)
                        await uc.connect()
                        
                        if await uc.is_user_authorized():
                            me = await uc.get_me()
                            ph = me.phone if me.phone else "N/A"
                            un = me.username if me.username else "N/A"
                            await uc.disconnect()
                            try:
                                await ev.answer(
                                    f"𓆩 Session Info 𓆪\nUser ID: {me.id}\nPhone: {ph}\nUsername: {un}",
                                    alert=True
                                )
                            except QueryIdInvalidError:
                                pass
                        else:
                            await uc.disconnect()
                            try:
                                await ev.answer("𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪", alert=True)
                            except QueryIdInvalidError:
                                pass
                    except Exception as e:
                        if 'uc' in locals():
                            await uc.disconnect()
                        try:
                            await ev.answer(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}", alert=True)
                        except QueryIdInvalidError:
                            pass
                else:
                    try:
                        await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                    except QueryIdInvalidError:
                        pass
        
        elif d.startswith("u_sesh_"):
            sn = d.replace("u_sesh_", "")
            dr = os.path.join(sf, str(uid))
            sp = os.path.join(dr, sn)
            if os.path.exists(sp):
                try:
                    uc = TelegramClient(sp, apilord, apilord2)
                    await uc.connect()
                    
                    if await uc.is_user_authorized():
                        me = await uc.get_me()
                        ph = me.phone if me.phone else "N/A"
                        un = me.username if me.username else "N/A"
                        await uc.disconnect()
                        try:
                            await ev.answer(
                                f"𓆩 {sn} 𓆪\nPhone: {ph}\nUser: {un}",
                                alert=True
                            )
                        except QueryIdInvalidError:
                            pass
                    else:
                        await uc.disconnect()
                        try:
                            await ev.answer("𓆩 𝐒𝐄𝐒𝐇 𝐄𝐗𝐏 𓆪", alert=True)
                        except QueryIdInvalidError:
                            pass
                except Exception as e:
                    if 'uc' in locals():
                        await uc.disconnect()
                    try:
                        await ev.answer(f"𓆩 𝐄𝐑𝐑 𓆪\n{str(e)}", alert=True)
                    except QueryIdInvalidError:
                        pass
            else:
                try:
                    await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
        
        elif d == "rep_ch":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            
            if uid not in ownlord and not hk:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            if not ld(uid):
                try:
                    await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            rt = us.get(uid, {}).get("report_type", "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪")
            us[uid] = {"action": "rep_link", "report_type": rt}
            await ev.respond("𓆩 𝐄𝐍𝐓 𝐂𝐇 𝐋𝐍𝐊 𓆪")
        
        elif d == "rep_acc":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            
            if uid not in ownlord and not hk:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            if not ld(uid):
                try:
                    await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            rt = us.get(uid, {}).get("report_type", "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪")
            us[uid] = {"action": "acc_id", "report_type": rt}
            await ev.respond("𓆩 𝐄𝐍𝐓 𝐀𝐂𝐂 𝐈𝐃/𝐔𝐒𝐑 𓆪")
        
        elif d == "rep_bot":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            
            if uid not in ownlord and not hk:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            if not ld(uid):
                try:
                    await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            rt = us.get(uid, {}).get("report_type", "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪")
            us[uid] = {"action": "bot_un", "report_type": rt}
            await ev.respond("𓆩 𝐄𝐍𝐓 𝐁𝐎𝐓 𝐔𝐒𝐑 𓆪")
        
        elif d == "rep_msg":
            hk = any(k["user"] == uid for k in ks.values() if k["user"] is not None)
            
            if uid not in ownlord and not hk:
                try:
                    await ev.answer("𓆩 𝐏𝐄𝐑𝐌 𝐃𝐍𝐃 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            if not ld(uid):
                try:
                    await ev.answer("𓆩 𝐍𝐎 𝐒𝐄𝐒𝐇 𓆪", alert=True)
                except QueryIdInvalidError:
                    pass
                return
            
            rt = us.get(uid, {}).get("report_type", "𓆩 𝐎𝐓𝐇𝐄𝐑 𓆪")
            us[uid] = {"action": "msg_link", "report_type": rt}
            await ev.respond("𓆩 𝐄𝐍𝐓 𝐌𝐒𝐆 𝐋𝐍𝐊 𓆪")
        
        elif d == "msg_yes":
            ud = us.get(uid)
            if ud:
                mid = ud.get("custom_msg_id")
                if mid:
                    try:
                        await client.delete_messages(uid, mid)
                    except:
                        pass
                
                await ev.respond("𓆩 𝐄𝐍𝐓 𝐂𝐔𝐒𝐓 𝐌𝐒𝐆 𓆪:")
                ca = ud["action"]
                if ca == "msg_opt":
                    ud["action"] = "msg_txt"
                elif ca == "msg_opt_acc":
                    ud["action"] = "msg_txt_acc"
                elif ca == "msg_opt_bot":
                    ud["action"] = "msg_txt_bot"
                elif ca == "msg_opt_msg":
                    ud["action"] = "msg_txt_msg"
        
        elif d == "msg_no":
            ud = us.get(uid)
            if ud:
                mid = ud.get("custom_msg_id")
                if mid:
                    try:
                        await client.delete_messages(uid, mid)
                    except:
                        pass
                
                if ud["action"] == "msg_opt":
                    rt = ud["report_type"]
                    lk = ud["link"]
                    nr = ud["num_reports"]
                    dl = ud["delay"]
                    
                    rs = await r1.str(
                        lk, uid, rt, 
                        nr, dl
                    )
                    await ev.respond(rs)
                    us.pop(uid, None)
                
                elif ud["action"] == "msg_opt_acc":
                    rt = ud["report_type"]
                    ai = ud["account_id"]
                    nr = ud["num_reports"]
                    dl = ud["delay"]
                    
                    rs = await r2.str(
                        ai, uid, rt, 
                        nr, dl
                    )
                    await ev.respond(rs)
                    us.pop(uid, None)
                
                elif ud["action"] == "msg_opt_bot":
                    rt = ud["report_type"]
                    bu = ud["bot_username"]
                    nr = ud["num_reports"]
                    dl = ud["delay"]
                    
                    rs = await r3.str(
                        bu, uid, rt, 
                        nr, dl
                    )
                    await ev.respond(rs)
                    us.pop(uid, None)
                
                elif ud["action"] == "msg_opt_msg":
                    rt = ud["report_type"]
                    ml = ud["message_link"]
                    nr = ud["num_reports"]
                    dl = ud["delay"]
                    
                    rs = await r4.str(
                        ml, uid, rt, 
                        nr, dl
                    )
                    await ev.respond(rs)
                    us.pop(uid, None)
        
        elif d == "sesh_replace_yes":
            try:
                await client.delete_messages(uid, us[uid].get("message_id"))
            except:
                pass

            ud = us.get(uid, {})
            ph = ud.get("phone")
            sp = ud.get("session")
            
            if ph and sp and os.path.exists(sp):
                try:
                    os.remove(sp)
                    await ev.respond("𓆩 𝐒𝐄𝐒𝐇 𝐃𝐄𝐋 𓆪\n𓆩 𝐂𝐑𝐄 𝐍𝐄𝐖 𓆪")
                except Exception as e:
                    await ev.respond(f"𓆩 𝐄𝐑𝐑 𝐃𝐄𝐋 𝐒𝐄𝐒𝐇 𓆪\n{str(e)}")
                    us.pop(uid, None)
                    return

            await cs(ph, sp, uid, ev)
        
        elif d == "sesh_replace_no":
            ud = us.get(uid)
            if ud:
                mid = ud.get("message_id")
                if mid:
                    try:
                        await client.delete_messages(uid, mid)
                    except:
                        pass
                await ev.respond("𓆩 𝐎𝐊 𓆪")
                us.pop(uid, None)
        
        elif d == "back":
            wt = """ 
            𓆩 𝐖𝐄𝐋𝐂 𓆪
            ᡕᠵ᠊ᡃ⁠⁠⁠⁠ ⸝⁠⁠⁠᠊߯᠆ࠣ࠘ᡁࠣ࠘᠊᠊ࠢ࠘𐡏 『 𝕃 𝕆 ℝ 𝔻 』🇮🇶 
            """
            try:
                await ev.edit(wt, buttons=gm2(uid))
            except QueryIdInvalidError:
                pass
        
        elif d == "menu_sesh":
            if uid in ownlord:
                try:
                    await ev.edit(buttons=gm3())
                except QueryIdInvalidError:
                    pass
    
    except Exception as e:
        pass

async def main():
    print("𓆩 𝐁𝐎𝐓 𝐒𝐓𝐑𝐓 𓆪")
    await client.run_until_disconnected()

if __name__ == "__main__":
    client.loop.run_until_complete(main())
    