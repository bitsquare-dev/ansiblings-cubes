import re
from io import StringIO

from pyinfra import host
from pyinfra.facts.files import File
from pyinfra.facts.server import User
from pyinfra.operations import files, server

SUDO_PASSWORD = host.data.SUDO_PASSWORD
USER = str(host.data.USER).strip() or host.get_fact(User)

# Debian's NAME_REGEX. The name ends up both inside a sudoers rule and in a
# file name under /etc/sudoers.d, where sudo silently skips anything containing
# a `.` — so a name adduser would refuse is refused here too, before any sudo.
if not re.fullmatch(r"[a-z_][a-z0-9_-]*\$?", USER):
    raise ValueError(f"USER {USER!r} is not a valid user name")

RULE = f"{USER} ALL=(ALL) NOPASSWD: ALL\n"
RULE_FILE = f"/etc/sudoers.d/010_{USER}-nopasswd"
STAGED = f"/tmp/010_{USER}-nopasswd"

# An existing rule file is left alone, whatever it says: it is either this
# cube's from an earlier run or something the admin wrote on purpose. Checked
# without sudo — /etc/sudoers.d is world-searchable on Debian, and a fact's
# arguments are printed unmasked at -vv, password included.
if host.get_fact(File, path=RULE_FILE) is not None:
    host.noop(f"{RULE_FILE} already exists")
else:
    # Staged as the SSH user, validated, and only then installed: a broken file
    # in /etc/sudoers.d takes sudo down with it, which on a host that has just
    # lost NOPASSWD is the lock-out this cube exists to avoid.
    files.put(
        name=f"Stage the NOPASSWD rule for {USER}",
        src=StringIO(RULE),
        dest=STAGED,
    )
    # The one place this bundle passes a sudo password: pyinfra swaps `sudo -n`
    # for `sudo -A` with an askpass helper, which is what lets this run before
    # the rule exists. The password is the connecting user's — sudo
    # authenticates the caller, whoever the rule is for.
    server.shell(
        name=f"Validate the rule and install it as {RULE_FILE}",
        commands=[
            f"visudo -cf {STAGED}",
            f"install -o root -g root -m 0440 {STAGED} {RULE_FILE}",
            f"rm -f {STAGED}",
        ],
        _sudo=True,
        _sudo_password=SUDO_PASSWORD,
    )
