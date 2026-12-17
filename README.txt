BACKBREAKER BUT BETTER 0.1 - install / uninstall
================================================

HOW TO INSTALL
1. Close the game.
2. Put this whole "BackbreakerButBetter 0.1" folder inside your game folder (the one with
   Backbreaker.exe, settings.ini and the "game" folder).
3. Double-click INSTALL.cmd. It needs Python 3 (the same Python your college launcher uses).
Run it again any time (for example after adding a new franchise profile); it is safe to repeat.

RECOMMENDED: install the mods BEFORE you create a franchise profile, so the new profile starts out with
bbhud.dll and the settings already in place.
REMEMBER: the settings.ini in the main game folder and the settings.ini inside each franchise profile
(user\FranchiseProfiles\<profile>) are DIFFERENT files. Each profile uses its own. If you change a setting
in one, change it in the other too, or the change may seem to do nothing.

HOW TO UNINSTALL
Close the game and double-click UNINSTALL.cmd. It puts your original Backbreaker.exe back,
removes bbhud.dll everywhere and removes the mod lines from settings.ini.
Your saves are never touched.

WHAT IT DOES
- Patches Backbreaker.exe. Only the clean College Edition 0.2 exe (or the earlier build these mods
  were made on) is accepted; anything else is refused and nothing is changed. Your original exe is
  saved as Backbreaker.exe.before-bbmods until you uninstall.
- Copies bbhud.dll into the game folder and every user\FranchiseProfiles\<profile> folder.
- Swaps the two startup intro videos in game\media\Movies\Xbox360 for tiny clips. Your originals are
  kept next to them as 505.wmv.orig and nmlogo.wmv.orig, and uninstalling puts them back.
- Adds a block to settings.ini in the game folder and in every profile that has its own settings.ini (marked "bbmods").

WHAT YOU GET
- Madden-style icon passing: X, Y, B, A and RB (5th receiver) throw to receivers 1-5.
  Tap = lob, hold = bullet. R3 = pump fake, L3 = throw away.
- Colored button icons (the game's own) above each receiver's head, before the snap while holding LB
  and during the play. Buttons stay on the same receiver when routes cross.
- QB camera that faces downfield, pulled back and raised.
- Smarter CPU ball carriers (evasion / defender awareness), CPU difficulty tweak,
  lower receiver ball loss on contact after a catch.
- Skips the two startup intro videos.

SETTINGS (settings.ini, change them while the game runs; applied within a second)
  qb_camera_pullback = 7      metres the QB camera is pulled back (0-40)
  qb_camera_raise = 2         metres the QB camera is raised (0-40)
  wr_contact_drop_human = 20  % of normal ball-loss chance for human receivers hit after a catch
  wr_contact_drop_cpu = 20    same for CPU receivers   (100 = original game, 0 = never lose it)

NOTES
- Antivirus may flag bbhud.dll or the patched exe because they are unsigned custom code.
- If the game gets updated, the installer will refuse the new exe; a new installer is needed.
- If the game is running when you install/uninstall, Windows will block the exe swap; close it first.
