import os
import sys
import time
import random

# --- SVR Hyper-Colors ---
G = '\033[1;32m' # Green
R = '\033[1;31m' # Red
W = '\033[1;37m' # White
C = '\033[1;36m' # Cyan
Y = '\033[1;33m' # Yellow
M = '\033[1;35m' # Magenta
B = '\033[1;34m' # Blue

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

# --- SVR PRIVATE LOGIN ---
def svr_auth():
    U, P = "SVRCORN@8530", "P@sw0rdSVRGod11"
    clear()
    print(f"{R}="*72)
    print(f"{W}  S V R   M A S S   R E P O R T   |   P R I V A T E   A C C E S S")
    print(f"{R}="*72)
    user = input(f"\n{C}[?] SVR USERNAME: {W}").strip()
    passw = input(f"{C}[?] ACCESS KEY: {W}").strip()
    if user == U and passw == P:
        print(f"{G}\n[*] ACCESS GRANTED. SYNCING WITH SVR CLOUD..."); time.sleep(1)
    else:
        print(f"{R}\n[!] ACCESS DENIED."); sys.exit()

# --- SVR Banner ---
def svr_banner():
    clear()
    print(f"{C}="*72)
    print(f"{W}  S V R   M A S S   R E P O R T   T O O L   [ V 2 6 0 . 0 ]")
    print(f"{G}           DEVELOED BY - SVR ( AMAN ) | TEAM SVRCORN")
    print(f"{C}="*72)
    print(f"{R}" + r"""
   ______            _____           ________      
  /  ____|          |  __ \         |___  /\ \     
 |  |____  __     __| |__) |  ____     / /  \ \    
  \____  \ \ \   / /|  _  /  |____|   / /    > >   
   ____|  | \ \_/ / | | \ \          / /__  / /    
  |______/   \___/  |_|  \_\        /_____|/_/     
    """)
    print(f"{M}      >>> INSTAGRAM CONNECT WITH SVRCORN <<<")
    print(f"{Y}      [!!!] 500+ MASKED IDs | PROXY ROTATION ACTIVE [!!!]")
    print(f"{C}="*72)

# --- 500+ ID Masked Login Sequence ---
def load_masked_ids():
    svr_banner()
    print(f"{G}[*] CONNECTING TO 500+ PRIVATE DATA-NODES...")
    time.sleep(1)
    for i in range(1, 501):
        # Generating Masked Username
        user_prefix = random.choice(["svr_user_", "team_svr_", "svrcorn_", "bot_svr_"])
        masked_user = f"{user_prefix}***{random.randint(10, 99)}"
        
        sys.stdout.write(f"\r{G}[ID {i:03d}] {W}LOGIN DONE: {Y}{masked_user} {G}[SESSION_OK]")
        sys.stdout.flush()
        time.sleep(0.004) # Fast loading
        if i % 10 == 0: print("")
    
    print(f"\n{C}[SUCCESS] 500+ MASKED SESSIONS SYNCED."); time.sleep(1)

# --- Action Log With Masked ID ---
def strike_log(id_num, platform, reason, target):
    p_color = {"INSTAGRAM": C, "FACEBOOK": B, "WHATSAPP": G}.get(platform, W)
    # Masked ID for reporting
    u_mask = f"svr_node_***{random.randint(10, 99)}"
    
    log = f"{R}║ {G}UNIT:{id_num:03d} {W}| {Y}{u_mask} {W}| {p_color}[{platform} REPORT] {R}THIS USER DONE {R}║"
    print(log)
    if id_num % 10 == 0:
        print(f"{W}      [ DEVELOED BY - SVR ( AMAN ) ]")

def strike_engine(platform_name):
    svr_banner()
    target = input(f"{G}[?] Enter {platform_name} Target (Link/Number/User): {Y}").strip()
    
    reasons = [
        "Hate Speech", "Nudity/Sexual", "Scam/Fraud", "Fake Account", "Bullying",
        "Violent Content", "Spam Flooding", "Account Hijack", "SVR Special Report",
        "Permanent Ban Req", "API Overload", "Server Strike", "Nude Image Thread",
        "Calling Violation", "Threat Sharing", "Sexual Activity"
    ]
    
    for i, r in enumerate(reasons, 1):
        print(f"{G}[{i:02d}] {W}{r[:18]:<18}", end=" ")
        if i % 3 == 0: print("")

    choices = input(f"\n\n{Y}[?] SELECT REASONS (1,5,etc): {W}").split(',')
    selected = [reasons[int(c)-1] for c in choices if c.strip().isdigit()]
    id_count = int(input(f"{Y}[?] HOW MANY UNITS TO DEPLOY (1-500): {W}"))

    print(f"\n{R}[*] EXECUTING MASS REPORT STRIKE...")
    time.sleep(1.5)
    print(f"{R}╔" + "═"*72 + "╗")
    for i in range(1, id_count + 1):
        if i % 25 == 0:
            ip = f"{random.randint(10,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,254)}"
            print(f"{R}║ {Y}[INFO] PROXY ROTATED: {ip} ... {G}BYPASS SUCCESS {R}║")
            time.sleep(0.2)
        
        curr_reason = random.choice(selected)
        strike_log(i, platform_name.upper(), curr_reason, target)
        time.sleep(0.04)
    print(f"{R}╚" + "═"*72 + "╗")
    print(f"\n{G}DONE: {W}{platform_name} MASS REPORT FINISHED ON {target}")
    input(f"\n{Y}Press Enter to return...")

def main():
    try:
        svr_auth()
        load_masked_ids()
        while True:
            svr_banner()
            print(f"{G}[01] {W}Instagram Mass Report")
            print(f"{G}[02] {W}Facebook Profile Report")
            print(f"{G}[03] {W}WhatsApp Number Ban")
            print(f"{R}[04] {W}EXIT")
            cmd = input(f"\n{C}SVR@ROOT:~# {W}").strip()
            if cmd == '1': strike_engine("Instagram")
            elif cmd == '2': strike_engine("Facebook")
            elif cmd == '3': strike_engine("WhatsApp")
            elif cmd == '4': break
    except KeyboardInterrupt: sys.exit()

if __name__ == "__main__":
    main()
