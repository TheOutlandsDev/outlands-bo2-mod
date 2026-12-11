#!/usr/bin/env python3
"""Restart only the idle Outlands game container and verify native recovery."""

import argparse
from datetime import datetime, timezone
import fcntl
import gzip
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from portal.portal import ANSI, MARKER, parse_snapshot

CONTAINER = "outlands-t6-t6-1"
IDLE_SECONDS = 300
MAX_SAMPLE_GAP = 75
FRESH_SECONDS = 12
SAMPLE_GAP = 15
MAX_BACKUP_KIB = 65536
CONFIG = "plutonium/storage/t6/outlands_t6.cfg"
BACKUP_PATHS = (
    CONFIG,
    "plutonium/storage/t6/outlands_rotation.json",
    "plutonium/storage/t6/gamesettings",
    "plutonium/storage/t6/plutonium",
    "private/rotation.json",
)
INFO_QUERY = r"""
import json, os, socket
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
    sock.settimeout(2)
    port = int(os.environ.get('T6_PORT', '4977'))
    sock.connect(('127.0.0.1', port))
    sock.send(bytes.fromhex('ffffffff') + b'getinfo outlands_maintenance')
    header, payload = sock.recv(16384).split(b'\n', 1)
    if header != bytes.fromhex('ffffffff') + b'infoResponse':
        raise ValueError('Invalid native query response')
    fields = payload.rstrip(b'\x00\n').decode(errors='replace').split('\\')[1:]
    values = dict(zip(fields[::2], fields[1::2]))
    print(json.dumps([values['mapname'], values['gametype'], int(values['clients'])]))
"""
BACKUP_COMMAND = r"""
set -eu
limit=$1
shift
cd /data
test -f "$1"
files=''
for path do
    if [ -e "$path" ]; then files="$files $path"; fi
done
# Only fixed, whitespace-free paths are passed by the host.
size=$(du -skc $files | tail -n1 | cut -f1)
test "$size" -le "$limit"
exec tar -czf - $files
"""


class MaintenanceError(Exception):
    pass


def docker(*args, timeout=20, output=None):
    stdout = subprocess.PIPE if output is None else output
    result = subprocess.run(
        ["bash", str(ROOT / "hosting/docker.sh"), *args],
        stdout=stdout, stderr=subprocess.PIPE, timeout=timeout,
    )
    if result.returncode:
        raise MaintenanceError("Docker " + args[0] + " failed")
    return result


def now():
    return time.time()


def timestamp(raw):
    return datetime.fromisoformat(raw.replace("Z", "+00:00")).timestamp()


def instance(target=CONTAINER):
    template = ('{{.Id}} {{index .Config.Labels "com.docker.compose.project"}} '
                '{{index .Config.Labels "com.docker.compose.service"}} '
                '{{.State.StartedAt}} {{.State.Running}} '
                '{{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}')
    container, project, service, started, running, health = docker(
        "inspect", "--format", template, target,
    ).stdout.decode().split()
    if project != "outlands-t6" or service != "t6" or not re.fullmatch(r"[0-9a-f]{64}", container):
        raise MaintenanceError("Unexpected game container identity")
    return container, timestamp(started), running == "true", health


def parse_samples(raw, earliest, observed_at):
    samples = []
    for line in raw.splitlines():
        stamp, _, record = ANSI.sub("", line).partition(" ")
        if not record.startswith(MARKER):
            continue
        try:
            captured = timestamp(stamp)
        except ValueError:
            continue
        if not earliest <= captured <= observed_at:
            continue
        map_id = record[len(MARKER):].split("|", 1)[0]
        if not re.fullmatch(r"mp_[a-z0-9_]+", map_id):
            continue
        match = parse_snapshot(record, {map_id: map_id})
        if match:
            samples.append((captured, match))
    return sorted(samples, key=lambda row: row[0])


def samples_since(container, earliest):
    since = datetime.fromtimestamp(earliest, timezone.utc).isoformat()
    log = docker("logs", "--timestamps", "--since", since, "--tail", "16000", container)
    return parse_samples((log.stdout + b"\n" + log.stderr).decode(errors="replace"), earliest, now())


def idle_match(samples, observed_at):
    if not samples or observed_at - samples[-1][0] > FRESH_SECONDS:
        return None
    cutoff = observed_at - IDLE_SECONDS
    # Include the last observation at or before the start of the idle window.
    anchor = next((i for i in range(len(samples) - 1, -1, -1) if samples[i][0] <= cutoff), None)
    if anchor is None:
        return None
    window = samples[anchor:]
    if any(match["humans"] for _, match in window):
        return None
    for (before, first), (after, last) in zip(window, window[1:]):
        transition = (first["map"], first["mode"]) != (last["map"], last["mode"])
        if after - before > (MAX_SAMPLE_GAP if transition else SAMPLE_GAP):
            return None
    if window[-1][1]["state"] != "playing" or window[-1][1]["clock"] <= window[-2][1]["clock"]:
        return None
    return window[-1][1]


def query_matches(container, match):
    reply = json.loads(docker("exec", container, "python3", "-c", INFO_QUERY).stdout)
    return reply == [match["map"], match["mode"], match["humans"] + match["bots"]]


def backup(container, state_dir):
    with tempfile.NamedTemporaryFile(dir=state_dir, delete=False) as handle:
        candidate = Path(handle.name)
        try:
            docker("exec", container, "sh", "-c", BACKUP_COMMAND, "sh",
                   str(MAX_BACKUP_KIB), *BACKUP_PATHS, timeout=60, output=handle)
            handle.flush()
            with tarfile.open(candidate, "r:gz") as archive:
                if not archive.getmember(CONFIG).isfile():
                    raise MaintenanceError("Recovery snapshot is missing the game configuration")
            # Read through the gzip footer to verify the whole archive.
            with gzip.open(candidate) as stream, open(os.devnull, "wb") as sink:
                shutil.copyfileobj(stream, sink)
            os.fsync(handle.fileno())
            candidate.replace(state_dir / "pre-restart.tar.gz")
        finally:
            candidate.unlink(missing_ok=True)


def safe_to_restart(expected):
    container, started, running, health = instance(expected[0])
    if (container, started) != expected or not running or health != "healthy":
        return False
    earliest = max(started, now() - IDLE_SECONDS - MAX_SAMPLE_GAP)
    samples = samples_since(container, earliest)
    match = idle_match(samples, now())
    return bool(match and query_matches(container, match) and now() - samples[-1][0] <= FRESH_SECONDS)


def verify_recovery(container, previous_start):
    deadline = time.monotonic() + 150
    while time.monotonic() < deadline:
        try:
            _, started, running, health = instance(container)
            if started > previous_start and running and health == "healthy":
                records = samples_since(container, started)
                if len(records) >= 2:
                    first, last = records[-2:]
                    advancing = last[1]["clock"] > first[1]["clock"]
                    if advancing and now() - last[0] <= FRESH_SECONDS and query_matches(container, last[1]):
                        return True
        except (MaintenanceError, subprocess.TimeoutExpired, ValueError):
            pass
        time.sleep(5)
    return False


def run(apply, state_dir):
    container, started, running, health = instance()
    if not running or health != "healthy" or not safe_to_restart((container, started)):
        print("Skipped: five minutes of idle play could not be confirmed.")
        return
    if not apply:
        print("Check passed: game is eligible for idle maintenance.")
        return
    backup(container, state_dir)
    if not safe_to_restart((container, started)):
        print("Skipped: game or occupancy changed during the recovery snapshot.")
        return
    docker("restart", "--time", "30", container, timeout=70)
    print("Restart requested for the game container. Checking native recovery.", flush=True)
    if not verify_recovery(container, started):
        raise MaintenanceError("Post-restart health, game query or advancing telemetry could not be verified")
    print("Restart verified: Docker healthy, game query responsive and native telemetry advancing.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="permit the guarded restart")
    parser.add_argument("--state-dir", type=Path, default=os.environ.get("STATE_DIRECTORY"),
                        help="private recovery directory, required with --apply")
    args = parser.parse_args()
    try:
        if args.apply:
            if args.state_dir is None:
                parser.error("--apply requires --state-dir or a systemd StateDirectory")
            args.state_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
            status = args.state_dir.stat()
            if args.state_dir.is_symlink() or status.st_uid != os.getuid() or status.st_mode & 0o077:
                raise MaintenanceError("Recovery directory must be private and owned by this account")
            fd = os.open(args.state_dir / "restart.lock", os.O_CREAT | os.O_WRONLY | os.O_NOFOLLOW, 0o600)
            with os.fdopen(fd, "w") as lock:
                try:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    print("Skipped: maintenance is already running.")
                    return 0
                run(True, args.state_dir)
        else:
            run(False, None)
    except MaintenanceError as error:
        print(str(error), file=sys.stderr)
        return 1
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, tarfile.TarError):
        print("Maintenance failed while reading game state, taking a snapshot or verifying recovery.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
