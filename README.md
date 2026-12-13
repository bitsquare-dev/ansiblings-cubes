# @bitsquare/nopy-cubes-core

The core cube bundle for [nopy](https://www.npmjs.com/package/@bitsquare/nopy):
base packages, users, SSH, firewalling, networking, web serving and runtimes.

## Install

```sh
pnpm add -D @bitsquare/nopy-cubes-core
```

Releases come from npmjs. A snapshot of every commit to the workspace's `main`
is on the Gitea registry instead, under the `main` tag:

```sh
pnpm add -D @bitsquare/nopy-cubes-core@main \
  --@bitsquare:registry=https://bitsandbytes.bitsquare.dev/api/packages/BitSquare/npm/
```

Point the **scope** at Gitea rather than setting a bare `registry=`: Gitea
serves `@bitsquare` only and does not proxy npmjs, so everything else must keep
resolving from there. Reading needs no token while the repository is public.

Then name it in `.nopyrc.json`:

```json
{
  "hosts": ["web-1"],
  "cubePackages": ["@bitsquare/nopy-cubes-core"]
}
```

`nopy` resolves the package from the directory of the config file that named it
and scans its `cubes/` directory exactly as it scans a `cubeDirs` entry. Nothing
has to be linked or copied.

## Or: as a git submodule

To skip the registry, add this repository to the project as a git submodule and
list its `cubes/` directory under `cubeDirs`:

```sh
git submodule add -b main https://github.com/bitsquare-dev/ansiblings-cubes.git ansiblings-cubes
```

```json
{
  "hosts": ["web-1"],
  "cubeDirs": ["./ansiblings-cubes/cubes"]
}
```

The project then runs whichever commit it has pinned, published or not. There
is nothing to install: the manifests import `@bitsquare/nopy-cubes` and `zod`,
and nopy (1.0.1 or later) supplies both when the directory has no
`node_modules` of its own.

Use one way or the other, not both. The same cube id from two sources aborts
the run, so a project switching to the submodule removes
`@bitsquare/nopy-cubes-core` from `cubePackages` and from `package.json`.

Clone such a project with `git clone --recurse-submodules`, or run
`git submodule update --init` in an existing clone. To move it to the newest
cubes, run `git submodule update --remote ansiblings-cubes` and commit the new
submodule pointer. To stay on what has been released instead, check out a
version tag and commit that pointer:

```sh
git -C ansiblings-cubes fetch --tags
git -C ansiblings-cubes checkout v1.0.2
git add ansiblings-cubes && git commit -m "ansiblings-cubes: v1.0.2"
```

The HTTPS URL lets anyone clone without credentials, CI runners included. To
push cube changes from a submodule checkout over SSH, give it an SSH push URL:
`git -C ansiblings-cubes remote set-url --push origin git@github.com:bitsquare-dev/ansiblings-cubes.git`.

## What is in it

| Area       | Cube ids                                                            |
| ---------- | ------------------------------------------------------------------- |
| admin      | `admin:diagnostics`, `admin:hostname`, `admin:locale`                |
| packages   | `apt:essentials`, `apt:install`                                      |
| hardening  | `armor:fail2ban`, `armor:ssh`, `armor:ufw`                           |
| web        | `caddy`, `caddy:spa`                                                 |
| source     | `git:clone`                                                          |
| networking | `net:tailscale`, `net:wifi:access-point`, `net:wifi:connection`      |
| runtimes   | `runtime:docker`, `runtime:nodevm`                                   |
| services   | `service:autostart`                                                  |
| ssh        | `ssh:authorize`, `ssh:keygen`, `ssh:keyman`                          |
| users      | `user:add`, `user:edit`, `user:pwdless-sudo`                         |

Run `nopy` and pick from the list, or `nopy -P` to print the pyinfra commands
without executing them. Each cube directory has its own `README.md`.

To write or change a cube, follow the `nopy-cubes` agent skill that ships in
[`@bitsquare/nopy-cubes`](https://www.npmjs.com/package/@bitsquare/nopy-cubes)
(`skills/nopy-cubes/`). It covers the contract, creating, modifying and
reviewing a cube, and the checks the loader does not run.

## Cube ids are global

An id such as `apt:essentials` is claimed repo-wide, not per bundle: two cubes
with the same id — whichever sources they came from — abort the run with an
error naming both. Prefix your own cubes distinctly if you also point
`cubeDirs` at a local tree.

## The bundle is read-only

Under pnpm the installed files are hardlinked into the global store, so a cube
that writes next to its own `deploy.py` corrupts that store for every project on
the machine. Cubes here write to `/tmp` or to the remote host, never to their
own directory.

## Where it is developed and released

This repository is the source. It is also checked out as the submodule
`packages/nopy-cubes-core` in the
[ansiblings](https://bitsandbytes.bitsquare.dev/BitSquare/ansiblings) workspace, which
is where `@bitsquare/nopy-cubes-core` is versioned and published from. A change
pushed here reaches npm when that workspace moves its submodule pointer and
releases. A project using the submodule gets it as soon as it updates its own
pointer.

Each release is tagged here as `v<version>`, on the commit whose files were
published, so `git tag` lists exactly the versions that are on npm. The
workspace's release script commits the version bump in this repository, tags
it and pushes both before it releases anything itself.

## License

MIT
