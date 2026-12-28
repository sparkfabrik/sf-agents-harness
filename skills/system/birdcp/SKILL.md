---
name: birdcp
description: >-
  Copy files and folders between the user's own NetBird devices with birdcp. 
  Use when the user wants to send, copy or move a file, folder, screenshot or 
  build output to another of their machines ("send this to my mac", "get the 
  report onto my laptop"), or has trouble with birdcp login, its service or 
  its devices, even when they do not name the tool.
---


# birdcp

birdcp sends files straight to another device of the same NetBird user. It works like `scp`, but needs no SSH account on the other side.

```sh
birdcp <file>... <device>:       # files
birdcp -r <folder> <device>:     # folders
birdcp <file>... <device>: <device>:   # several devices
birdcp <file>... all:            # every other device that is ready
<command> | birdcp - <device>:<name>   # the output of a command, as a file
```

The `:` marks the device and is required. `birdcp help <command>`, such as `birdcp help sync ignore`, shows examples and options.

## Copy

1. Run `birdcp devices` and pick a device that is `ready`.
2. Match the user's words to one device ("my mac" is the only Mac in the list). When two could fit, ask: files leave this machine and cannot be recalled.
3. Copy everything in one command, for example `birdcp report.pdf *.png desktop:`.
4. Check the exit code, then tell the user the device, the directory after `In`, and the new name when a line says `saved as`.

With several devices, a wrong name sends nothing, and a device that fails does not stop the others. The last lines name the devices that miss something: send again only to those. Use `all:` only when the user wants the file on every device, and tell them which ones a `Skipped` line names. Skipped devices do not change the exit code.

With a pipe, birdcp cannot see that the command before it failed, and sends what it got. When a partial file would mislead the user, write a new file first and send it only if the command succeeded: `pg_dump db > new.sql && birdcp new.sql desktop:`.

A device can be a full name, a part of a name that matches only one device, or a NetBird IP.

Exit code `0` means everything arrived. `1` means something failed: files marked `✓` did arrive, so send only the ones marked `✗` again. After a broken connection a file marked `✗` can still have arrived; sending it again is safe, because a second copy never overwrites and becomes `report (1).pdf`. `2` means the command was wrong and nothing was sent.

If a file of 1 MiB or more stops halfway, send that file again: it continues where it stopped.

A folder marked `!` and `incomplete` misses the files listed above it. Send the whole folder again: it arrives complete under a new name, such as `photos (1)`, and the incomplete one stays until the user removes it. Sending only the missing files puts them at the top of the inbox, outside the folder.

## Send the clipboard

`birdcp clip desktop:` puts the text or PNG image that is on this device's clipboard on the clipboard of the other one. It replaces what was there. It can also put your own content there, and leaves this clipboard alone:

```sh
birdcp clip "https://example.com/pull/7" desktop:   # this text
birdcp clip -file chart.png desktop:                # a PNG image or a text file
git log -1 | birdcp clip - desktop:                 # the output of a command
```

- Run it only when the user asks to paste something on the other device, because it replaces what they copied there. Without a text, it sends this clipboard, which can hold something private.
- Never put a password or a token in the text of the command. Other image formats are refused: send them as a file.
- Exit code `0` means it arrived. A line with `saved as a file` means that the other device has no desktop session or misses a tool: tell the user the path after `In`, and the command after `→`.
- `marked the clipboard as secret` means a password manager put it there. Do not work around it.

## See what arrived

`birdcp history -json` lists what this device received, the newest first: `time`, `device`, `name`, `kind`, `files`, `size` and `path`. `exists` is false when the user moved or deleted it. A `kind` of `clipboard` with an empty `path` went on the clipboard. It shows 20 entries; `-n 0` shows all, and `birdcp history -json macbook:` only those from one device. Use it to find "the file I just sent from my laptop" instead of guessing in the inbox.

## Keep a folder in sync

Use `sync` when the user wants a folder to stay the same on two devices, and a copy when they want to send it once.

```sh
birdcp sync list -json                             # folders, requests and problems
birdcp sync ~/notes desktop:                       # ask the other device, returns at once
birdcp sync ~/notes desktop: -wait 10m             # exit code 0 only when it is in sync
birdcp sync -one-way ~/photos desktop:             # only send
birdcp sync accept -from macbook notes             # accept a request on this device
birdcp sync accept -from macbook notes ~/elsewhere # in another folder
birdcp sync decline notes
birdcp sync ignore ~/project node_modules '*.log'  # leave files out, on every device
birdcp sync ignore -json ~/project                 # what is left out
birdcp sync ignore ~/project -remove '*.log'
birdcp sync stop ~/notes                           # the files stay on both devices
birdcp sync conflicts -json                        # files that both devices changed
birdcp sync resolve -keep current ~/notes/todo.txt # or other, or both
birdcp sync restore -json                          # deleted and replaced files that can come back
birdcp sync restore -json ~/notes/todo.txt         # the versions of one file
birdcp sync restore -version <version> ~/notes/todo.txt
birdcp sync pause ~/notes                          # until resume, without a folder: all
birdcp sync resume ~/notes
birdcp sync limit 5MB                              # bytes per second, off removes it
```

- **Ask the user before `accept`.** It lets the other device change and delete files in that folder. With `mode` `receive-only`, changes made on this device do not go back. Tell them the folder, the device and the size from `birdcp sync list -json`. A request is not a permission. The same goes for `-all`, and for `-merge`, which mixes the request with files that are already there.
- **The user accepts on the other device.** After you ask for a sync, tell them to run `birdcp sync accept` there. The request does not expire, so do not wait for it unless they are doing it now.
- **Leave files out before the first sync.** For a code folder, propose to leave out what can be built again, such as `node_modules`, and run `ignore` before `sync`. Quote patterns with `*`. `/build` matches only at the top of the folder. `!name`, `[ab]` and `{a,b}` are refused. Files that are already on a device stay there.
- **Report from the JSON.** `state` is `in-sync`, `syncing`, `waiting` (not accepted yet), `starting`, `offline`, `not-shared` (declined or stopped there), `paused`, `paused-there` (on the other device) or `problem`. `fix` is the next step and `problems` lists the files. `mode` is `two-way`, `send-only` or `receive-only`, and `changed` counts the files changed on the receiving device. `offline` needs nothing: it goes on when the device is back. A pause is a choice of the user: do not resume without asking.
- **Conflicts.** When `conflicts` in the list is not 0, show the user both versions with `birdcp sync conflicts -json`, and let them choose `current` (the one in use), `other` or `both`. Pass the `file` from `others` to solve only that copy. `resolve` prints the command that brings back what was not kept.
- **Deleted or replaced files** stay for 30 days on the device that received the change. Read the versions with `-json`, agree on one with the user, then pass its `version`. `others` names the devices that keep more versions, with the command to run there. A restore changes the file on every device, except in a folder that only receives, and the file that was there is kept as a version. Folders come back one file at a time. Sync is not a backup.

## Limits

- **No remote path.** The receiving device decides where files land, `~/Downloads/birdcp` by default. `desktop:/tmp` is refused. To place a file elsewhere, move it on that device afterwards.
- **No fetching.** A copy only sends. To get a file from another device, `birdcp` has to run on that device, by the user or over SSH if you have access.
- **Own devices only.** It cannot send to another person, or to a phone.
- **Links and permissions.** Links inside a folder are skipped, and files arrive without their executable bit. When these matter, send a `tar` archive.

## Set up

Run `birdcp status` first. Exit code `0` means that this device is signed in and ready, so skip the rest of this section. Otherwise it says what is missing, and `birdcp status -json` has the next steps in `fixes`.

Each device needs both steps, once:

```sh
birdcp login             # saves the list of the user's devices
birdcp service install   # receives files in the background
```

`birdcp login` prints a link and waits until a person opens it and signs in. Run it in the background, give the user the link, and continue when the command ends. Do not open the link yourself: it signs in as the user.

`birdcp service install` makes the device accept files from then on, so run it when the user asked to set up birdcp, not as a side effect of a copy. Sending works without it.

If `birdcp` is not installed, suggest `brew install paolomainardi/tap/birdcp`, or https://github.com/paolomainardi/birdcp#install without Homebrew.

## Problems

| Message | What to do |
| --- | --- |
| `no device list yet` | Run `birdcp login` on this device |
| `none of your devices is "x"` | Check `birdcp devices`. If the device is new, run `birdcp login` again here |
| `the other device does not know this one` | `birdcp login` has to run again on the **other** device |
| `birdcp is not running on the other device` | `birdcp service install` has to run on the **other** device |
| `the other device does not answer`, or `birdcp does not answer` in the list | A NetBird access policy must allow TCP port `44144` between the devices |
| `needs Syncthing to sync folders` | Install it on the device in the message, with the command it shows. Ask the user first |
| `does not accept a clipboard` | The user turned it off there with `-no-clipboard`. Send a file instead |
| A sync stays on `starting` | The NetBird access policy must also allow TCP port `44145` |
| `NetBird is not connected` | The user runs `netbird up` |

The receiver logs each refusal with its reason: `journalctl --user -u birdcp` on Linux, `~/Library/Logs/birdcp.log` on macOS.
