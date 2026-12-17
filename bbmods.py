#!/usr/bin/env python3
"""BackbreakerButBetter 0.1 - installer / uninstaller.  Usage: bbmods.py install|uninstall [game folder]"""
import sys, os, json, hashlib, shutil, glob

HERE = os.path.dirname(os.path.abspath(__file__))
MARK_A = "# >>> bbmods (added by the Backbreaker mods installer; the uninstaller removes this block)"
MARK_B = "# <<< bbmods"
INI_BLOCK = MARK_A + """

# QB camera while you are the quarterback: metres pulled back and raised. Takes effect within a second, even mid-game.
qb_camera_pullback = 7
qb_camera_raise = 2

# Receiver ball loss when hit right after a catch, as a percent of the game's normal chance.
# 100 = original game, 0 = never lose the ball. Takes effect within a second, even mid-game.
wr_contact_drop_human = 20
wr_contact_drop_cpu = 20
""" + MARK_B + "\n"
BACKUP_EXE = "Backbreaker.exe.before-bbmods"
BACKUP_INI = "settings.ini.before-bbmods"
RECORD = "bbmods_install.json"
INTRO_NAMES = ("505.wmv", "nmlogo.wmv")
INTRO_REL = os.path.join("game", "media", "Movies", "Xbox360")
OLD_REL = os.path.join("mods", "media", "Movies", "Xbox360")

def old_clip_dirs(game):
    d = [os.path.join(game, OLD_REL)]
    for p in sorted(glob.glob(os.path.join(game, "user", "FranchiseProfiles", "*"))):
        if os.path.isdir(p): d.append(os.path.join(p, OLD_REL))
    return d

def clean_old_clips(game):
    for d in old_clip_dirs(game):
        for nm in INTRO_NAMES:
            for suf in ("", ".off"):
                p = os.path.join(d, nm + suf)
                if os.path.isfile(p) and os.path.getsize(p) < 200000:
                    try: os.remove(p)
                    except OSError: pass
        for x in (d, os.path.dirname(d), os.path.dirname(os.path.dirname(d)), os.path.dirname(os.path.dirname(os.path.dirname(d)))):
            try: os.rmdir(x)
            except OSError: break

def install_intro(game):
    clean_old_clips(game)
    d = os.path.join(game, INTRO_REL); n = 0
    if not os.path.isdir(d):
        print("Intro videos folder not found; intro skip not installed."); return
    for nm in INTRO_NAMES:
        act = os.path.join(d, nm); orig = act + ".orig"; clip = act + ".clip"
        src = os.path.join(HERE, "intro", nm)
        if not os.path.isfile(src): continue
        if not os.path.isfile(orig):
            if os.path.isfile(act) and os.path.getsize(act) >= 200000:
                os.replace(act, orig)
            else:
                continue
        shutil.copy2(src, clip)
        shutil.copy2(clip if os.path.isfile(clip) else src, act); n += 1
    print("Intro-skip installed for %d video(s) (originals saved as .orig)." % n)

def uninstall_intro(game):
    clean_old_clips(game)
    d = os.path.join(game, INTRO_REL); n = 0
    for nm in INTRO_NAMES:
        act = os.path.join(d, nm); orig = act + ".orig"; clip = act + ".clip"
        if os.path.isfile(orig):
            if os.path.isfile(act): os.remove(act)
            os.replace(orig, act); n += 1
        if os.path.isfile(clip): os.remove(clip)
    print("Original intro videos restored (%d)." % n)

def md5(b): return hashlib.md5(b).hexdigest()

def die(msg):
    print("\nSTOPPED: " + msg + "\nNothing was changed." if not msg.endswith("!") else "\n" + msg)
    sys.exit(1)

def find_game(arg):
    g = os.path.abspath(arg) if arg else None
    cands = [g] if g else [os.path.dirname(HERE), HERE, os.getcwd()]
    for c in cands:
        if c and os.path.isfile(os.path.join(c, "Backbreaker.exe")) and os.path.isdir(os.path.join(c, "game")):
            return c
    die("Could not find the game folder (the one with Backbreaker.exe and a 'game' folder).\n"
        "Put the BackbreakerButBetter 0.1 folder inside it, or run:  py bbmods.py install \"D:\\path\\to\\game folder\"")

def load_record(game):
    p = os.path.join(game, RECORD)
    return json.load(open(p)) if os.path.isfile(p) else None

def dll_targets(game):
    t = [game]
    t += sorted(glob.glob(os.path.join(game, "user", "FranchiseProfiles", "*")))
    return [x for x in t if os.path.isdir(x)]

def build_exe(base_bytes, data, base):
    out = bytearray(base_bytes[:data["head"]])
    for off, old, new in base["ops"]:
        old = bytes.fromhex(old); new = bytes.fromhex(new)
        if bytes(out[off:off+len(old)]) != old: die("Unexpected bytes in Backbreaker.exe at 0x%X." % off)
        out[off:off+len(new)] = new
    out += bytes.fromhex(data["tail"])
    if md5(bytes(out)) != data["final_md5"]: die("Self-check failed after patching (checksum mismatch).")
    return bytes(out)

def install(game):
    data = json.load(open(os.path.join(HERE, "bbmods_data.json")))
    dll = os.path.join(HERE, "bbhud.dll")
    if not os.path.isfile(dll): die("bbhud.dll is missing from the BackbreakerButBetter 0.1 folder.")
    exe_path = os.path.join(game, "Backbreaker.exe")
    cur = open(exe_path, "rb").read(); cm = md5(cur)
    if cm == data["final_md5"]:
        print("Backbreaker.exe already has the mods. Refreshing bbhud.dll and settings only.")
    else:
        base = next((b for b in data["bases"] if b["md5"] == cm), None)
        if not base:
            die("This Backbreaker.exe is not a version I recognise (checksum %s).\n"
                "The mods only install on the clean College Edition 0.2 exe (or the earlier build they were made on).\n"
                "If you updated the college mod, ask for a new installer." % cm)
        new = build_exe(cur, data, base)
        bk = os.path.join(game, BACKUP_EXE)
        if not os.path.exists(bk): shutil.copy2(exe_path, bk)
        tmp = exe_path + ".bbmods.tmp"
        open(tmp, "wb").write(new)
        try:
            if os.path.exists(exe_path):
                try: os.chmod(exe_path, 0o666)
                except OSError: pass
            os.replace(tmp, exe_path)
        except OSError as e:
            try: os.remove(tmp)
            except OSError: pass
            die("Could not replace Backbreaker.exe (%s). Close the game and try again." % e)
        print("Backbreaker.exe patched (original saved as %s)." % BACKUP_EXE)
    copied = []
    for t in dll_targets(game):
        try:
            shutil.copy2(dll, os.path.join(t, "bbhud.dll")); copied.append(t)
        except OSError as e:
            print("  could not copy bbhud.dll to %s (%s)" % (t, e))
    print("bbhud.dll copied to %d folder(s)." % len(copied))
    install_intro(game)
    for t in dll_targets(game):
        ini = os.path.join(t, "settings.ini")
        if t != game and not os.path.isfile(ini): continue
        txt = open(ini, encoding="utf-8", errors="replace").read() if os.path.isfile(ini) else ""
        where = "settings.ini" if t == game else "profile %s settings.ini" % os.path.basename(t)
        if MARK_A not in txt:
            if os.path.isfile(ini) and not os.path.exists(os.path.join(t, BACKUP_INI)):
                shutil.copy2(ini, os.path.join(t, BACKUP_INI))
            with open(ini, "w", encoding="utf-8", newline="") as f:
                f.write(txt.rstrip("\r\n") + ("\n\n" if txt.strip() else "") + INI_BLOCK)
            print("Added the BackbreakerButBetter settings to " + where + ".")
    json.dump({"dll_folders": copied}, open(os.path.join(game, RECORD), "w"))
    print("\nDone. Start the game as usual (PLAY COLLEGE.cmd).")
    print("If you later add a new franchise profile, run INSTALL again so it gets bbhud.dll too.")

def uninstall(game):
    data = json.load(open(os.path.join(HERE, "bbmods_data.json")))
    exe_path = os.path.join(game, "Backbreaker.exe")
    bk = os.path.join(game, BACKUP_EXE)
    cur = md5(open(exe_path, "rb").read())
    if cur in data.get("modded_md5", [data["final_md5"]]):
        if not os.path.isfile(bk): die("The backup %s is missing, so I can't restore the original exe." % BACKUP_EXE)
        b = open(bk, "rb").read()
        tmp = exe_path + ".bbmods.tmp"
        open(tmp, "wb").write(b)
        try:
            try: os.chmod(exe_path, 0o666)
            except OSError: pass
            os.replace(tmp, exe_path)
        except OSError as e:
            try: os.remove(tmp)
            except OSError: pass
            die("Could not replace Backbreaker.exe (%s). Close the game and try again." % e)
        os.remove(bk)
        print("Original Backbreaker.exe restored.")
    else:
        print("Backbreaker.exe does not have the mods (already original?). Leaving it alone.")
    rec = load_record(game)
    folders = (rec or {}).get("dll_folders") or dll_targets(game)
    n = 0
    for t in folders:
        p = os.path.join(t, "bbhud.dll")
        if os.path.isfile(p):
            try: os.remove(p); n += 1
            except OSError as e: print("  could not delete %s (%s)" % (p, e))
    print("bbhud.dll removed from %d folder(s)." % n)
    uninstall_intro(game)
    for t in dll_targets(game):
        ini = os.path.join(t, "settings.ini")
        if os.path.isfile(ini):
            txt = open(ini, encoding="utf-8", errors="replace").read()
            if MARK_A in txt and MARK_B in txt:
                a = txt.index(MARK_A); b = txt.index(MARK_B) + len(MARK_B)
                txt = (txt[:a].rstrip("\r\n") + "\n" + txt[b:].lstrip("\r\n")).rstrip("\r\n") + "\n"
                open(ini, "w", encoding="utf-8", newline="").write(txt)
                print("Removed the mod settings from " + ini + ".")
        try: os.remove(os.path.join(t, BACKUP_INI))
        except OSError: pass
    try: os.remove(os.path.join(game, RECORD))
    except OSError: pass
    print("\nUninstalled. Your saves were never touched.")

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("install", "uninstall"):
        print(__doc__); sys.exit(2)
    g = find_game(sys.argv[2] if len(sys.argv) > 2 else None)
    print("BackbreakerButBetter 0.1\nGame folder: " + g + "\n")
    (install if sys.argv[1] == "install" else uninstall)(g)
