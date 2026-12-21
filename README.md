# Media Player Classic PS5

A port of **Media Player Classic - Home Cinema** (MPC-HC 1.7.13) to the PlayStation 5: MPC-HC's window,
menus, toolbar, seek bar, status bar, dialogs and keyboard behaviour, drawn as Windows 10 draws them, on a
native PS5 app that plays video and music from **USB drives, the console's storage, disc drives (the PS5's own and
USB drives: data discs, unencrypted DVD-Video and Blu-ray), Windows/Samba network shares (SMB) and the Internet
(HTTP/HTTPS, HLS)**.

On Windows MPC-HC plays through DirectShow and LAV Filters, which are FFmpeg inside; here the playback engine
is **FFmpeg 7.1.5** itself (with **dav1d** for AV1), built for the console, and SMB shares are read with
**libsmb2**, the library VLC's SMB module uses.

PS5 port by [github.com/MisterTemaki](https://github.com/MisterTemaki), with the PS5 layer of
[PS5SX2](https://github.com/MisterTemaki) (video out, sound, pad, the installer and the sandbox helper).

![Media Player Classic PS5](docs/screenshots/window.png)

**1.7.2: issue #13, Cross in the file browser.** In a dialog or a menu, the D-pad, L1 / R1, L2 / R2 and Triangle now
hide the pointer (in the playlist, Up / Down), so Cross acts on what is highlighted. Up to 1.7.1, once the pointer had
been left over the file browser's list (File > Quick Open File), Cross opened the folder under it whatever the D-pad had
highlighted (reported by Sulfurico-One64, who also found the cause). With the pointer outside the file browser, Cross
opens what is highlighted in its list. The left stick brings the pointer back. Also fixed: an address kept with its
password opened without it when the app couldn't save its encrypted password file at the start. See the
[1.7.2 release notes](docs/RELEASE-NOTES-v1.7.2.md).

**1.7.1: issue #11 (the logo alone on the screen) and an audit's fixes.** The app always starts in its window now:
up to 1.7.0, full screen was saved as "Launch files in fullscreen", so after a film in full screen the next start
showed only the logo. With the menu bar hidden, the OSD says which button opens the menu. A network share that
stops answering no longer freezes the app (Close, the next file, the Open dialog), the end of every file is played
to its end, the file position is kept when the app is closed from the home screen, and menus taller than the screen
scroll. The settings backup now keeps the fonts folder too, and Options > Miscellaneous says what listing the app
under Games brings: the PS5's screenshots, video clips and play time (#12). **If you had ticked "Launch files in
fullscreen", tick it again.** See the
[1.7.1 release notes](docs/RELEASE-NOTES-v1.7.1.md) and the [audit report](docs/AUDIT-v1.7.1.md).

> **Status (1.7.1):** run on a PS5 before release by the author, using the release's binary:
> - issue #11: after full screen and File > Exit, the app started again in its window;
> - the GPU start;
> - 1080p, 4K and 4K HDR10 films with the console's decoder, the Experimental preset at 1.7.0's cost;
> - a file played to its end;
> - an 8K film on the CPU.

**1.7.0: video post-processing on the GPU, suggested by Cris Valente.** **View > Options > Output > Shaders** (or
**Play > Shaders**) runs the video through compute passes before it reaches the screen: **Performance** (FSR 1
upscaling and sharpening), **Quality** (debanding and light deblocking, then FSR 1), **Experimental** (Quality and
motion smoothing, pictures made between the film's own for the 60 Hz screen) or **Custom**, with brightness,
contrast and saturation controls. **Off** (the default) draws the video as 1.6 does. **View > Options >
Miscellaneous** now also chooses whether the home screen lists the app under **Media** or **Games**. 1.7.0 includes
1.6.4's fixes below (1.6.4 wasn't released on its own). See [Shaders](#shaders-17), the
[design notes](docs/POST-PROCESSING.md) and the [1.7.0 release notes](docs/RELEASE-NOTES-v1.7.0.md).

> **Status (1.7.0):** the presets ran on a PS5 with 1080p, 4K and 4K HDR10 films at 24 fps: 0.5 to 5.2 ms of GPU
> time per frame, HDR10 output kept, motion smoothing without blended cuts (see the release notes). The GPU device is
> now created with new features (A2B10G10R10 and 16-bit storage images, and 16-bit arithmetic on most starts) even
> with Shaders Off. If the app falls back to the software renderer on your console, which it does by itself after a
> GPU start that fails, please send `boot.log` (with **Debug logs** on).

**1.6.4: Stop keeps the file's position, and an audit's fixes.** Up to 1.6.3, a file stopped with **Stop** and then
closed (or the app exited) opened again from the start, because Stop goes back to the start. Now it opens again where
Stop was pressed, as after a Pause. Settings are saved again when the saved network passwords can't be read (after
a copy of `/data/mpcps5` over FTP, for instance), and playlists made elsewhere open whole. See the
[1.6.4 release notes](docs/RELEASE-NOTES-v1.6.4.md).

**1.6.3: settings backup, and the app under Media.** **View > Options > Miscellaneous > Backup** keeps a copy of
the settings (Options, Keys, favorites, recent files, file positions, network locations) on a USB drive, written
again whenever they change, and **Import...** brings it back after a factory reset or on another PS5 (#10). The
app now declares itself a media application, for the home screen to list it under **Media** instead of Games (#6). See [settings backup](docs/SETTINGS-BACKUP.md)
and the [1.6.3 release notes](docs/RELEASE-NOTES-v1.6.3.md).

**1.6.2: encrypted network passwords.** Passwords are masked in the SMB form and hidden from
addresses. **Save password on this PS5** reuses the encrypted password automatically after restart, with no
master password or extra dialog. Open **View > Options > Miscellaneous > Network locations > Add...** to
access the checkbox. See [saved network passwords](docs/NETWORK-PASSWORDS.md) and the
[1.6.2 release notes](docs/RELEASE-NOTES-v1.6.2.md) for downloads and updating.

**1.6.1: dark mode.** Choose **View > Options > Player > Theme > Dark**, then **Apply** or **OK**.
The interface changes immediately and remembers the selection after restart. **Light** remains the default for
existing settings. The theme covers the window, toolbar, menus, playlist, file browser and dialogs; video,
subtitles and custom subtitle colors keep their original colors. See [dark mode notes](docs/DARK-MODE.md)
and the [1.6.1 release notes](docs/RELEASE-NOTES-v1.6.1.md).

> **Status (1.6.0):** the shared player was run on PS5 13.60 with kstuff: RADV opened on the first attempt,
> and H.264 and 4K HEVC Main10 used the console decoder. The 4K test decoded 1,797 frames with no decoder errors,
> with seven displayed frames dropped; it included pauses and controls, so it was not a continuous benchmark.
> **hdr2 corrects the app's HDR profile and still needs a console retest. Native HDR10 output has not been
> confirmed on an HDR10 TV.** SDR tone mapping remained available on the test TV, which does not support HDR10.
> See [changes](docs/GPU-HDR-CHANGES.md), [test results](docs/PS5-VALIDATION-v1.6-gpu-hdr2.md)
> and [build notes](docs/BUILD-GPU-HDR.md). The [1.6.0 release notes](docs/RELEASE-NOTES-v1.6.0.md) list the downloads
> and update instructions. The application ZIP is available for **Help > Check for updates**; its installation
> was checked with the 1.5.4 and 1.6 updater code on the host. A console update test is still needed.
> Historical 1.5.4 status follows.
>
> **Status (1.5.4):** builds with the ps5-payload-dev SDK into a signed native app and passes 613 host tests
> (the same code on Linux, the PS5 calls faked: playback, subtitles, chapters, tracks, HTTP, SMB, the pointer,
> the dialogs, the on-screen keyboard, the installer and the helper; the PS5's video decoder through a stand-in,
> HDR tone mapping, 5.1/7.1 output; disc images in stand-in drives). 1.5.1 was reported to open on a PS5, and 1.5.2 was
> run on a PS5 before release by the author (it opens and plays); 1.5.3 was run on a PS5 before release by the author,
> and its changes (Square with another action, the fullscreen controls shown over them, the picture following held
> jumps) worked there. **1.5.4's restart after an update (the helper opening the app again) hasn't been run on a PS5
> yet.** Much of the rest **hasn't been confirmed on a console yet** -- please report what works and what
> doesn't (with **View > Options > Miscellaneous > Debug logs** on -- `debug_logs=1` in `/data/mpcps5/mpc-hc.ini` -- the
> log goes to `/data/mpcps5/logs/boot.log`).

**1.1:** what VLC for PS5 ([ZiZc3/VLC](https://github.com/ZiZc3/VLC)) showed can be done on the console:
**hardware decoding** of H.264 and HEVC (8 and 10-bit, up to 4K) on the PS5's video decoder, **HDR10 and HLG
tone mapping** to the SDR picture, and **5.1 / 7.1 output** on the console's 8-channel port. See
[Hardware decoding, HDR and surround](#hardware-decoding-hdr-and-surround). And **Help > Check for updates**
works: the app updates itself from its GitHub releases, as Porpoise does (see [Updates](#updates)).

**1.6:** **the video is drawn by the GPU** (Vulkan, through Mesa's RADV driver built into the app), for 4K HDR films
that dropped pictures on the CPU:
- **Up to 1.5.4 every picture went through the CPU**: the decoder's picture copied into an FFmpeg frame, scaled and
  converted to RGB by libswscale (bicubic, six threads; for HDR to 16-bit RGB, then tone mapped on six more), copied
  into the window, then into the screen's buffer. Now the GPU takes the picture as the decoder gave it (NV12, P010 and
  the console decoder's own 10-bit, yuv420p to yuv444p in 8 to 16 bits, gray, RGB) and, in one pass, scales it to the
  window, converts it with the stream's colour matrix and range, and tone maps HDR10 / HLG with **the same curves and
  settings as before** (BT.2390, Hable, Reinhard, Off; the white) -- at the TV's resolution (4K on a 4K TV).
- **Zero-copy path for compatible console decoder pictures**: the GPU reads them where the decoder wrote them (its buffers
  are shared with the GPU); FFmpeg's own pictures are copied once. The decoder always keeps buffers of its own free.
- **The window, menus, subtitles and the OSD look exactly as before**: they are drawn as before and laid over the
  picture by the GPU (the PC tests compare the screens with 1.5.4's renderer: the same pixels).
- **Options > Output**: "GPU renderer" (the default) or "Software renderer" (1.5.4's, from the next start), and the
  GPU's **Resizer**: Bilinear (the default) or Bicubic (sharper). R3 + Square (and View > Statistics) show the GPU's
  times ("GPU 1.2 ms, in place" -- or "copy 0.4 ms").
- **If the GPU can't be used** (it fails to start, a start died while setting it up, a picture it can't take, it fails
  while running), the app uses 1.5.4's renderer by itself and says why in `boot.log` (`[video]`, `[gpu]`).
- The refresh rate stays 60 Hz: the console's video output, as the app drives it, offers 59.94 Hz (and 119.88 Hz for
  titles that declare it); no 24 / 25 / 50 Hz mode is known.

**1.5.4:** a fix for **Restart after an in-app update**, reported on
[#3](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/3) (PS5 13.60, ShadowMount+): Restart went back to
the home screen instead of opening the new version, and the home screen's App Information still showed the old one.
- **Restart opens the app again.** Up to 1.5.3 it was `sceSystemServiceLoadExec(eboot.bin)`, which on the console only
  ends the app. Now the app asks the helper payload to open it again and ends the normal way; the helper waits until
  the app's process is gone (up to 30 s: if it still runs then, nothing is opened -- never two copies), waits 8 s more
  (a title opened while its old copy is still closing fails), checks that no copy of it was opened meanwhile, and asks
  the system to open it for the user in front. If it can't, a notification in the app's language says to open it from
  the home screen. This needs a **1.5.4 helper: put the 1.5.4 ELF in your autoload**. With an older helper (or none)
  Restart says, as before, to close the app and open it again; and **updating to 1.5.4** from 1.5.3 still goes
  through 1.5.3's restart (it is the old app that restarts). See [Updates](#updates).
- **App Information's version is deliberately not written.** It lives in the console's app databases, which the app
  doesn't touch (why, and how to refresh it: [Updates](#updates)); the restart question says it may keep showing an
  older version. Help > About says the version that runs. The message at a start that still runs the old version no
  longer says running ShadowMount+ again "registers the app again": it only mounts the folder again.

**1.5.3:** what **Sulfurico-One64** asked for on [#3](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/3),
playing films from an external hard disk:
- **Square given another action** in Options > Player > Keys (Next audio track, say) **does it with the pointer showing
  too**. Up to 1.5.2 Square was the right-click whenever the pointer showed (3 s after it last moved), whatever Keys
  gave it. With Square at its default nothing changes. The window's right-click is then the touchpad pressed with two
  fingers (and the context menu's commands are in the menu bar, Options); with "The touchpad as the pointer" off,
  Square stays the right-click while the pointer shows, as before, so there always is one (the playlist's own menu
  needs it). In menus, dialogs and the on-screen keyboard Square keeps its fixed meaning; R3 held with Square still
  shows the statistics.
- **Options > Fullscreen > Hide controls in fullscreen** has MPC-HC's choice under it: **Show when the pointer moves**
  (as before, the default) or **Show when the pointer is over them** (MPC-HC's "Show when hovering control"): the seek
  bar, the toolbar and the status bar show only while the pointer is at the bottom of the screen where they appear,
  and hide a second after it leaves. Moving the pointer inside a dialog over the picture (Options, styling the
  subtitles those bars would cover) no longer brings them up, unless it goes to that band beside the dialog. Kept in
  `mpc-hc.ini` (`HideFullscreenControlsPolicy`, MPC-HC's key: 1 over them, 2 when it moves); older files keep today's
  behaviour.
- **Holding a jump button, the picture follows**: each repeat (every 0.07 s) asked an exact seek, which decodes from
  the keyframe before the target up to it, and every new one dropped the one still decoding -- with a 4K film on a
  hard disk almost no picture showed until the button was let go. Now, while a jump is held (the D-pad, the right
  stick, L2 / R2 with Left / Right, any button given a jump), the picture goes by keyframes, one seek at a time (the
  next once the last one's picture is shown, the latest target waiting meanwhile), so it changes several times a
  second (on the host build: 4-6 pictures a second on a 1080p film with a keyframe every 10 s; how often on a PS5
  with a 4K film from a hard disk, only a console can tell). A seek being done is never dropped: on a very slow source
  (a share over Wi-Fi, a disc) the picture changes less often, but it changes. The time in the OSD and on the seek bar
  counts the jumps as before, and when it is let go one exact seek puts playback exactly where they added up to; a
  jump held across the opening of the next file starts from where that file is. A single press is exact, as before.
  Dragging the seek bar had the same problem (a keyframe seek at every step of the pointer, each dropping the last):
  it goes one seek at a time too, and a window opening over it while it is held ends the drag there, exactly.

**1.5.2:** fixes from a full code review, nothing new to learn:
- **C++ exceptions inside the app**: up to 1.5.1 the app's C++ runtime was half its own and half the console's (the
  order the build linked them in): a C++ error thrown inside the app would have crashed it in the console's half, and
  the dialogs' type checks ran on the console's copy. Stella PS5 1.0 crashed that way starting any game. Now the whole
  runtime is the app's own, the build refuses an eboot that takes any of it from the console (`tools/check_imports.py`),
  a memory request that fails is a C++ error the code can handle (it stopped the app outright before), and with Debug
  logs on `boot.log` says `[boot] exceptions: ok` at the start. A crash by SIGSYS (a call the console refuses) is in the
  crash log now. Only a PS5 can confirm that line says "ok" there.
- **A thread the console refuses** (it caps how many an app has) ended the app; now that file fails to open with a
  message (or plays without sound, without a disc's read-ahead, with the tone mapping on fewer threads), and the app
  runs on.
- **Blu-ray `.sup` and VobSub (`.idx` + `.sub`) subtitle files** beside a film, or opened with File > Load Subtitle,
  never loaded (they went through the text subtitles' conversion); they load now (VobSub from the console's own
  storage: not from a share or a disc).
- **Blu-ray (PGS), DVD and DVB subtitles**: every picture of every bitmap subtitle track was kept for the whole film
  (with a Blu-ray remux's dozen PGS tracks, gigabytes by its end). Over 256 MB, the pictures of lines more than 30 s
  away from the one playing go now (decoded again when the film gets back to them, a subtitle file's too); text
  subtitles are kept as before.
- **Updates**: `update.journal`'s SHA-256 of a replaced file is of the whole file (it was of its first MB only, so after
  a cut-off install a new `eboot.bin` whose first MB matched the old one's could pass for it); the "a newer version is
  available" notification no longer holds up the window while the console shows it. A journal 1.5.1 left behind is
  still understood.
- **Passwords on the screen**: File > Open File...'s list showed the Recent Files with their network passwords, and an
  `http://` (or `rtsp://`...) address typed with `user:password@` showed its password in the title bar and in Recent
  Files -- and one with nothing after its server, in the failure message and the notification too. They are left out
  now (the address still opens with its password).
- **Damaged or made-up files**: a font in `/data/mpcps5/fonts` whose glyph says it is enormous isn't drawn (it would have
  taken gigabytes), and one whose lines or letters say they are far bigger than its size is taken at a few times its
  size (each subtitle line's picture was that big); an audio file's cover over 8192 pixels a side isn't decoded (the logo shows); File > Save Image of a
  file whose name has `%2F` in it keeps the picture in the screenshots folder.
- **Building**: a changed font, logo or CA list is built in again, and a new `VERSION` or release key rebuilds what
  carries it, without a `make clean`.
- The CRT shaders left over from the emulator ports (the player never drew with them) are out of the app.

**1.5.1:** a fix for **1.5 not opening on the console** (it stopped at launch with "signal: 12 (SIGSYS)"),
found by **Sulfurico-One64** ([#3](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/3)). To find the folder
ShadowMount+ runs the app from, 1.5's app called `statfs` / `getfsstat`, which the SDK has only in `libkernel_sys` --
a library for the console's system processes, not for a title -- so 1.5's eboot asked to load `libkernel_sys.sprx`
and the console stopped it. In 1.5.1 the app asks the helper payload, where those calls belong; with an older helper
(1.4's or 1.5's, e.g. in your autoload) or none it goes by ShadowMount+'s link, checked against what the console shows,
and otherwise writes nothing (see [Updates](#updates)). Its eboot imports exactly what 1.4's did, and the build now
fails if the eboot would need any library or symbol a title can't load (`tools/check_imports.py`). If 1.5 doesn't open
for you, see [If the app doesn't open](#if-the-app-doesnt-open). Only a PS5 can confirm that 1.5.1 opens again.

**1.5:** what Sulfurico-One64 asked for in a new comment on
[#1](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/1), and the in-app update fixed for ShadowMount+:
- **More buttons and actions in Options > Player > Keys**: **Options** and the **right stick's four directions** (up,
  down, left, right) are rows of their own. New actions: **Faster / Slower / Normal speed** (MPC-HC's Increase /
  Decrease / Reset Rate: twice / half as fast, "Speed: 2.00x"), **Options...** and **Options at a page** (Player, Keys,
  Playback, Output, Fullscreen, Subtitles, Default Style, Audio Switcher, Miscellaneous), Frame Step, Open File...,
  Playlist on/off, Next aspect ratio. By default the right stick left / right jumps 1 s back / forward, so L2 / R2 can
  be the speed, as he suggested. Options given another action still opens the menu bar when held half a second.
- **The DualSense touchpad is the pointer** (as DS4Windows makes it on a PC): a finger moves it (relative, as a laptop's
  touchpad, faster for a quick stroke), pressing the touchpad clicks (with two fingers on it: a right-click); while
  the pointer is hidden a press only shows it, and a finger rolling a little as it presses doesn't move it off what it
  is on (a longer stroke while pressed drags). On by default; off in Options > Player > Keys.
- **Windows can be moved**: drag a dialog -- Options, Properties, Go To, Open... -- by its title bar with the pointer
  (Cross or the touchpad's click held), as on Windows; it stays on the screen, and Options opens where it was left
  (kept in `mpc-hc.ini`) and at the page it was left on, as MPC-HC. Handy for tuning the subtitles or the picture with
  the film visible.
- **Updates with ShadowMount+**: he found that after the in-app update and Close & Restart the app was still the old
  version. ShadowMount+ runs the app from a mount of its folder (`/system_ex/app/PPSA99015`), which can be another
  folder than `/data/homebrew/PPSA99015` (a USB drive's, an image...): the update now goes into the folder the console
  really runs, written through that mount; an image or a read-only folder is said before anything is downloaded; the
  restart opens the eboot the console runs, and the next start checks the version and says what to do if it is still
  the old one. See [Updates](#updates). **Going from 1.4 to 1.5** the update is still installed by 1.4's updater,
  which writes `/data/homebrew/PPSA99015`: if ShadowMount+ runs your copy from another folder (a USB drive, an
  image...), send the 1.5 payload once instead (or close the app, uninstall it from the home screen and run
  ShadowMount+ again, as Sulfurico-One64 did). From 1.5 on, updates go to the right folder.
- **Fixed: a DVD-Video seek back early in a title** (in 1.4): seeking back to the first second or so went on from where
  it was. The first audio packet after a seek on a DVD has no timestamp, and the position was taken from before the
  seek; it now starts at the seek's target (and audio with no timestamps at all, from where playback starts, as
  before).
- **Fixed: two timing slips** (in 1.4 too): right after a seek, audio decoded before it could put the position back
  for a moment; and a slow frame while a button was pressed briefly could count as holding it, so R1 skipped two
  chapters. A button now repeats (or Options opens the menu bar) only once it has been seen held across frames.

**1.4:** what MachoMan1988 asked for ([#2](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/2)): "attach my
external blu ray disc drive to enjoy my movies in the same way they are doing with PS2 disc games". **Disc drives**
-- the PS5's own and a USB drive -- appear in the Open dialog as *Disc drive (name)* / *USB disc drive (name)*, and in
**File > Open Disc**: **data discs** (CD-ROM through a USB drive, DVD±R, BD-R with files: UDF, ISO 9660, Joliet)
open like a USB drive, and **unencrypted DVD-Video and Blu-ray** play their main title, with their chapters and
audio/subtitle tracks (**Navigate > Titles** for the others). **No decryption of any kind**: a commercial (encrypted)
film is recognised and refused with a message -- on a PS5 with a disc drive, the console's own player plays it. Disc
reading follows **5S2CD** (by The7mirrors, a fork of PS5SX2), which reads PS2 discs from the same drives. Not tried on
a PS5 yet; see [Discs](#discs) for what plays and what doesn't.

**1.3.1:** what Sulfurico-One64 also asked for, in a comment on
[#1](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/1): adjusting the sound "like we can do on the PC
version". **Options > Audio Switcher** now has MPC-HC's **Normalize**, **Max amplification** and **Regain volume**:
quiet films are raised (up to the max amplification, 400 % by default) without the loud parts clipping, and with
Regain volume the level comes back up after a loud passage. Off by default, as in MPC-HC. See [Audio](#audio).
Also fixed: with Options > Output > Audio Renderer on surround, the first ~0.3 s of each 5.1/7.1 film went to the
stereo output and most of it was dropped when the 8-channel output took over; the film now starts on it.

**1.3:** what Sulfurico-One64 asked for ([MediaPlayerClassicPS5#1](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/1)):
- **The subtitle font**: Options > Subtitles > Default Style's Font lists Selawik (Segoe UI), Roboto and every
  `.ttf`/`.otf`/`.ttc` in `/data/mpcps5/fonts` by the font's own name; SRT, WebVTT, MicroDVD and the other text formats
  are drawn in the one chosen (ASS/SSA keep their own styles, as in MPC-HC). The folder is read when Options opens, so
  a font copied in while the app runs is there without a restart. Bold uses the family's bold file when the folder has
  one (the face marked bold, the weight nearest 700), else the letters are thickened (a synthetic bold); a character
  the font hasn't got still comes from the others. Every file is checked before it is used: one that isn't a whole,
  readable font (a copy cut off half way, a damaged file) is left out and the log says why, and it is read again
  once the file changes (copied again).
- **More Default Style options**, as MPC-HC's page: the text and outline colours, the shadow, **Opaque box** (a box
  behind each line, in the outline colour, with its opacity), and a preview; the bottom margin now does something.
  The defaults are MPC-HC's look, as before.
- **The controller's keys**: **Options > Player > Keys** gives each button in the window an action from a list --
  jumps, chapters, volume, full screen, Go To, the menus, **subtitle delay -/+**, **next subtitle track**, **next
  audio track**, audio delay -/+, statistics... -- with MPC-HC's OSD message ("Subtitle delay: 200 ms", "Audio:
  English..."); Default puts back the mapping below. See [Controls](#controls).
- **Debug logs** in View > Options > Miscellaneous (off by default, as before; `debug_logs` in `mpc-hc.ini`), as the
  emulator ports have it: turned on or off at once, no restart (the first time in a run it starts a new `boot.log`,
  the one before kept as `boot.prev.log`).
- Options > Subtitles' **Delay interval** is now the step of the subtitle delay (Play > Subtitle Track and the keys;
  100 ms by default), as in MPC-HC; the delay itself is in "Current delay" beside it.

**1.2.3:**
- **Subtitles**: a character the chosen font hasn't got (Japanese, Chinese, Korean, symbols) comes from any loaded
  font that has it: the app's own, the MKV's attachments, or `/data/mpcps5/fonts` (a small patch to libass, which
  otherwise needs a system font service the console doesn't have). Put a font with the scripts you need in that
  folder (for example a Noto Sans CJK or IPAGothic file).
- **The window when nothing happens** (no file, paused or stopped, no dialog, menu, OSD or pointer, nothing pressed
  for 2 s) is drawn twice a second instead of at every refresh; any input, a picture or a playing file brings the
  full rate back at once.

**1.2.2:** fixes from a third review, and **ASS/SSA subtitles drawn by libass** as they are authored (positions,
styles, fonts, colours, outlines, rotation, karaoke and other effects; the MKV's attached fonts), see
[Subtitles](#subtitles):
- **Updates**:
  - nothing is installed while an earlier update isn't put back;
  - `update.journal` is written whole and must read whole (a header, the files, `end`), else it is left alone and
    the app asks for the payload;
  - each update keeps its old copies as `<name>.old.<transaction>`, with each old file's SHA-256 in the journal (a
    file already put back is recognised);
  - the folders are synced and a sync that fails puts the old version back;
  - the payload sent over an unfinished update repairs the app and clears what it left.
- **Signed releases (Ed25519)**: a build made with a release key (`keys/release-ed25519.pub`, see
  [Updates](#updates)) installs only a zip that comes with a valid `.sig` from that key, on top of GitHub's SHA-256.
- **Network passwords**: `mpc-hc.ini` and `credentials.ini` carry a generation number; a changed password is
  written as `credentials.ini.new` first and only replaces the old one once the new `mpc-hc.ini` is in place, so a
  failed or cut-off save never loses the old password. `mpc-hc.ini` is synced to the disk before it replaces the old
  one. When two saved addresses disagree, the network location's password wins, then the newest Recent File's.
- **The PS5's video decoder**: each `frame_format` number not yet confirmed on a console is logged with what was
  read from it (Sony's numbers aren't public; see the README's status).
- **Surround**: an 8-channel port the console refuses is asked for again (at most every 10 seconds) instead of only
  after a restart of the sound.

**1.2.1:** fixes from a second review:
- **Updates**: when an old file can't be put back after a failed install, the error says so, `update.journal` keeps
  that file and the app tries again at its next start (telling you, if it still can't, to send the payload again);
  the journal goes only once everything is back. Every folder touched (`sce_sys` too) is synced to the disk.
- **Network passwords**: `credentials.ini` is written first and checked (write, flush, sync, rename); if that fails
  `mpc-hc.ini` isn't replaced, so a password is never lost. It is only rewritten when its passwords change.
- **The PS5's video decoder**: the pictures must keep the first picture's layout and format number, and an 8-bit
  stream must come as 8-bit samples (a 10-bit one as 16-bit); anything else hands the video to FFmpeg.
- The HDR workers are stopped and joined when the app closes; the 8-channel audio port is asked for again after
  the sound is restarted.

**1.2:** fixes from a code review, nothing new to learn:
- **Audio boost** (up to +300%): a loud passage now clips at the 16-bit limits instead of wrapping around to the
  other sign (a loud crackle); the 8-channel output's handle is handed to the sound thread safely.
- **HDR tone mapping**: the five worker threads are made once and kept, instead of five new threads for every
  picture (up to 300 thread starts a second at 60 fps).
- **The PS5's video decoder**: each picture's layout and size are checked against the buffer the player gave the
  decoder before it is read; anything unexpected hands the video to FFmpeg (and `boot.log` says what came out).
- **Network passwords** are no longer kept in `mpc-hc.ini`: they go to `credentials.ini` (see
  [Settings and files](#settings-and-files)), an older `mpc-hc.ini` has them moved out at the first start, and a
  password in an address shows as `***` in every log line.
- **Updates**: only over HTTPS with the certificate checked, and only when GitHub gives the download's SHA-256; a
  file that can't be put in place puts the old version back, and an install cut off half way (the console turned
  off) is put back when the app next starts. See [Updates](#updates).

**1.1.1:** the interface in five languages -- English (the default), Spanish, Portuguese (Brazil), French and
German -- picked in **View > Options > Player > Language** (kept in `mpc-hc.ini`). Debug logs are now off by
default: `debug_logs=1` in `mpc-hc.ini` turns them on.

## Contents

- [Install](#install)
- [If the app doesn't open](#if-the-app-doesnt-open)
- [The window](#the-window)
- [Controls](#controls)
- [Opening media](#opening-media)
- [Discs](#discs)
- [Subtitles](#subtitles)
- [Audio](#audio)
- [Hardware decoding, HDR and surround](#hardware-decoding-hdr-and-surround)
- [What plays, and the limits](#what-plays-and-the-limits)
- [Updates](#updates)
- [Settings and files](#settings-and-files)
- [Building](#building)
- [Credits and licences](#credits-and-licences)

## Install

1. Send `MediaPlayerClassicPS5-v1.6.elf` to the console's payload loader (port 9021, as with the other ports:
   the PS5 Payload Manager, or `nc <ps5-ip> 9021 < MediaPlayerClassicPS5-v1.6.elf`).
2. It installs the app (`/data/homebrew/PPSA99015`, with its icon -- or, 1.5, updates the folder ShadowMount+
   already runs it from, see [Updates](#updates)) and a notification says so. Open
   **Media Player Classic PS5** from the home screen.
3. The payload keeps running as the helper that lets the app read `/data` and USB drives. After a reboot the
   app starts the helper itself (through the ELF loader); if it can't, it says so: send the payload again.

Title ID `PPSA99015`, data folder `/data/mpcps5`. Nothing of the emulator ports (Snes9x, Genesis Plus GX,
FBNeo, Mesen2, NES FCEUmm) is touched.

## If the app doesn't open

1.5 doesn't open on the console (#3: "Error in game PPSA99015: signal: 12 (SIGSYS)"); 1.5.1 fixes that. To get a
working app:
- **Send the newest payload** (`MediaPlayerClassicPS5-v1.6.elf`) and put it in your autoload instead of 1.5's. It is
  newer than the installed 1.5, so it writes itself over it -- into the folder ShadowMount+ runs the app from (found
  as described in [Updates](#updates)); then close the app if it is open and open it again. A 1.4 app updates to the newest
  from **Help > Check for updates** as well (1.4's updater writes `/data/homebrew/PPSA99015`: if ShadowMount+ runs
  your copy from another folder, send the payload instead).
- **Going back to an older version** (1.4, say): a payload never writes itself over a newer version ("a newer version
  is installed ... left it as it is"), so first move or delete the app's folder (`/data/homebrew/PPSA99015`, or the
  one ShadowMount+ runs it from), then send the older payload: it installs afresh. If the app was in an image, put the
  older version's folder in the image instead.
- **What Sulfurico-One64 did with ShadowMount+** (it works for any version): move the app's folder out of the place
  ShadowMount+ scans, uninstall the app from the home screen, let ShadowMount+ run again (from the Payload Manager)
  so it forgets it, then put the folder of the version you want back (from that version's release zip, or with its
  payload) and run ShadowMount+ again: it registers the app from that folder.
- If it still doesn't open, please report it with the console's error and, if there is one,
  `/data/mpcps5/logs/boot.log` and `/data/mpcps5/logs/installer.log`.
- **The screen shows only the logo (#11):** the app is open with its menu and bars hidden. Press **OPTIONS**: the
  menu opens in the middle; choose **View > Presets... > Normal**. **Circle** leaves full screen. 1.7.1 always
  starts in the window and says "OPTIONS: the menu" when the menu bar is hidden. A start that doesn't reach the
  screen at all makes the next start write `boot.log` (even with Debug logs off): please send it.

## The window

MPC-HC 1.7.13 maximized on Windows 10, at 150 % scale (Options > Miscellaneous changes it: 100-200 %):

- **Title bar** -- the file's name and "Media Player Classic Home Cinema"; the restore button toggles full
  screen, the close button exits.
- **Menu bar** -- File, View, Play, Navigate, Favorites, Help, with MPC-HC's items (mpc-hc.rc's own menus).
  What a console can't do (DVD menus, Direct3D options, shut down...) stays there, greyed, as MPC-HC greys
  what doesn't apply.
- **The video** -- MPC-HC's logo while nothing plays, the cover of a music file, the OSD in the corner
  (MPC-HC's colours and font size).
- **Seek bar, toolbar, volume, status bar** -- ported from MPC-HC's painting code (CPlayerSeekBar,
  CPlayerToolBar with toolbar.svg, CVolumeCtrl, CPlayerStatusBar): chapters marked on the seek bar, the time
  under the pointer in a tooltip, the stereo/mono picture in the status bar.
- **View > Information / Statistics / Playlist** -- the information bar, the statistics (frame rate, dropped
  frames, decode and scale times, buffers), the playlist docked at the bottom (the file playing in red).
- **Dialogs** -- Open, Go To, Properties (Details, MediaInfo), Options (Player, Keys, Playback, Output, Fullscreen,
  Subtitles, Default Style, Audio Switcher, Miscellaneous), About, Add Favorite, Organize Favorites, and the
  Windows "Open" dialog behind every Browse... button.
- **Full screen** (Triangle, the title bar's restore button) -- the picture alone. The app always starts in its
  window (1.7.1, as MPC-HC); Options > Fullscreen > **Launch files in fullscreen** opens each film in full screen. With Options > Fullscreen > **Hide
  controls in fullscreen** (on by default) the seek bar, toolbar and status bar show over it **when the pointer moves**
  (the default), or (1.5.3) **when the pointer is over them** -- at the bottom, where they appear: they hide a second
  after it leaves, and a pointer moving in a dialog over the picture leaves them hidden. Dragging the seek bar or the
  volume, or nothing open, shows them either way.

| | |
|---|---|
| ![Playing, with subtitles](docs/screenshots/playing.png) | ![The Open dialog](docs/screenshots/browse.png) |
| ![Options](docs/screenshots/options.png) | ![The on-screen keyboard](docs/screenshots/keyboard.png) |

*Screenshots from the host build (the same code on Linux) playing a generated test pattern.*

## Controls

The DualSense is MPC-HC's mouse and keyboard. Move the **left stick** -- or a finger on the **touchpad** (1.5) --
and the pointer appears: then **Cross** (or pressing the touchpad) clicks and **Square** (or pressing the touchpad
with two fingers) right-clicks (the context menu), as with a mouse -- unless Options > Player > Keys gives Square
another action, which it then does with the pointer too while the touchpad is the pointer (1.5.3); it hides after 3 seconds still (then pressing
the touchpad only shows it again, so a click never lands where it was hidden). Holding Cross
(or the touchpad pressed) on a window's title bar drags the window (1.5). In a menu or a dialog, the D-pad, L1 / R1,
L2 / R2 and Triangle hide the pointer at once (in the playlist, Up / Down), so Cross acts on what is highlighted; with
the pointer outside the file browser, Cross opens what is highlighted in its list (1.7.2, #13). Without the pointer
the buttons are keys:

| Button | In the window (by default: Options > Player > Keys) | In a menu / dialog |
|---|---|---|
| Cross | Play / Pause (click, with the pointer) | Activate / OK (on an edit box: the keyboard) |
| Circle | Leave full screen | Cancel / close |
| Triangle | Full screen on/off | (file browser: up one folder) |
| Square | The context menu (right-click, with the pointer; given another action: that, also with the pointer while the touchpad is the pointer) | -- |
| Options | The menu bar (File...), as Alt (given another action: held half a second) | OK |
| D-pad Left / Right | Jump back / forward 5 s | Move between controls, change a value |
| D-pad Up / Down | Volume up / down | Move between controls, lists |
| L2 / R2 (+ Left/Right: 20 s / 1 s) | Jump back / forward 20 s | Page up / down in lists |
| L1 / R1 | Previous / next chapter, then file | Previous / next control |
| L3 | Go To... | -- |
| R3 | Mute (R3 + Square: renderer statistics) | -- |
| Right stick up / down | Volume (the mouse wheel) | Scroll lists |
| Right stick left / right | Jump back / forward 1 s | -- |
| Touchpad | The pointer (press: click; two fingers: right-click) | The pointer |

That is the default mapping. **View > Options > Player > Keys** (MPC-HC's Keys page, for the controller) changes
what each button does in the window -- the face buttons, the D-pad, L1/R1, L2/R2, L3/R3, **Options** and the
**right stick's up, down, left and right** (1.5): choose a button, Cross, and pick its action -- Play/Pause, Stop,
jump back / forward 5 s, 20 s or 1 s, previous / next chapter or file, volume up / down, mute, full screen on/off,
leave full screen, Go To..., the context menu, the menu bar, subtitle delay - / + (by Options > Subtitles' Delay
interval), next subtitle track (after the last one: off), next audio track, audio delay - / + (10 ms), display
statistics, and (1.5) **faster / slower / normal speed** (MPC-HC's Increase / Decrease / Reset Rate: twice / half as
fast, from 0.125x to 8x, the sound keeping its pitch; paused or stopped it plays, under 0.125x it pauses, as
MPC-HC), frame step, Open File...,
playlist on/off, next aspect ratio, **Options...** (at the page it was left on) or **Options at a page** (Player,
Keys, Playback, Output, Fullscreen, Subtitles, Default Style, Audio Switcher, Miscellaneous), or nothing. The
touchpad as the pointer is turned off and on on the same page. **Default** puts the table above back; the choice is kept in `mpc-hc.ini` (`[Keys]`). The menus show the
button doing each command, and each action shows MPC-HC's OSD message. For example L2 / R2 as subtitle delay - / +
instead of the 20 s jumps, or L2 / R2 as slower / faster. **Options** given another action does it when let go,
and still opens the menu bar when **held half a second**, so the menus (and Options > Player > Keys' Default) are
always reachable; the pointer can click the menu bar too, and Square's context menu (MPC-HC's) has File, View, Navigate and Options...
**Square** given another action does it with the pointer showing too (1.5.3; up to 1.5.2 it was the right-click whenever
the pointer showed): the window's right-click is then the touchpad pressed with two fingers, and the context menu's
commands are in the menu bar. With the touchpad as the pointer turned off, Square stays the right-click while the
pointer shows (the only one left: the playlist's Remove / Clear menu needs it). What stays fixed: the pointer's Cross
and touchpad clicks (Square's too, while it keeps its default action), and the buttons in menus, dialogs and the
keyboard. The combinations work while their buttons keep their
default actions: L2 or R2 held with Left / Right jumps 20 s / 1 s, R3 held with Square shows the statistics; an L2,
R2 or R3 given another action does that action instead. Held down, Cross, the D-pad, L1/R1, L2/R2 and the right
stick (its four directions) repeat their action when it is a jump, the volume, a chapter, a delay or a frame step (L2/R2 with their default 20 s jumps
don't repeat, as before; as subtitle delay - / + they do); Circle, Triangle, Square, L3 and R3 never repeat. A jump
held down (1.5.3) goes by keyframes, one picture at a time, so the picture follows while the time counts the jumps; let
go, playback goes on exactly where they added up to. Dragging the seek bar goes one keyframe at a time too, exact
where it is let go. An exact seek (1.6 test8) holds the time and the sound until the target's picture is decoded,
then both start from it together, as mpv and VLC do; keyframe seeks start at once, as before. The hold is short:
after 3 s (keyframes far apart, a slow decoder or source) playback starts where the decoder has got to -- the latest
picture decoded before the target when it is within a second of it, with the sound from its time (a little early,
never late), or else the sound at the target while the picture catches up; at once when no picture can come (the
video track ended before the target). A pause stops its timer.

The menus work as Windows' keyboard menus: Up/Down choose, Right opens a submenu (or the next menu bar menu),
Left goes back, Cross runs the command. The playlist, when it has the focus (a click on it): Up/Down, Cross
plays, Circle gives the focus back.

### The on-screen keyboard

Every edit box (the Open dialog's address, Go To, a network password...) opens Windows' On-Screen Keyboard:
Cross types the key under the highlight, **Square** is backspace, **Triangle** a space, **L2/R2** shift,
**Options** is Done, Circle cancels. The top row types `http://`, `https://`, `smb://`, `www.`, `.com`,
`.br`, `/` and `:` in one press.

## Opening media

- **File > Quick Open File...** -- the "Open" dialog: the navigation pane (This PS5, Media, Internal storage,
  each USB drive, each disc drive, Network), the folder, File name, the types (Media files / All files), Open.
- **File > Open File...** -- MPC-HC's Open dialog: an address (a file or a URL; Recent Files in the list),
  Browse..., "Add to playlist without opening".
- **File > Open Directory...** -- every media file of a folder as the playlist.
- **File > Open Disc** -- a disc drive's DVD-Video or Blu-ray (its main title), or a data disc's files in the Open
  dialog; **File > Open DVD/BD...** -- a disc drive, or a folder with a `VIDEO_TS` or `BDMV` in it. See [Discs](#discs).
- **File > Recent Files**, **Favorites** (Add to Favorites remembers the position).

Where:

- **USB drives** (`/mnt/usb0`..`/mnt/usb7`, exFAT or FAT32) and extended storage (`/mnt/ext0`, `/mnt/ext1`).
- **The console's storage**: `/data/mpcps5/media` (copy files there over FTP), or anywhere in `/data`.
- **Network shares (SMB 2/3)**: in the Open dialog, *Network > Add a network location...*: the PC's name or IP
  address, the share (optional: without it the server's shares are listed), user and password (empty: guest),
  a name. The location stays in the navigation pane. Addresses can also be typed:
  `smb://user:password@192.168.0.10/Videos/Movie.mkv` (once a password is kept, `smb://user@192.168.0.10/...`
  uses the saved password automatically). Windows 10/11 needs the share's user and password
  (guest access is off by default there); a NAS or Samba share may allow guest. A share is read in the background
  (1.7.1): the Open dialog says "Reading the network folder..." and Cancel gives it up; a share that stops answering
  doesn't hold the app.
- **The Internet**: `http://` and `https://` (certificates checked against Mozilla's list), HLS (`.m3u8`),
  `rtmp://`, `rtsp://`, `udp://`. Type the address in File > Open File.
- **Playlists**: `.m3u`, `.m3u8`, `.pls`. Relative paths are next to the list, with `/` or `\` between folders
  (a list made on Windows).
- **Discs** in the PS5's own drive or a USB drive: see [Discs](#discs).

**Remember File position** is on (Options > Player): a file opens again where it was left (not near its start
or its end). The position is written to `mpc-hc.ini` each minute while a film plays and on Pause (1.7.1), so closing
the app from the home screen keeps it (as of the last minute or the last Pause). **Stop** goes back to the start, as in MPC-HC, and the place it was stopped at is the one remembered
(1.6.4), written to `mpc-hc.ini` at once: until the file plays again or another place is chosen. **After
Playback** (Play menu): do nothing, play the next file in the folder, or exit. Navigate > Previous/Next goes by
chapter, then by playlist item, then to the neighbouring file in the folder.

## Discs

**1.4**, for MachoMan1988 ([#2](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/2)). The console's own
disc drive (`/dev/cd0`) and a USB drive (`/dev/cd1`...) are read sector by sector, as **5S2CD** reads PS2 discs from them (FreeBSD's cd(4), payload-tested by 5S2CD on firmware
13.00). Reading needs what the rest of the app needs: the payload sent (the HEN running), which lets the app out of
its sandbox. A disc put in or taken out while the app runs is seen within a few seconds (the Open dialog follows).

![The Open dialog with a DVD-Video in the console's drive, a data disc and an empty USB drive](docs/screenshots/discs.png)

**What plays:**

- **Data discs** -- a CD-ROM (through a USB drive), DVD±R/RW, BD-R/RE with files on them, as UDF (libudfread reads
  up to 2.60, what Blu-ray burners write; the tests use 1.02) or ISO 9660 with Joliet's long names: in the Open
  dialog's navigation pane as *Disc drive (name)* / *USB disc drive (name)*; files open and seek like files on a USB
  drive (read from the disc as they play, nothing copied first); File > Open Disc on a data disc opens the dialog
  there.
- **DVD-Video, unencrypted** (home-made DVDs, discs burned from a `VIDEO_TS` folder, as UDF or, from some burning
  programs, ISO 9660 only -- the tests play both): **File > Open Disc > the
  drive**, *Play the DVD-Video* at the disc's top in the Open dialog, or `VIDEO_TS.IFO`, plays the **main title** (the
  longest) with its **chapters** (Navigate > Chapters, Previous/Next, R1/L1) and its **audio and subtitle tracks**
  (Play > Audio Track / Subtitle Track, with their languages). **Navigate > Titles** plays another title. Through
  FFmpeg's DVD-Video demuxer (libdvdnav, libdvdread).
- **Blu-ray, unencrypted** (BDMV structures without AACS: BD-R/RE authored at home): the same -- the main title
  (libbluray's choice), its chapters, its tracks (languages from the playlist), Navigate > Titles. Through libbluray;
  the title's stream goes to FFmpeg.
- A `VIDEO_TS` or `BDMV` **folder** on a USB drive or the console's storage plays the same way: File > Open
  DVD/BD..., or `VIDEO_TS.IFO` / `index.bdmv` in the Open dialog.

**What doesn't:**

- **Encrypted discs** -- commercial DVD films (CSS) and Blu-ray films (AACS, BD+): there is **no decryption of any
  kind** in this app (no libdvdcss, libaacs, libbdplus, keys; the libraries are built so they can't load one either).
  Such a disc is recognised -- a DVD by the drive's copyright information or packs marked scrambled, a Blu-ray by
  its AACS / BD+ files -- and refused with a message. **On a PS5 with a disc drive, the console's own player plays
  them.** A DVD whose films' sectors don't read at all is not called encrypted on that alone: it gets *This disc
  can't be read: it is scratched or damaged, or it is an encrypted film.* (a drive that won't read a film without the
  authentication this app never does looks the same as a scratched disc; only a PS5 with a commercial disc can tell
  which message such a disc gets).
- **Disc menus** (1.4): the main title plays; Navigate > Titles picks another. The menu commands stay greyed.
- **Audio CDs**: FreeBSD's cd(4) can't read audio tracks (5S2CD found the same); such a disc shows as unreadable.
- **CDs in the PS5's own drive**: it doesn't read CDs at all (5S2CD); a USB drive does.
- **Blu-ray through a drive hasn't been tried anywhere** (5S2CD reads DVDs and CDs): only a PS5 with a Blu-ray drive
  can confirm it. Neither part of this has been run on a PS5 yet -- the tests use disc images in stand-in drives.
- A Blu-ray title made of several clips (seamless branching) may show odd times when seeking: the tests' title is one
  clip. No BD-J (Java) menus, no 3D; Ultra HD Blu-ray films are always encrypted (AACS 2).
- The drive name is a guess from its number, as 5S2CD's: `cd0` "Disc drive" (the console's own), `cd1` and up "USB disc
  drive".

`boot.log` (Debug logs on) says what each disc was found to be (`[disc] cd0: "NAME", UDF, ...: DVD-Video`).

## Subtitles

- Embedded tracks (SRT, ASS/SSA, WebVTT, PGS from Blu-ray, VobSub from DVD, DVB) and files next to the video
  with the same name (`.srt`, `.ass`, `.ssa`, `.vtt`, `.sub`, `Movie.pt-BR.srt`...; 1.5.2: Blu-ray `.sup`, and VobSub
  `.idx` + `.sub` from the console's own storage) are loaded at once; an external file wins, as in MPC-HC.
  File > Subtitles > Load Subtitles... adds another.
- Text files may be UTF-8, UTF-16 or ANSI: ANSI is read as **Windows-1252**, as MPC-HC reads it on a Western
  Windows (accents in Portuguese, Spanish, French... come out right).
- **ASS/SSA** (embedded in MKV, or `.ass`/`.ssa` files) is drawn by **libass**, as authored -- the way MPC-HC's
  own renderer draws it: positions (`\pos`, `\an`, margins), the script's styles, fonts and sizes, colours,
  borders and shadows, rotation, karaoke and the other timed effects, several lines at once, the script's
  PlayResX/Y scaled to the picture as shown (zoom, pan and the aspect ratio included). Fonts: the MKV's
  attached fonts, then the fonts in `/data/mpcps5/fonts`, then the app's own (Selawik, Selawik Bold, Roboto);
  a font the script names and nobody has is drawn in Selawik, and a character the font in use hasn't got comes
  from any of those fonts that has it (the closest in weight and slant; there is no system font lookup on the
  console, so the port patches libass to look through the fonts it has).
- Play > Subtitle Track: the tracks, on/off, the delay (+/- Options > Subtitles' Delay interval, 100 ms by default;
  ASS/SSA too). Options > Subtitles > **Default Style**, for the other formats (SRT, WebVTT, MicroDVD...; ASS/SSA
  keeps its own styles): the **font** (Selawik, Roboto or any font in `/data/mpcps5/fonts`, by its name), size, bold,
  the **text and outline colours**, the outline's width or an **opaque box** behind the lines (in the outline colour,
  its opacity from 10 to 100 %), the **shadow**, the bottom margin, relative to the video or the window, with a
  preview. A font saved in the settings that is no longer in the folder is drawn as Selawik (the log says so).
- Those other text formats get MPC-HC's default style unless it is changed: bold white text with a black outline and
  shadow, sized to the picture, with line breaks, italics (slanted) and top alignment. Bold in a font from the folder
  uses the family's bold file when there is one (`Arial.ttf` + `Arial Bold.ttf`), else a synthetic bold. PGS, VobSub and DVB pictures are scaled
  with the video.
- Chinese, Japanese, Korean and other scripts: put a font (`.ttf`/`.otf`/`.ttc`, for example Noto Sans CJK) in
  `/data/mpcps5/fonts`: the Default Style reads the folder when Options opens (choose it there, or it fills in the
  characters the chosen font lacks); ASS/SSA reads it when the player starts. Selawik and Roboto cover Latin, Greek
  and Cyrillic (for ASS/SSA any of them fills in what the script's font lacks).

## Audio

- **Play > Audio Track**: the tracks (language and format), as MPC-HC's menu, the stream marked default first; and
  the audio delay (+/- 10 ms) there too. **Options > Audio Switcher**: **Normalize** (below), the boost and the
  **audio time shift** (the delay, in ms).
- From the controller: give buttons **Next audio track** and **Audio delay - / +** in Options > Player > Keys (the
  OSD says "Audio: English [eng] (AAC...)" or "Audio delay: 20 ms").
- Stereo by default: 5.1 and 7.1 are mixed down (libswresample's matrix, centre and surrounds at -3 dB). With
  Options > Output > Audio Renderer on **surround**, they go to the console's 8-channel output instead (see
  below). No bitstream (passthrough) of Dolby/DTS to an AV receiver: they are decoded to PCM.
- Volume: MPC-HC's slider and curve; Options > Audio Switcher: boost (up to +300 %) and the time shift.
- **Normalize** (Options > Audio Switcher, off by default), MPC-HC's normalizer (its audio switcher's code, 1.7.13):
  the sound is taken in the blocks the decoder gives (a few tens of ms) and one gain is used for all channels
  (stereo or the 8-channel output). The gain starts at **Max amplification** (100-1000 %, 400 % by default); when a
  block's loudest sample would go past full scale, the gain drops at once, for that block already, to what puts it
  exactly at full scale -- so nothing clips, and there is no look-ahead (no added delay, A/V sync as before). With
  **Regain volume** (on by default) the gain rises again by 6 % per second while the sound stays below 75 % of full
  scale; without it the gain only goes down. It starts again at the max for each file, seek, track or format change,
  and is in effect from a file's first block. It is applied as the sound is queued for the console, so a change made
  while a file plays is heard after what is already queued (up to ~340 ms). **Boost** and the volume come after it,
  as one gain applied as the sound leaves (the volume curve x the boost, at most 4x), with the result held at the
  16-bit limits: with a boost on normalized sound the loudest parts clip. (MPC-HC differs slightly: its audio switcher
  clips normalized x boost first, then its renderer applies the volume.)
- Playback rate (Play > Increase/Decrease Rate, 0.125x-8x) keeps the pitch (FFmpeg's atempo).

## Hardware decoding, HDR and surround

All three are in **Options > Output**, on by default except surround.

![Options > Output](docs/screenshots/output.png)

**Hardware decoding.** H.264 (8-bit 4:2:0), HEVC (Main and Main 10) and, from 1.6, VP9 (profile 0 and 2: 8 and
10-bit 4:2:0), up to 3840x2176, go to the PS5's own video decoder (libSceVideodec2) instead of the CPU, so 4K HEVC 10-bit films play in real time. This follows VLC
for PS5's `ps5vdec` module, which found on the console how to drive it: the library (sysmodule 207) and the
decoder's compute queue are made when the app starts, before it leaves its sandbox (after that both are
refused); the packets go in as Annex B with the parameter sets in front; after a seek decoding goes on from the
next keyframe (HEVC's RASL pictures left out); Dolby Vision's own layers are dropped, so a Dolby Vision film
plays as its HDR10 base layer. VP9 (1.6, from what VLC for PS5's console runs found): its own compute queue, made at
the start too; the blocks go in as they are, one picture out of each (a block that shows no frame gives one that is
dropped); the decoder made again for the profile the first frame has; a frame it refuses sends the video to FFmpeg at
once. The start's log says in one line whether the console decoder is on, and why not (`[hwdec] console decoder:`);
its functions are ordinary imports, each checked before use (test2's weak import of sceSysmoduleLoadModule was left
unbound on a console, and the build now refuses a weak one), and `[imports]` lists, per system module, how many of the
eboot's imports the console bound. Everything else -- AV1, MPEG-2, VC-1, H.264 High 10 / 4:2:2, interlaced
video (deinterlaced with bwdif) -- stays with FFmpeg, and so does a video the decoder refuses or keeps failing
on (from the next keyframe, without stopping). View > Statistics says which decoder is working ("Decoder:
PS5 video decoder (hardware)" or "FFmpeg (software)"); `boot.log` has the details (`[hwdec]`).

**HDR.** On a compatible display the local GPU/HDR build switches VideoOut to 10-bit HDR10 (PQ/BT.2020) while HDR video is visible. PQ is preserved; HLG is converted to PQ. Menus and subtitles are converted from SDR to a 203-nit graphics white. HDR output is optional in Options > Output (takes effect next start). A refused or unconfirmed HDR output keeps SDR tone mapping. Native HDR10 HDMI output remains unverified on an HDR10-capable TV. The SDR-TV test refused HDR and retained SDR tone mapping; host Vulkan tests do not establish HDR display compatibility.

**The GPU renderer (1.6).** Options > Output > GPU renderer (the default) draws the video with Vulkan: Mesa's RADV
driver is built into the app (as PS5-ECAM and VLC for PS5 do). The decoder's pictures go to the GPU as they are: the
console decoder's are read where it wrote them (its picture buffers are imported, no CPU copy; it gets 16 of them for
4K, 4 always its own), FFmpeg's are copied once into one of three staging buffers. One shader samples and scales the
planes (Resizer: Bilinear, or Bicubic -- both widen their filter when the picture is made smaller), converts them with
the stream's matrix (BT.601 / 709 / 2020) and range, tone maps HDR as above, and draws straight into the TV's
resolution; the window is drawn on the CPU as before and laid over it, transparent where the picture shows. The app
uses the software renderer instead, and logs why, when the GPU can't be set up, after one interrupted GPU start (recovery is persisted before entering the driver, and retained until Options > Output > Retry GPU next start). A deliberate driver compatibility revision permits one new attempt; ordinary recompilation does not reset recovery. The diagnostic four-variant restart loop is no longer automatic. The software renderer is also used for a picture format the shader doesn't read (rgb24, yuyv422, paletted...: that picture),
for a picture whose GPU images can't be made (that picture), and after three failed frames in a row (the scan-out
buffers are then set up without stopping the window). A start that died importing the decoder's buffers or at its
first picture read in place makes the next start copy them (`logs/gpu-inplace-starting`, written before the import,
removed once the GPU has finished the frame that read the first one, or at an orderly exit).
The console decoder lends a picture in place only while it keeps the most buffers it has held, one for its next
picture and two more; the others are copied once, into the same two planes, so the GPU's images are made once per film
(on the host stand-in, of 150 4K pictures: 147 in place when it holds 3 buffers, 132 with 6, 75 with 10). While paused
and at a stream's end the pictures are copied; a wait for a free buffer gives way to a seek or the app's exit (and
doesn't time out while paused); at the exit, and when the GPU is lost, every import is released before the GPU shuts
down. Its pictures now carry the
film's HDR10 metadata (from the container, else from the stream's SEI), so a 4000-nit master is tone mapped from 4000
nits as FFmpeg's pictures are; chroma is placed where the stream sites it (MPEG-2 / H.264 / HEVC: left), on both
renderers. On the console the GPU's swapchain shows a picture one refresh later than 1.5.4's direct flip, so the clock
picks pictures one refresh ahead (scaled with the playback speed; none once the CPU flips again after a GPU loss) to
keep sound and picture together (to be confirmed on a console). `boot.log` has
`[gpu]` lines (the device, the output size, the self-test at start) and, with debug logs on, `[pacing]` lines: how
many screen refreshes each picture stayed on (a 24 fps film on 60 Hz: 2 and 3 in turn).

### Shaders (1.7)

**View > Options > Output > Shaders**, suggested by Cris Valente: a chain of GPU compute passes for the video only
(never the window, the menus or the subtitles), with the GPU renderer. **Play > Shaders** switches between the
presets at once and **Shader Options...** opens the page.

| Preset | Debanding, deblocking | Motion smoothing | Scaler | Sharpening |
|---|---|---|---|---|
| Off (default) | -- | -- | 1.6's single pass | -- |
| Performance | -- | -- | FSR 1 | 75 % |
| Quality | on | -- | FSR 1 | 88 % |
| Experimental | on | on | FSR 1 | 88 % |
| Custom | as set, with a strength | as set, with the scene cut | FSR 1, Lanczos, bicubic or bilinear | as set |

- **FSR 1** is AMD FidelityFX Super Resolution 1.0 (EASU, then RCAS sharpening; MIT, vendored unchanged). It
  enlarges; a picture made smaller is scaled bicubic.
- **Debanding** follows libplacebo's and f3kdb's approach; **deblocking** softens 8×8 block edges with H.264's rule
  and keeps pixels by strong edges within their neighbours' range.
- **Motion smoothing** (experimental) computes each pair of pictures' optical flow both ways and shows the picture at
  the display's time between them, while playing films of 24, 25 or 30 pictures a second (not 48 or more). A cut is
  never blended, and where the motion is too large for the flow the nearer picture is shown, never a double image.
- **Colour controls:** brightness, contrast and saturation, with any preset but Off.
- **View > Statistics** shows each pass's GPU time per frame (its **Shaders** line); the statistics over the video
  (R3 + Square) show their sum. Half-precision arithmetic is used where the GPU has it (not on GPU start variants 2
  and 4, which only a start record kept by an earlier version selects).
- HDR10 and HLG go through the passes in their own signal; tone mapping or the HDR10 output comes after.
- Settings: `PostPreset` and the other `Post*` keys of `mpc-hc.ini`
  ([design notes](docs/POST-PROCESSING.md)).

**Surround.** With Audio Renderer on surround, 5.1 and 7.1 tracks go to the console's 8-channel output
(L R C LFE Ls Rs Lb Rb); the console mixes it down itself for a stereo TV. 5.1 fills the first six, 7.1's side
channels go to Ls/Rs and its back channels to Lb/Rb. Stereo tracks stay on the stereo output.

## What plays, and the limits

Every format FFmpeg 7.1.5 decodes: MKV, MP4/MOV, AVI, TS/M2TS, WebM, FLV, OGG, MPEG-PS, WMV/ASF...; H.264,
HEVC (8 and 10 bit), AV1 (dav1d), VP9, VP8, MPEG-2, MPEG-4 ASP (DivX/Xvid), VC-1, ...; AAC, AC-3, E-AC-3,
DTS, TrueHD, FLAC, Opus, Vorbis, MP3, PCM, ...; interlaced video is deinterlaced (bwdif).

Honest limits:

- **The console decoder has been observed working with H.264 and 4K HEVC Main10** on PS5 13.60 with kstuff. VP9 hardware playback remains unconfirmed in this test. Without hardware decoding -- other codecs, unsupported profiles, or Hardware decoding off -- decoding is done by the CPU
  (FFmpeg's frame threads, AVX2): 1080p plays at full speed, 4K HEVC 10-bit at high bit rates may drop frames
  (View > Statistics shows the decode and scale times; R3 + Square shows them over the video).
- **Native HDR10 output needs validation on the PS5.** The local build enables PQ/10-bit VideoOut on compatible displays and retains SDR tone mapping otherwise. Dolby Vision profile 5 without an HDR10 base is still unsupported.
- **Beyond 4K** the console's decoder doesn't go: an 8K film is decoded by the CPU (1.6 test12, the approach after VLC
  for PS5 by ZiZc3). Pictures of 4 MiB and more -- a 4K 10-bit one is 25 MiB, an 8K one 100 MiB -- are allocated in
  the console's direct memory (some 12 GiB, while the app's own heap is about 360 MiB), FFmpeg's decoder frames and the
  copies of the console decoder's pictures alike, so FFmpeg keeps its 8 frame threads at any size; fewer, or none with a
  short queue, only when even direct memory is short, and a refusal with the honest message (how many pictures a
  second the CPU would show) only when not even that fits. When the CPU can't keep up -- measured at the decoder:
  pictures that come out after their time -- FFmpeg decodes faster a step at a time (no loop filter and its fast flag,
  then no non-reference pictures, as VLC's "fast decoding"), and steps back to full quality after 6 calm windows of
  30 pictures; Options > Playback > Decoding chooses Auto (that), Fast (so from the start) or Full (never faster); Auto
  doesn't decode faster on a network source. 8K on a PS5 is expected around real time for 24/30 fps films at best (an
  estimate from the host's rate; not measured on a console) -- late pictures are dropped, never the sound.
  More than a second behind, with either decoder, the video goes on from the next queued keyframe once it
  is no more than 2 s past the clock (FFmpeg flushed, the console's decoder reset there as after a seek), long GOPs
  included. The demuxer never leaves packets out: when the sound holds less than a second (once a seek has settled),
  it reads on past the video queue's limit, up to 96 MiB but never into the heap FFmpeg's pictures need (what is
  free, measured then, less their estimate and 32 MiB), as VLC and mpv do. Pictures are dropped, never the sound,
  and the OSD says so.
- A raw `.yuv` file has no size or format inside: it opens only when its name says them (`clip_3840x2160_p010_24fps.yuv`);
  otherwise the message says to convert it (`.y4m` opens as it is).
- The output is 1920x1080 at 60 Hz: 24 fps films have the usual 3:2 cadence.
- Discs: unencrypted DVD-Video, Blu-ray and data discs only, no disc menus, no audio CDs (see [Discs](#discs)); no
  DRM (Netflix, Prime...), no Chromecast/DLNA server.
- The Save Image command writes PNGs to `/data/mpcps5/screenshots`; Save a Copy, thumbnails and subtitle
  downloads are greyed.

## Updates

**Help > Check for updates** (MPC-HC's menu item), as
[Porpoise](https://github.com/elripalda/Porpoise-Dolphin-Emulator-for-PS5) updates itself:

- It asks GitHub for this repository's newest release
  (`api.github.com/repos/MisterTemaki/MediaPlayerClassicPS5/releases/latest`). With a newer one it says so and asks
  "Download it and install it now?". Yes downloads the release's `MediaPlayerClassicPS5-v<version>-PPSA99015.zip`
  with the progress on the screen, installs it, then offers to restart into the new version.
- Once a day, when the app starts, it looks by itself (a notification, and the same question). Nothing is
  installed unless you answer Yes.
- The app does it with FFmpeg's HTTPS (the one the network streams use), always with the certificate checked
  against Mozilla's list (`/data/mpcps5/cacert.pem`, written by the app at start): without that list, or over plain
  HTTP, nothing is fetched. Installing needs the app unlocked by the payload (it writes the app's folder).
- The zip is checked before anything is written: its size and SHA-256 against what GitHub gives (a release
  without GitHub's SHA-256 isn't installed), then every file against the zip's own list
  (`PPSA99015/manifest.sha256`). Each file is written beside the old one; then, with `update.journal` listing them,
  each old file becomes `<name>.old` and the new one takes its place, `eboot.bin` and the manifest last. If a file
  can't be put in place, every old one is put back; if the install is cut off half way (the console turned off),
  the app puts the old version back when it next starts. A file that can't be put back stays in the journal and
  is tried again at the next start (the app says so; sending the payload again repairs everything). Then the `.old` files go, files the new version no longer
  has are removed, and the home screen's copy of the art is refreshed. Settings and media aren't touched.
- **Signed releases.** A build made with a release key (`keys/release-ed25519.pub`, 64 hex digits) installs only
  a zip that comes with `<zip name>.sig`, its Ed25519 signature (RFC 8032) made with that key's private half, on top
  of GitHub's SHA-256: a release served by GitHub but not signed by the project's key isn't installed. Without
  `keys/release-ed25519.pub` the build checks GitHub's SHA-256 only, and its log says so. To set it up, once, on the
  machine that makes the releases:
  ```
  tools/make_release_key.sh ~/.mpcps5/release-ed25519.pem   # the private key (keep it secret, out of the repo)
  git add keys/release-ed25519.pub                          # the public key the app is built with
  make dist RELEASE_SIGNING_KEY=~/.mpcps5/release-ed25519.pem   # signs the release zip: attach the .sig too
  ```
  Losing the private key means the builds with its public key can't update themselves any more (send the payload
  of a new build instead).
- **With ShadowMount+ (1.5).** ShadowMount+ registers the app by mounting its folder on `/system_ex/app/PPSA99015`
  (nullfs), and the console runs it from there. That folder is wherever ShadowMount+ found the app:
  `/data/homebrew/PPSA99015` (where the payload installs it), `/data/etaHEN/games/...`, a USB or extended drive's
  `homebrew` folder, a nested `PS5/<any>/PPSA99015`, a path in its `manual.lst`, or an image (`.ffpkg`, `.exfat`,
  `.ffpfs`) it mounted under `/mnt/shadowmnt`. Up to 1.4 the update (and the payload) always wrote
  `/data/homebrew/PPSA99015`, so when the app ran from another folder the new files landed where the console doesn't
  look, and Close & Restart started the old version again -- found by **Sulfurico-One64**
  ([#1](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues/1)). Now the app (and the payload) find the
  mount's source and update **that** folder, writing **through the mount** (`/system_ex/app/PPSA99015/...`, so the
  mounted view sees the new files at once; the folder itself if the mount won't take a file); `boot.log` says which
  (`[update] /system_ex/app/PPSA99015 is a nullfs mount of ...`). Nothing is written where the app isn't sure it is
  the copy the console runs: every folder written has a `sce_sys/param.json` naming PPSA99015; the mount's source is
  used only when its name is whole (the system cuts it at 87 characters) and its `eboot.bin` is the one the mount
  shows, otherwise the files go only through the mount; another layer on top of the mount (a backport's unionfs) is
  never written into -- the folder beneath is; and when the mount can't be read at all, nothing is written.
  **1.5.1:** the mount table is read by the helper payload (a title can't call `statfs` / `getfsstat`: #3); the app
  asks it (`boot.log`: `[update] (from the helper) ...`). With an older helper (1.4's, 1.5's) or none, the app goes by
  ShadowMount+'s link `/user/app/PPSA99015/mount.lnk`: that folder is updated directly only when its `param.json`
  names PPSA99015 and its `eboot.bin` is the one `/system_ex/app/PPSA99015` shows; an image's folder never; without a
  link, or with one to another folder, nothing is written and Check for updates says it can't tell.
  The helper's answer isn't taken on trust either: a folder it names is written only if its `param.json` names
  PPSA99015. And when the helper didn't answer the unlock at start (none, or a wedged one), the app doesn't ask it
  again then, so a start never waits twice; Check for updates asks it once more before offering an update, so a
  helper that answers by then is used.
- **No mount yet** (the payload autoloaded before ShadowMount+ has mounted the app): the folder ShadowMount+ last
  mounted is in its link `/user/app/PPSA99015/mount.lnk`; the payload updates that folder (if it names PPSA99015), so
  **no second copy** is made in `/data/homebrew`. If that folder isn't there (a drive not connected yet) nothing is
  written: send the payload again once it is. A folder in an image (under `/mnt/shadowmnt`, or `mount_img.lnk` beside
  the link) is never written; before ShadowMount+ has mounted the image the payload just says it is ready. With no
  mount and no link (or a link that isn't a full path), `/data/homebrew/PPSA99015` as before.
- **An image or a read-only folder** (an `.ffpkg` / `.exfat` image ShadowMount+ mounted, a read-only drive): the app
  can't write an update into it. Check for updates says so **before downloading anything**, and the payload leaves it
  alone too: when it holds the payload's version or a newer one the payload just says it is ready (or newer), so an
  autoloaded payload doesn't nag at every start; when the payload is newer its notification says it can't be written
  there (the helper still runs either way). Update the image or folder the way you made it, with
  the new version's folder from the release's zip.
- **The restart (1.5.4).** Up to 1.5.3 Restart was `sceSystemServiceLoadExec` of the eboot the console runs, which on
  a PS5 (13.60, #3) only ended the app: back to the home screen. Now Restart saves the position and the settings, asks
  the helper payload to open the app again, and the app ends the normal way. The helper answers at once, then waits for
  the app's process to be gone, looking every 0.2 s: gone means no longer running as PPSA99015 and not in the console's
  process list (a list it can't read decides nothing). If it still runs after **30 s**, nothing is opened (never two
  copies). Once it is gone the helper waits **8 s** more -- a title opened while its old copy is still closing fails
  (ps5upload measured `0x80940010`) -- and if no copy was opened meanwhile (the list is read again right before) it
  asks the system to open PPSA99015 for the user in front (`sceSystemServiceLaunchApp`, looked up at run time: the
  payload doesn't link the system's launch library). When it can't (the app didn't end, nobody signed in, the system
  refused), a notification in the app's language says to open it from the home screen. It needs a **1.5.4 helper**:
  the payload of 1.5.4 or newer -- **put the 1.5.4 ELF in your autoload** (an older ELF there runs an older helper).
  With an older helper, or none, Restart says, as 1.5.3 did, to close the app and open it again. **Updating to
  1.5.4** from 1.5.3 still uses 1.5.3's restart (it is the old app that restarts): close the app and open it again
  that once.
- **After the restart.** The next start compares the running version with the one installed: if it is still the old
  one, the app says what to do -- close the app completely (Options on its card on the home screen, Close Application)
  and open it again; if it is still old, run ShadowMount+ again from the Payload Manager (it mounts the app's folder
  again; up to 1.5.3 this said it "registers the app again", which it doesn't for an app already registered) or
  restart the PS5. Sulfurico-One64's way works too: close the app, uninstall it from the home screen, then run
  ShadowMount+ again from the Payload Manager -- it installs the app again from its folder, with the new version (if
  you listed the app in `/data/shadowmount/manual.lst`, add its line back first: ShadowMount+ removes the line of an app
  uninstalled from the home screen).
- **The version in App Information** (the home screen's information on the app) isn't changed by an update, and the app
  deliberately doesn't change it. It comes from the console's app databases: `/system_data/priv/mms/app.db`
  (`tbl_contentinfo`, its `AppInfoJson`) and `appinfo.db` (`tbl_appinfo`). An edit of one is put back after Rest Mode
  (TabShifter's wiki), the tools that edit them (TabShifter) back both up first, and a user corrupted the database
  editing it by hand (ShadowMount+ issue #17). ShadowMount+ only registers titles missing from `app.db`, so running it
  again doesn't refresh an installed one, and no system call is known to refresh an installed title's information; a
  reboot isn't known to either. It is cosmetic: Help > About says the version that runs. **To refresh it**, uninstall
  the app from the home screen and let ShadowMount+ add it again (run it from the Payload Manager); if you listed its
  folder in `/data/shadowmount/manual.lst`, add that line back first -- ShadowMount+ removes a deleted game's line. The
  same goes for an update by the payload: the files change, App Information doesn't.
- Only a PS5 can confirm the ShadowMount+ part: the mount table (statfs, getfsstat, in the helper), writing through
  `/system_ex/app`, the backport layer, `mount.lnk` and the same-eboot check through the mount have been checked with a
  faked mount table on the host, not on a console yet; 1.5.4's restart (the process list, the system's launch calls,
  the waits) with stand-ins on the host only.
- **Your autoload:** the updated app is newer than the ELF in your autoload. The older ELF sees that and leaves the
  app alone (its notification says so). Put the new ELF in your autoload when you can.

For a release, `make dist` builds the zip (`build/dist/MediaPlayerClassicPS5-v<version>-PPSA99015.zip`, the app
folder stored without compression, with its manifest). Attach it to the GitHub release tagged `v<version>`, next to
the ELF; `make UPDATE_REPO=owner/repo` points the app at another repository.

## Settings and files

```
/data/mpcps5/mpc-hc.ini      the settings (MPC-HC's names: RememberFilePos, Volume, Loop, AfterPlayback, AudioBoost,
                             AudioNormalize, AudioMaxNormFactor, AudioNormalizeRecover...), the keys ([Keys]),
                             TouchpadPointer, where Options was moved (OptionsX / OptionsY), when the hidden
                             fullscreen controls show (HideFullscreenControlsPolicy: 2 the pointer moves, 1 over them),
                             Recent Files, file positions, Favorites, network locations (without passwords);
                             1.7: Options > Output > Shaders (PostPreset and the other Post* keys) and the home
                             screen's category (HomeScreenCategory: 0 Media, 1 Games: written into the app's
                             sce_sys/param.json at every start)
/data/mpcps5/credentials.enc encrypted network credentials
/data/mpcps5/.credentials-device/key.bin private local encryption key
/data/mpcps5/media           a place for media on the console's storage
/data/mpcps5/fonts           subtitle fonts: the Default Style's font, ASS/SSA's fonts, the characters others lack
/data/mpcps5/screenshots     File > Save Image
/data/mpcps5/logs/boot.log   the log, only with Options > Miscellaneous > Debug logs on (debug_logs=1 in mpc-hc.ini;
                             boot.prev.log: the run before;
                             installer.log, helper.log)
/data/mpcps5/update-check.txt  when the app last looked for an update
/data/mpcps5/update-pending.txt  an update installed, until a start runs it (1.5: the version check after it)
<drive>/mpcps5/backup/mpc-hc.ini  1.6.3: a copy of mpc-hc.ini on the USB drive chosen in Options > Miscellaneous >
                             Backup (BackupDrive=), written whenever the settings change; Import... reads it back
<drive>/mpcps5/backup/fonts/  1.7.1 (#12): a copy of the fonts folder, kept with the backup; Import... copies back
                             the fonts missing from the fonts folder
```

Network passwords stay out of saved addresses and logs. They are encrypted in `credentials.enc`, with a
random local key stored separately under private permissions. Saved passwords are reused automatically;
unchecking **Save password on this PS5** keeps the password only for the current session. Someone who can read
both the local key and encrypted file can recover the passwords. See [saved network passwords](docs/NETWORK-PASSWORDS.md)
for migration and storage details.

## Building

On Linux (Ubuntu 24.04 tested), with the [ps5-payload-dev SDK](https://github.com/ps5-payload-dev/sdk)
(v0.42+) in `/opt/ps5-payload-sdk`, clang/lld 18, nasm, meson, ninja, cmake, git, python3 (Pillow):

```
cd ps5
make deps          # FFmpeg n7.1.5, dav1d 1.5.1, libsmb2, Mbed TLS, zlib, the subtitle and the disc libraries,
                   # for the PS5 and the host (once); make deps-disc: only the disc libraries, then FFmpeg again
make ps5           # build/ps5/MediaPlayerClassicPS5.elf (1.5.1: fails if the eboot would load a library or import a
                   # symbol a title can't -- libkernel_sys, libkernel_web: tools/check_imports.py, #3; 1.5.2: or take
                   # any of the C++ runtime from the console; or link any of the SDK's raw system calls,
                   # libc.a(syscalls.o): tools/check_syscalls.py); GPU=0: without the GPU renderer (1.5.4's player)
make test          # host builds (ASan/UBSan) + tests/run-tests.sh (needs ffmpeg and python3-impacket)
make dist          # build/dist/MediaPlayerClassicPS5-v1.6.elf, the release zip, mpc-ps5-v1.6-src.zip
make bench         # 1.6: build/bench/mpc-gpu-bench <clip>: the CPU's time per picture, 1.5.4's renderer against the GPU's
make send PS5_HOST=192.168.0.20
```

1.6's GPU renderer needs, for the PS5 build, RADV built against ps5-native-runtime-mit's MIT headers in
`../../rsdeps/radv-mit` (`SLANG_GPU_RADV_MIT=<dir>` for another place; `ps5/mitrt/platform/radv-shim/build-radv-mit.sh`
builds it), and for the host build and its tests a Vulkan driver (Mesa's lavapipe: `mesa-vulkan-drivers`),
`libvulkan-dev` and `glslang-tools` (glslangValidator 15.1, which also compiles the video shader for the PS5 build).
`ps5/ps5-slang-gpu` is a vendored copy of the GPU library (its `tools/vendor.sh`; the build checks the copy against its
`VENDOR.txt`), `ps5/mitrt` one of ps5-native-runtime-mit (only its platform layer is used). The host app uses the GPU
in the tests only with `MPCPS5_HOST_GPU=1` (group 34; `tests/make_gpu_media.sh` makes its test patterns).

The layout is the emulator ports': `eboot.bin` is the player, a native title (`player/` + the PS5 layer in
`coreorbis/`, linked by `proto/native`'s tools); the payload is the installer and the helper, with the app
folder inside (the eboot and the backgrounds compressed: the payload is about 12 MB). The host build runs
the same code on Linux (`host/sce_host.cpp` fakes the PS5 calls; `MPCPS5_HOST_SCRIPT` and
`MPCPS5_HOST_PAD` drive it, flips are saved as PPM; `tests/ask_helper.py` sends the helper a raw request, as the
restart tests of 1.5.4 do). `tests/fuzz/fuzz_update.cpp` is a libFuzzer harness for the
updater's parsers (GitHub's JSON, the release zip and its manifest), `tests/fuzz/fuzz_font.cpp` one for the fonts
folder's check (`player/mpc_sfnt.cpp`) with stb_truetype behind it; the commands are at their tops.

Source map:

| File | What |
|---|---|
| `player/mpc_app.cpp` | the main window (CMainFrame): layout, painting, commands, input |
| `player/mpc_player.cpp` | the playback engine: FFmpeg demux/decode threads, A/V clock, subtitles |
| `player/mpc_vdec.cpp` | the PS5's video decoder (libSceVideodec2), after VLC for PS5's ps5vdec; `stubs/videodec2_stub.c` is its link stub |
| `player/mpc_tonemap.cpp` | HDR10 / HLG tone mapping (BT.2390, Hable, Reinhard) on the CPU (the software renderer) |
| `player/mpc_gpu.cpp` | 1.6: the video on the GPU: FFmpeg's and the console decoder's pictures to ps5-slang-gpu's video pass |
| `ps5-slang-gpu/` | 1.6: the GPU renderer (MIT, vendored): Vulkan set-up and presentation, the video pass (`shaders/video.frag`), the surface over it |
| `player/mpc_ui.cpp` | the window system: Windows 10's controls, dialogs, message boxes, the on-screen keyboard, the pad as mouse and keyboard |
| `player/mpc_menu.cpp` | themed menus and their tracking |
| `player/mpc_dialogs.cpp` | MPC-HC's dialogs (from mpc-hc.rc's templates) and the Open dialog |
| `player/mpc_gdi.cpp`, `mpc_font.cpp`, `mpc_res.cpp` | a small GDI, fonts (stb_truetype), MPC-HC's resources |
| `player/mpc_smb.cpp`, `mpc_console.cpp` | SMB through libsmb2; the console glue (thread stacks, name lookups) |
| `player/mpc_disc.cpp` | disc drives: the watcher, the sector reader (read-ahead cache), UDF / ISO 9660, DVD-Video and Blu-ray titles |
| `player/mpc_settings.cpp` | mpc-hc.ini and migration of legacy credentials |
| `player/mpc_credentials.cpp`, `player/mpc_credentials_ui.cpp` | encrypted network passwords, session-only credentials and masked URL capture |

## Credits and licences

The port is **GPLv3** (`LICENSE`), as MPC-HC.

- **MPC-HC** 1.7.13 -- the interface, its painting code, menus, dialog templates and resources (toolbar.svg,
  the logo, the icon, the status pictures); GPLv3; (C) 2002-2017 the MPC-HC Team (Authors.txt), Gabest.
  <https://github.com/mpc-hc/mpc-hc>
- **FFmpeg** 7.1.5 -- the playback engine (LAV Filters' engine on Windows); built as GPLv3.
  <https://ffmpeg.org>
- **dav1d** 1.5.1 -- AV1; BSD-2-Clause; VideoLAN.
- **libsmb2** -- SMB2/3; LGPL-2.1; Ronnie Sahlberg. VLC reads SMB shares with it too.
- **VLC** -- the reference for the network side (SMB through libsmb2, streams through FFmpeg's protocols) and
  for the ANSI subtitle fallback.
- **VLC for PS5** ([ZiZc3/VLC](https://github.com/ZiZc3/VLC)) -- `player/mpc_vdec.cpp` is its `ps5vdec` module
  (the console's video decoder: its structures, memory, access-unit and picture handling, recovery rules)
  brought over to FFmpeg's packets and frames, GPL-2.0-or-later; and the idea of the 8-channel output and its
  channel order.
- **libass** 0.17.5 -- ASS/SSA subtitles; ISC; the libass authors (<https://github.com/libass/libass>). With
  **FreeType** 2.14.3 (dual FreeType Project Licence / GPLv2, used here under the FTL, which goes with GPLv3:
  portions of this software are copyright (C) The FreeType Project, www.freetype.org; all rights reserved), **HarfBuzz** 14.5.1 (MIT,
  the core only: no glib, ICU or cairo) and **FriBidi** 1.0.16 (LGPL-2.1), all static, built without fontconfig
  by `tools/build-deps.sh` (`tools/build-deps.sh subs` -- `make deps-subs` -- builds only these four).
- **5S2CD** (by The7mirrors, a fork of PS5SX2, GPL-3.0) -- disc reading after it: the drives as FreeBSD cd(4) devices
  (`/dev/cd0` the console's own, `/dev/cd1` a USB drive), whole 2048-byte sectors with `pread()`, the disc's size
  from `DVDIOCREADSTRUCTURE` (a DVD's physical format; `DIOCGMEDIASIZE` when larger), the table of contents or
  `DIOCGMEDIASIZE`, in that order
  (when none answers, reads aren't held to an end), `CDIOREADTOCHEADER`, a disc being there when its sector 16
  reads, the read-ahead; and what it
  found (the console's drive reads no CDs, cd(4) no audio tracks). 1.4, see [Discs](#discs).
- **libdvdread** 7.1.1 and **libdvdnav** 7.0.0 -- DVD-Video (FFmpeg's DVD-Video demuxer uses them); GPL-2.0-or-later;
  VideoLAN and the libdvdread/libdvdnav authors. Built **without libdvdcss**, and with
  `tools/patches/libdvdread-7.1.1-mpcps5.patch`: no decryption of any kind (libdvdcss neither linked nor loaded), no
  device looked up behind a mount point, `DVDSetFilesystemFactory()` (the drives read through the player's sector
  reader); `tools/patches/libdvdnav-7.0.0-mpcps5.patch`: a PGC a damaged disc's IFO leaves unreadable is never
  played (the title's open fails with *This disc can't be read* instead of a crash).
- **libbluray** 1.5.0 -- Blu-ray; LGPL-2.1-or-later; VideoLAN and the libbluray authors. No BD-J (Java), libxml2,
  fontconfig or FreeType; `tools/patches/libbluray-1.5.0-mpcps5.patch`: nothing is loaded at run time (no libaacs,
  libbdplus, libmmbd or Java VM), and no mount table is read (its getfsstat(2) lookup is left out: the player gives
  libbluray a folder or its own disc reader). **libudfread** 1.2.0 -- UDF; LGPL-2.1-or-later; VideoLAN;
  `tools/patches/libudfread-1.2.0-mpcps5.patch`: `udfread_file_extent()` (a file's extents listed, so a file in many
  pieces is mapped once), at most 256 allocation extent descriptors followed for a file (one pointing at itself
  looped forever). All four static, from
  VideoLAN's release tarballs (SHA-256 in `tools/build-deps.sh`); FFmpeg's DVD-Video demuxer with
  `tools/patches/ffmpeg-n7.1.5-dvdvideo-seek-after-end.patch` (a seek once the title's end was read).
- **Mbed TLS** 3.6.7 (Apache-2.0), **zlib**, **Mozilla's CA list** (MPL-2.0, via certifi).
- **Monocypher** 4.0.2 -- Ed25519 for the release signatures; BSD-2-Clause or CC0; Loup Vaillant and contributors.
  <https://github.com/LoupVaillant/Monocypher>
- **Selawik** (SIL OFL 1.1, Microsoft) -- the stand-in for Segoe UI; **Roboto** (Apache-2.0).
- **NanoSVG** (zlib licence), **stb_truetype / stb_image** (public domain / MIT; stb_truetype with two small fixes for
  damaged fonts, marked "Media Player Classic PS5" in the file).
- **PS5SX2** -- the PS5 layer (video out, sound, pad, crash log, installer, helper, native app tooling); MIT.
- 1.6, the GPU renderer: **ps5-slang-gpu** 1.1 (`ps5/ps5-slang-gpu`, MIT; github.com/MisterTemaki) -- the Vulkan
  renderer and its video pass; with **glslang** 15.1.0 (BSD-3-Clause and others: `ps5-slang-gpu/third_party/glslang/LICENSE.txt`)
  and **stb_image** 2.30 (public domain or MIT). **RADV** -- Mesa's Vulkan driver for AMD GPUs, as ported to the PS5
  (PS5_Mesa by Mihawk, with PS5-ECAM 5.1.0's patches), built against MIT headers; MIT and the licences listed in
  `ps5/third_party/radv/NOTICES.txt` (none GPL). **ps5-native-runtime-mit**'s platform layer (`ps5/mitrt`, MIT), with
  LLVM compiler-rt 18.1.8's emutls.c and x86.c (Apache-2.0 WITH LLVM-exception). The video shader is our own; its
  arithmetic is this player's tone mapping (above). VLC for PS5 showed that RADV on VideoOut plays 4K HDR smoothly.
- **ps5-payload-dev SDK** -- John Tornblom.
