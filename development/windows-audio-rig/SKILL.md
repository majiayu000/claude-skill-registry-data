---
name: windows-audio-rig
description: Use to test how the One App's calls behave as Windows' audio devices change (Default Device and Default Communication Device, a microphone unplugged, a second headset), on a throwaway Windows 11 virtual machine with virtual microphones, checked by a listener in the same Virtual Office room.
---

A Windows 11 Enterprise (90-day evaluation) virtual machine under QEMU/KVM, on the Linux machine (`workspace`/`linux`), in
`~/vm-windows-audio-rig` (override with `RIG=`; it holds the ISO, the disk, the VM's keys and a local network). Nothing in
it is anyone's: its users are `alice` and `bob` of a local network started for it. It takes 4 CPUs and 6 GB while it
runs, so stop it when you're done.

    tooling/windows-audio-rig/rig start | stop | reset [clean|ready] | snapshot <name> | ssh <powershell> | shot <png> | click <x> <y> | qmp <cmd> [json]

- `reset ready` (11 s, then `start`, 1 min) is Windows with the One App installed, signed in as `alice` and opened at
  Virtual Office on every sign-in. `reset clean` is Windows alone. A run starts from `ready`; stop it before a reset.
- `rig ssh '<PowerShell>'` runs as the built-in administrator. Over SSH there is no desktop: a program that needs one (the
  app, the Sound panel, SoundVolumeView) is run by a scheduled task with `/it` (`schtasks /create /tn x /tr … /sc once /st
  00:00 /it /f`, then `/run`). `rig shot` is what the screen shows; `rig click` clicks it (1280x800).
- The first start from nothing is `rig install`, unattended: `Autounattend.xml` and
  `setup.ps1` are on the disc `make-disc.sh` makes, with OpenSSH, the AudioDeviceCmdlets module and SoundVolumeView.

## The microphones

QEMU gives the VM two Intel HD Audio controllers, each a speaker and a microphone (`hda-micro`), which Windows' own driver
runs, so there is no virtual-audio driver to install or sign. VB-CABLE was not used: its licence is donationware ("you are
expected to pay your license if you find it useful or if you make any professional use"; a second cable is a paid
download), and these need nothing of it. Each is a PulseAudio null sink on this machine: play a file into one and it's what
that microphone hears.

    export PULSE_SERVER=unix:$HOME/vm-windows-audio-rig/pulse/sock
    paplay -d mic1 tone440.wav          # "Microphone (2- High Definition Audio Device)": the built-in, 440 Hz in `cases`
    paplay -d mic2 tone880.wav          # "Microphone (High Definition Audio Device)": the headset, 880 Hz

Windows' side, in PowerShell (AudioDeviceCmdlets): `Get-AudioDevice -List`, `Set-AudioDevice -ID <id> -DefaultOnly` and
`-CommunicationOnly` (neither flag sets both roles), `Get-AudioDevice -Recording` and `-RecordingCommunication`. An
unplug is the endpoint disabled and an unplug's undo is it enabled, with `SoundVolumeView.exe /Disable <id>` and `/Enable`
(`C:\rig`), from a task in the desktop session: `Disable-PnpDevice` on the endpoint and `pnputil` on the controller leave
Windows' audio devices as they were (the first changes nothing the audio engine sees, the second waits for a restart).

Plugging one in while it runs: QEMU adds a USB device or a whole PCI device, and a codec can't be hot-added to one that's
there (`Bus 'hda3.0' does not support hotplugging`). `usb-audio` is real: it appears in Windows at once as `Speakers
(Audio Device)` and takes over as the default output, but QEMU's USB audio is speaker-only, so it cannot be a microphone.

    rig qmp device_add '{"driver":"usb-audio","id":"usb1","audiodev":"mic3"}'     # a speaker plugged in
    rig qmp device_del '{"id":"usb1"}'                                              # and unplugged

## A call, and the listener

The VM's app is today's released build (`app/` in the rig folder: the one `https://github.com/ptc-au/the-one-app/releases/
download/builds/windows-x86_64.json` names), `C:\rig\one.exe` with `ONE_HOME=C:\rig\home`, on the local network at
`http://localhost:38495` (the VM's own loopback forwards to the host: `netsh interface portproxy`; the network's servers
tell it to use that address). `alice` stands in Virtual Office's Meeting Room (room 1) by pressing its tile in the VM's window,
as a person does (`ONE_AS=alice one inspector tap --role button --name "Meeting Room"`, the window found by `inspector windows`).
The call's audio is on the window that moved in, so moving in from the VM's CLI (`virtual-office enter`) starts no call. The
other user listens with `listen.ts`, which
joins the room's voice as Virtual Office's page does, in headless Chromium, and reports the tones it hears:

    ONE=$PWD/target/debug/one HOST=alice bun tooling/windows-audio-rig/listen.ts ~/vm-windows-audio-rig/net bob 1 20
    JOINED
    {"heard":"tone","tones":[{"freq":879,"from":1796005528.93,"to":1796005534.13}],"samples":200}

`cases` (`ONE=` as above; 2 minutes a case, a to j) does this for each case, and says what was heard, in seconds from the
start of the changes (0). Its header lists the cases: the Default Device and the Default Communication Device (a, b, e), changed
mid-call (c), a headset unplugged and plugged (d), a mic picked in the menu and disabled, enabled, kept across leaving the
room, and kept as Windows' roles move (f, g, h), a speaker picked mid-call (i, which plays bob's 523 Hz and says which of the
VM's two speakers got it: each is its own PulseAudio sink, `spk1` and `spk2`, read with `parec -d spk1.monitor`), and the
menu's text (j). The menu is driven by `one inspector` as alice on the VM's Virtual Office window, by name. Two things
Virtual Office 45 needs: alice's window takes the mic only when it moves into the room itself (a press on the room's tile;
`virtual-office enter` from the VM's CLI is another window and starts no call), and bob must be present (`listen.ts` sends a
heartbeat) or the knock he makes is taken back. A host at load above 50 starves the VM's software GPU: the app can lose its
windows ("the GPU hung" in `C:\rig\app.out`; `schtasks /run /tn rigapp` after `Stop-Process -Name one` starts it again).
Live calls need Cloudflare Realtime: the
local network's Vault has a TURN key and an SFU app made for this (named `windows-audio-rig test`, safe to delete in
Cloudflare's dashboard), and `webrtc` is installed and allowed them. A network started again needs them again.

## Starting it all

    tooling/network start ~/vm-windows-audio-rig/net        # then deploy Virtual Office (the PTC repo's app) and the Vault items
    rig reset ready && rig start && tooling/windows-audio-rig/cases

A network that was started has the Vault items in `net/client`'s Vault (`vault list` as the network) and `virtual-office`
deployed (`ONE_SUBJECT=network one deploy --name virtual-office --files-from apps/virtual-office` from a clean checkout of
its repo). Make the VM's app known to the network again with `one sign-in approve --code <what it shows>` as `alice`, and mark
its onboarding tips seen (`one home-screen tip --name welcome --seen true`, and `get-app`, `connect-ai`, `shortcut`,
`own-server`, `vault`, `vault-unlock`).
