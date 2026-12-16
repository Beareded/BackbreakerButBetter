# BackbreakerButBetter
A gameplay and quality-of-life mod for the Backbreaker PC port (College Edition Beta 0.2.0). It adds Madden-style icon passing, on-field button icons, a better QB camera, and a few tuning tweaks, with a one-click installer and uninstaller.  Unofficial fan mod. It does not include the game or any of its assets.



The port this was built on
https://drive.google.com/drive/folders/1nGbwAp83XIGsBTrdk7Rmd1Nd32rlouGs

The mod this is made for
https://drive.google.com/drive/folders/1EuxAvk0JQqKMNv7cF43utW3MvqaoVFiD

Features
Icon passing: X, Y, B, A and RB throw to receivers 1–5.
Tap for a lob pass, hold for a bullet pass.
R3 is a pump fake and L3 throws the ball away.
On-field button icons: the game's own button art appears above each receiver's head.
Before the snap, hold LB to see them.
During the play, the buttons stay on the same receiver when routes cross, after play-action, and when a receiver falls.
QB camera: faces downfield, pulled back and raised. You can change the distances live in settings.ini.
Receiver ball loss: lowers the chance a receiver loses the ball when hit right after a catch. Human and CPU values are set separately.
CPU tuning: smarter CPU ball carriers (evasion and defender awareness), a CPU difficulty tweak, and a divide-by-zero guard.
Intro skip: skips the two startup videos. Your originals are kept as .orig files.
Install
Close the game.
Put the BackbreakerButBetter 0.1 folder inside your game folder (the one with Backbreaker.exe, settings.ini and the game folder).
Double-click INSTALL.cmd. It needs Python 3.

Recommended: install the mods before you create a franchise profile, so the new profile starts with everything in place. If you add a profile later, run INSTALL.cmd again. It's safe to repeat.

Uninstall

Close the game and double-click UNINSTALL.cmd. It restores your original Backbreaker.exe and intro videos, removes bbhud.dll, and removes the mod lines from settings.ini. Your saves are never touched.

Settings

Add or edit these in settings.ini. They apply within about a second, even mid-game.

Setting	Default	Meaning

qb_camera_pullback	7	Metres the QB camera is pulled back (0–40)

qb_camera_raise	2	Metres the QB camera is raised (0–40)

wr_contact_drop_human	20	% of the normal ball-loss chance for human receivers (100 = original, 0 = never)

wr_contact_drop_cpu	20	Same for CPU receivers

Important: the settings.ini in the main game folder and the one inside each franchise profile (user\FranchiseProfiles\<profile>) are different files. Each profile uses its own. If you change a setting in one, change it in the other too.

Compatibility and notes
Built for College Edition Beta 0.2.0. The installer only accepts the clean exe, or the earlier build these mods were made on. Anything else is refused and nothing is changed. After a game update you'll need a new installer.
Your original exe is saved as Backbreaker.exe.before-bbmods until you uninstall.
Antivirus may flag bbhud.dll or the patched exe because they're unsigned custom code.
Close the game before installing or uninstalling. Windows blocks the exe swap while it's running.
Known issues
Starting an exhibition match can show a black screen. I haven't found the cause.
Receiver button labels were calibrated mainly for the default camera angle. Report any misplaced icons.
