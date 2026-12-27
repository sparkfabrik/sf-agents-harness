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
- `NetBird is not connected` or no peers: run `netbird up` in the background. When it prints a sign-in link, give the link to the user; do not open it, it signs in as them.
- A peer that refuses a connection: check its status in `netbird status -d`. If it is connected, an access policy or the service on the peer is blocking it. Tell the user; policies change only through the platform team.

## Share a local port

`netbird expose` publishes a local port on a public HTTPS address until the command stops. Run it only when the user asks, for the port they name. Always protect it with one of these, because without one anyone with the address gets in:

- `--with-user-groups <group>`: colleagues sign in, and only members of the group get through.
- `--with-pin <6 digits>`: for people without an account.
- `--with-password <password>`: the same, with a password.

Generate the PIN or password, never pick one yourself:

```sh
PIN=$(python3 -c 'import secrets;print(f"{secrets.randbelow(10**6):06d}")')
# password: python3 -c 'import secrets;print(secrets.token_urlsafe(16))'
netbird expose --with-pin "$PIN" --with-name-prefix demo 8080
```

1. Run it in the background: it stays up until stopped.
2. Wait for `Service exposed successfully!`, then give the user the `URL` line and the PIN or password.
3. When the user is done, stop the process (Ctrl+C or `kill`): the address stops answering. Otherwise tell them it is still running and how to stop it.

Keep the default `--protocol http`: other protocols get no PIN, password or sign-in. The local port must serve plain HTTP; if the app serves only HTTPS, tell the user instead of changing the protocol. If the command is refused, this device is not allowed to expose ports: tell the user.

## Related skills

- Files between the user's own devices: `birdcp`.
- The same local domain on several devices: `spark-http-proxy`.
