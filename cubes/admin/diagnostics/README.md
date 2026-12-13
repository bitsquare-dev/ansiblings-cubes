# admin:diagnostics

**Diagnostic tools for server administration**

## Purpose

Installs the interactive tools you reach for when a server is slow or full:
what is using the disk, and what is using the CPU and memory.

## What this cube does

1. Installs `ncdu` (disk usage by directory) and `htop` (processes, CPU and
   memory) with apt, refreshing the package index first when `UPDATE` is set.

## Configuration

| Variable | Type    | Default | Secret | Description                                      |
| -------- | ------- | ------- | ------ | ------------------------------------------------ |
| `UPDATE` | boolean | `false` | no     | Refresh the apt package index before installing |

## Dependencies

None.

## Notes

- Re-running changes nothing once both packages are installed. With `UPDATE`
  set, every run refreshes the package index.
- On a host whose package index was never populated (a fresh container image,
  for example), set `UPDATE` or the install cannot find the packages.
