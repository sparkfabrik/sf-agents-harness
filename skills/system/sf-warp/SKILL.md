---
name: sf-warp
description: >-
  Use Warp, the SparkFabrik private network built on NetBird: reach peers and
  internal apps, and share a local port with a link protected by a PIN, a
  password or a sign-in. Use when the user mentions Warp, NetBird or
  `netbird expose`, wants to show a local app or port to someone ("share
  this", "give them a link"), or cannot reach a peer or an internal app.
---

# Warp

Warp is the SparkFabrik private network, built on NetBird. The managed settings or the user name its domains; never guess a hostname, copy it from the commands below.

## Reach peers and internal apps

- `netbird status -d` lists the peers this device can see, by full name and NetBird IP. Connect to the full name it prints, never a short one: `ssh user@<full peer name>`.
- `netbird networks ls` lists the networks and app domains routed through Warp.
- `NetBird is not connected` or no peers: the user runs `netbird up`. When it prints a sign-in link, give the link to the user; do not open it, it signs in as them.
- A peer that is listed but refuses the connection is blocked by an access policy. Tell the user; policies change only through the platform team.

## Share a local port

`netbird expose` publishes a local HTTP port on a public HTTPS address until the command stops. Always protect it with one of these, because without one anyone with the address gets in:

- `--with-user-groups <group>`: colleagues sign in, and only members of the group get through.
- `--with-pin <6 digits>`: for people without an account. Generate the PIN, never pick an easy one: `python3 -c 'import secrets;print(f"{secrets.randbelow(10**6):06d}")'`.
- `--with-password <password>`: the same, with a password.

```sh
netbird expose --with-pin 482913 --with-name-prefix demo 8080
```

1. Run it in the background: it stays up until stopped.
2. Wait for `Service exposed successfully!`, then give the user the `URL` line and the PIN or password.
3. Stop it when the user is done, or tell them it is still running and how to stop it.

Keep the default `--protocol http`. Other protocols get no PIN, password or sign-in. If the command is refused, this device is not allowed to expose ports: tell the user.

## Related skills

- Files between the user's own devices: `birdcp`.
- The same local domain on several devices: `spark-http-proxy`.
