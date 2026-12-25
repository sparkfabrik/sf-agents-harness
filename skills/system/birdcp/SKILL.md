---
name: birdcp
description: Copy files and folders between the user's own NetBird devices with the birdcp command line tool. Use this skill whenever the user wants to send, copy, move or share a file, folder, screenshot, log or build output to another of their machines ("send this to my mac", "copy the report to my desktop", "get this file onto my laptop"), mentions birdcp, asks for a Taildrop or AirDrop equivalent on NetBird, or has trouble with birdcp login, its service or its devices, even when they do not name the tool.
---


# birdcp

birdcp sends files straight to another device of the same NetBird user. It works like `scp`, but needs no SSH account on the other side.

```sh
birdcp <file>... <device>:       # files
birdcp -r <folder> <device>:     # folders
```

The `:` marks the device and is required.

## Copy

1. Run `birdcp devices` and pick a device that is `ready`.
2. Match the user's words to one device ("my mac" is the only Mac in the list). When two could fit, ask: files leave this machine and cannot be recalled.
3. Copy everything in one command, for example `birdcp report.pdf *.png desktop:`.
4. Check the exit code, then tell the user the device, the directory after `In`, and the new name when a line says `saved as`.

A device can be a full name, a part of a name that matches only one device, or a NetBird IP.

Exit code `0` means everything arrived. `1` means something failed: files marked `✓` did arrive, so send only the ones marked `✗` again. After a broken connection a file marked `✗` can still have arrived; sending it again is safe, because a second copy never overwrites and becomes `report (1).pdf`. `2` means the command was wrong and nothing was sent.

If a file of 1 MiB or more stops halfway, send that file again: it continues where it stopped.

A folder marked `!` and `incomplete` misses the files listed above it. Send the whole folder again: it arrives complete under a new name, such as `photos (1)`, and the incomplete one stays until the user removes it. Sending only the missing files puts them at the top of the inbox, outside the folder.

## Limits

- **No remote path.** The receiving device decides where files land, `~/Downloads/birdcp` by default. `desktop:/tmp` is refused. To place a file elsewhere, move it on that device afterwards.
- **No fetching.** birdcp only sends. To get a file from another device, `birdcp` has to run on that device, by the user or over SSH if you have access.
- **Own devices only.** It cannot send to another person, or to a phone.
- **Links and permissions.** Links inside a folder are skipped, and files arrive without their executable bit. When these matter, send a `tar` archive.

## Set up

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
| `NetBird is not connected` | The user runs `netbird up` |

The receiver logs each refusal with its reason: `journalctl --user -u birdcp` on Linux, `~/Library/Logs/birdcp.log` on macOS.
