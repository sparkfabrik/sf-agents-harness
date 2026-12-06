# Peer routing

A hostname served by a container on one machine can be reached, under the same
name, from the user's other machines over Tailscale or NetBird. `app.spark.loc`
then means one thing on every machine.

What does not change: DNS still answers `127.0.0.1`, hostnames stay unqualified,
and TLS terminates on the machine the browser is on. **A local container always
wins**: only a hostname no local container serves is forwarded.

## Turning it on

```bash
spark-http-proxy peers enable tailscale   # or: netbird
spark-http-proxy peers disable netbird    # stop forwarding over one network
spark-http-proxy start                    # starts whatever is enabled
```

The choice is saved, so `start`, `restart` and `upgrade` keep it. `enable` checks
the VPN client is installed, running and connected before saving; a failed check
saves nothing. **Enable it on the machine that reaches the others.** A machine
that serves hostnames only needs a current proxy running: every proxy declares
itself, and only declared machines are used.

To run once without peer routing, leave the saved choice alone:
`HTTP_PROXY_TAILSCALE_ENABLED=false HTTP_PROXY_NETBIRD_ENABLED=false spark-http-proxy start`.
The old `start-with-tailscale`, `stop-tailscale` and `tailscale-peers` still work.

## Who is trusted

- **Tailscale:** machines of the same Tailscale user, checked on every cycle.
- **NetBird:** a NetBird client does not know who owns a peer, so the user signs
  in once per machine; the first `peers enable netbird` prints the link. The proxy
  saves the user's devices (name, address, OS) and keeps no token. Only peers
  matching that list are contacted. The identity provider must support device
  login; otherwise the tool says "this NetBird server does not offer device login".

The list is static: **after adding or removing a device, run
`peers login netbird` on each machine.** An expired link: run it again. The status warns when the list looks outdated (a
saved device missing or moved, or another machine holding a newer list).

No setting widens either check. A colleague's machine is never used.

## Seeing what happened

```bash
spark-http-proxy peers                 # last cycle, both networks
spark-http-proxy peers status --all    # also peers that were skipped, with reasons
spark-http-proxy peers status --json   # machine-readable, contacted peers only
spark-http-proxy peers status --all --json   # full machine-readable report
spark-http-proxy peers refresh         # run a cycle now and show it
spark-http-proxy status                # one line per network
```

States in the table: `✓ forwarding` (and its hostnames), `✓ proxy` (runs the
proxy, serves nothing), devices without a proxy or offline on one summary line,
`! saved IP differs` / `! not on the network` (re-run `peers login netbird`).
Phones and TVs are never contacted.

## "It is not reachable from my other machine yet"

1. **Enabled where it is needed?** On the reaching machine, `peers` must show the
   network enabled. The target needs a current proxy running and, on NetBird, must
   be in the reaching machine's saved list.
2. **Probed since the proxy started?** A machine without a running proxy is
   rechecked after up to 15 minutes, or at once when it comes back online.
   `peers refresh` checks every device now.
3. **Served locally too?** The local container wins.
4. **Is the other machine `✓ proxy` but the hostname missing?** The container is
   not exposed through the proxy over there; see `references/expose-container.md`.
5. **NetBird: offline on NetBird, or not in the list?** Connect NetBird on that
   device, or run `peers login netbird`.
6. **"NetBird peer details are hidden"?** On Linux the NetBird connection belongs
   to another OS user: `sudo netbird profile claim default` (or the profile's
   name), then `peers refresh`.

## "HTTPS to the peer hostname is not trusted"

TLS terminates on the machine doing the reaching, so it needs a certificate for a
hostname it does not serve. `status` and `peers` print the command:

```bash
spark-http-proxy certs generate 'macos.test.spark.loc'
```

**A wildcard covers exactly one label**: `*.spark.loc` covers
`test123.spark.loc` but not `macos.test.spark.loc`, which needs its own
certificate or `*.test.spark.loc`.

## Both VPNs on one machine

Addresses inside the overlap of NetBird's range and Tailscale's `100.64.0.0/10`
are never used while both VPNs are up, because the OS could route them over the
wrong one. NetBird's default range overlaps; move it in the NetBird settings, or
disconnect one VPN.

## What it exposes

The proxy publishes ports 80, 443 and 30000 on all interfaces, and port 30000
serves Traefik's route API without authentication. With peer routing, the user's
other devices reach development containers that often have no authentication.
Limit it with Compose port bindings or a firewall.

## Settings

Defaults suit a developer machine.

| Variable                                | Default       | Meaning                                         |
| --------------------------------------- | ------------- | ----------------------------------------------- |
| `HTTP_PROXY_TAILSCALE_ENABLED`          | saved         | Override the saved Tailscale choice for one run |
| `HTTP_PROXY_NETBIRD_ENABLED`            | saved         | Override the saved NetBird choice for one run   |
| `HTTP_PROXY_TAILSCALE_REFRESH_INTERVAL` | `60s`         | Discovery interval, both networks               |
| `HTTP_PROXY_TAILSCALE_SOURCE`           | detected      | `socket` or `file`                              |
| `HTTP_PROXY_TAILSCALE_REFRESH_TIMEOUT`  | `30s`         | How long `peers refresh` waits for its report   |
| `HTTP_PROXY_NETBIRD_ISSUER`             | derived       | HTTPS login issuer, for an external provider    |
| `HTTP_PROXY_NETBIRD_CLIENT_ID`          | `netbird-cli` | OAuth client, for an external provider          |
