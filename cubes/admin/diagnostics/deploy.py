# admin:diagnostics — Diagnostic tools for server administration
#
# Runs with the cube directory as its working directory. Every key in the
# manifest's schema arrives on host.data, already parsed by pyinfra — a
# boolean is a bool and a numeric string an int, not a string.
from pyinfra import host
from pyinfra.operations import apt

UPDATE = host.data.UPDATE

apt.packages(
    name='Install disk, memory and process inspection tools',
    packages=[
        'ncdu',
        'htop',
    ],
    update=UPDATE,
    _sudo=True,
)
