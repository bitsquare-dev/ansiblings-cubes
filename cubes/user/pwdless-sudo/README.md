# user-pwdless-sudo

**Grant a user passwordless sudo**

## Purpose

Every other cube in this bundle runs its privileged operations with `_sudo=True`
and no password. pyinfra turns that into `sudo -n`, which works only for a user
covered by a `NOPASSWD` rule. Recent Raspberry Pi OS releases no longer give the
user created by the imager such a rule, so on a fresh Pi every cube stops at a
sudo password prompt that nopy's output hides — it looks like a hang.

This cube is the one that can run *before* that rule exists: it takes the sudo
password, authenticates with it, and writes the rule. Run it once per host and
the rest of the bundle works as it did before.

## What This Cube Does

1. Refuses a `USER` that is not a valid Debian user name, before touching sudo.
2. Leaves the host alone if `/etc/sudoers.d/010_<USER>-nopasswd` already exists —
   whether from an earlier run or written by hand.
3. Otherwise stages `<USER> ALL=(ALL) NOPASSWD: ALL` in `/tmp` as the SSH user,
   validates it with `visudo -cf`, and only then installs it as
   `/etc/sudoers.d/010_<USER>-nopasswd`, owned by root, mode `0440`. A malformed
   file in `sudoers.d` disables sudo entirely, so nothing is installed
   unvalidated.

The name and contents mirror the `010_pi-nopasswd` file Raspberry Pi OS used
to ship.

## Configuration

### Parameters

- **USER** (string, default: `''`)
  - The user to grant passwordless sudo.
  - Empty means the user nopy connects as — on a Pi, the account the imager
    created.

- **SUDO_PASSWORD** (string, **secret**, required)
  - The sudo password of the user nopy connects as. sudo authenticates the
    caller, so this is the SSH user's password even when `USER` names someone
    else. On a Pi the two are the same account.
  - No default: `--use-defaults` refuses to run this cube rather than fail
    inside sudo. Declared in the manifest's `secrets`, so it is never written
    to a session or history file, is masked in printed commands, and a replay
    asks for it again.

## How the password travels

pyinfra's `_sudo_password` argument replaces `sudo -n` with `sudo -A` and a
throwaway askpass helper on the host; the password reaches sudo through an
environment variable, never an argument, and pyinfra masks it in its own
output at every verbosity. The helper file holds no password and is removed
when pyinfra disconnects. A wrong password fails immediately with sudo's
`3 incorrect password attempts` — it does not hang.

## Notes

- This reinstates what the Raspberry Pi OS maintainers deliberately removed: a
  standing, unconditional `NOPASSWD` grant. That is the trade the rest of this
  bundle assumes; make it knowingly.
- A run that fails after staging (a wrong password, say) leaves the staged
  rule in `/tmp/010_<USER>-nopasswd`. It contains nothing secret, and the next
  successful run picks it up and removes it.
- Nothing is done with group membership. The rule grants sudo on its own,
  whether or not `USER` is in the `sudo` group.
