## Media Player Classic PS5 1.7.2

A fix for **issue #13**: in the file browser (File > Quick Open File's "Open" dialog), Cross opened the folder under
the pointer instead of the one the D-pad had highlighted. Application version is **1.7.2**, content version is
**01.072.000**, and the title ID remains **PPSA99015**.

### Fixed: Cross opened the folder under the pointer (#13)

Reported by Sulfurico-One64, who also found the cause: the pointer.

- **In a dialog or a menu, the D-pad, L1 / R1, L2 / R2 and Triangle hide the pointer** (in the playlist, Up / Down),
  so the next Cross is the key: it acts on what is highlighted (in the file browser, the folder or file the D-pad
  chose). Up to 1.7.1, Cross was a click at the pointer while the pointer showed, and each click kept it on the
  screen: once the pointer had been left over the file browser's list, a Cross opened the folder under it, whatever
  the D-pad had highlighted.
- **With the pointer outside the file browser** (File > Quick Open File, Browse..., the subtitles' and the folders'
  browsers), **Cross opens what is highlighted in its list** when the list has the focus, instead of a click on
  nothing. In the other dialogs, and on the browser's buttons, a click outside still does nothing.
- The left stick brings the pointer back (the touch pad too, with "The touchpad as the pointer" on), and Cross clicks
  with it as before. In the player's window the other buttons keep their actions (seek, volume...) and the pointer
  stays.
- In full screen, where the playlist isn't shown, it no longer takes Up / Down, Cross and Circle: up to 1.7.1, after
  View > Playlist, Cross in full screen played the playlist's highlighted file instead of Play / Pause, and the first
  Circle didn't leave full screen. They are the window's keys there now (volume, Play / Pause, leave full screen).
- With Debug logs on, `boot.log` says which folder the file browser lists, for the console's folders and USB drives
  as it already did for network shares.

### Fixed: saved network passwords

- An address kept with its password (Recent Files, Favorites...) opened without the password, and the server refused
  it, when the app couldn't save its encrypted password file at the start (its key folder not private, for example).
  The password taken out of the old address is now used either way; it is still never written to `mpc-hc.ini` or
  the logs.

### Updating

- From 1.7.1 or an older version with the updater, choose **Help > Check for updates**, install the update and
  restart the app.
- For manual installation, use **MediaPlayerClassicPS5-v1.7.2.elf**, the complete installer, then open the app
  from the home screen. If an older installer ELF is in your autoload, replace it with this one.
- Settings and media remain in `/data/mpcps5`.

### Reporting a problem

If you find a new problem, please [open an issue](https://github.com/MisterTemaki/MediaPlayerClassicPS5/issues) and
attach the files in `/data/mpcps5/logs` (`boot.log`, `boot.prev.log`, `installer.log`). Turn on **View > Options >
Miscellaneous > Debug logs** first, then do again what went wrong, so `boot.log` has the details.

### Files

- [MediaPlayerClassicPS5-v1.7.2.elf](https://github.com/MisterTemaki/MediaPlayerClassicPS5/releases/download/v1.7.2/MediaPlayerClassicPS5-v1.7.2.elf): complete installer.
- [MediaPlayerClassicPS5-v1.7.2-PPSA99015.zip](https://github.com/MisterTemaki/MediaPlayerClassicPS5/releases/download/v1.7.2/MediaPlayerClassicPS5-v1.7.2-PPSA99015.zip): application package for the in-app updater.
- [mpc-ps5-v1.7.2-src.zip](https://github.com/MisterTemaki/MediaPlayerClassicPS5/releases/download/v1.7.2/mpc-ps5-v1.7.2-src.zip): source code, tests, documentation and third-party notices.

### Tests

- The frontend suite's new group 45 opens the file browser over 24 folders with the pointer left over its list: Down
  and Cross open the folder the D-pad highlighted, and only that one; with the pointer outside the dialog, Cross
  opens the highlighted folder; with no D-pad, Cross still clicks the folder under the pointer, which opens it. In
  another dialog (About), Cross with the pointer outside it changes nothing, and in full screen the hidden playlist
  doesn't take Cross. On 1.7.1's code the first two and the last fail.
- Group 30 opens a Recent File from a local server that asks for a password (Basic authentication): the file plays,
  the server receives the password, and the password is only in `credentials.enc`, also when that file can't be saved
  (the second case fails on 1.7.1's code). Its old check looked for a log line from 1.5, before the passwords were
  encrypted in 1.6.2, and had failed since then.
- The credentials tests and the network groups pass; the rest of the suite gives the same results as on 1.7.1's code.

### Credits

[github.com/MisterTemaki](https://github.com/MisterTemaki) and PS5SX2. Thanks to Sulfurico-One64 for the report and
for finding its cause.
