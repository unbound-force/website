#!/usr/bin/env python3
"""Check the website's reference docs against a uf release.

Compares what a built `uf` binary and the uf repository (checked out at the
same release tag) actually ship against what the site documents:

  commands       every `uf` command and subcommand has a section or table row
                 in the CLI reference, and every documented one still exists
  flags          every flag in the CLI reference, and in the per-command pages
                 (sandbox, gateway), exists on that command; flags the command
                 has but its flag table leaves out are warnings
  config         the sections `uf config init` writes match the
                 Configuration Sections table
  slash          every slash command named in the docs or blog is one that `uf init`
                 or the uf repository's own .opencode/commands provides
  changelog      the release's version has a changelog entry, and any "This
                 page reflects `uf` vX" banner names that release
  dewey          with --dewey-version, any "This page reflects Dewey vX"
                 banner names that Dewey release, so a new Dewey release flags
                 the version-specific pages for review. Mismatches are
                 warnings: re-checking a Dewey page is review work, not a
                 reason to fail unrelated PRs. Finding no banner at all is
                 also a warning, so a reworded banner can't pass silently

No LLM, no network. Exit status is 1 when any check reports an error, and 2
when uf itself fails (the failing command and its output are printed).

Usage:
  python3 -I scripts/check-reference.py --uf PATH/TO/uf --uf-repo PATH/TO/uf-checkout \
      [--dewey-version X.Y.Z] [--site .]
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

CLI_DOC = "content/docs/reference/cli.md"
CONFIG_DOC = "content/docs/reference/config.md"
CHANGELOG_DOC = "content/docs/changelog/_index.md"

# Pages that document one command in depth, by `### <cmd> <sub>` heading.
COMMAND_PAGES = {
    "content/docs/reference/sandbox.md": "sandbox",
    "content/docs/reference/gateway.md": "gateway",
}
# Cobra's own commands, and `version` (the Overview covers `--version`); not
# held to having a section.
SKIP_COMMANDS = {"help", "completion"}
UNSECTIONED_OK = {"version"}
# Config sections the latest release still writes but uf has already
# removed on main, so the site leaves them out. Each entry says why; the
# check warns once a release no longer writes it, so the entry can go.
CONFIG_RETIRED: dict[str, str] = {}
# Docs folders where command names are historical or forward-looking, not
# claims about the current release.
SLASH_SKIP_DIRS = ("content/docs/changelog/", "content/docs/roadmap/")


@dataclass
class Finding:
    check: str
    level: str  # "error" or "warn"
    where: str
    message: str


@dataclass
class Command:
    path: tuple[str, ...]
    flags: set[str] = field(default_factory=set)
    children: list["Command"] = field(default_factory=list)


# ---------------------------------------------------------------- uf release


class UfFailed(Exception):
    pass


# uf runs with a throwaway HOME, so it neither reads nor writes the
# caller's user config; main() sets it.
UF_HOME = ""


def run(argv: list[str], cwd: str | None = None) -> str:
    env = {"PATH": "/usr/bin:/bin", "HOME": UF_HOME or tempfile.gettempdir(), "NO_COLOR": "1"}
    out = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=60)
    if out.returncode != 0:
        raise UfFailed(f"`{' '.join(argv)}` exited {out.returncode}:\n{(out.stderr or out.stdout).strip()}")
    return out.stdout + out.stderr


def help_section(text: str, title: str) -> list[str]:
    lines, inside = [], False
    for line in text.splitlines():
        if line.strip() == title:
            inside = True
            continue
        if inside:
            if not line.strip():
                break
            lines.append(line)
    return lines


def load_command(uf: str, path: tuple[str, ...]) -> Command:
    text = run([uf, *path, "--help"])
    cmd = Command(path)
    for line in help_section(text, "Flags:"):
        m = re.match(r"\s+(?:-\w, )?--([\w-]+)", line)
        if m and m.group(1) != "help":
            cmd.flags.add(m.group(1))
    for line in help_section(text, "Available Commands:"):
        name = line.split()[0]
        if name not in SKIP_COMMANDS:
            cmd.children.append(load_command(uf, path + (name,)))
    return cmd


def walk(cmd: Command):
    yield cmd
    for child in cmd.children:
        yield from walk(child)


def uf_version(uf: str) -> str | None:
    m = re.search(r"version v?(\d+\.\d+\.\d+)", run([uf, "--version"]))
    return m.group(1) if m else None


def shipped_slash_commands(uf: str, uf_repo: Path) -> set[str]:
    names = set()
    with tempfile.TemporaryDirectory() as tmp:
        run(["git", "init", "-q", tmp])
        run([uf, "init"], cwd=tmp)
        names |= {p.stem for p in Path(tmp, ".opencode/commands").glob("*.md")}
    names |= {p.stem for p in (uf_repo / ".opencode/commands").glob("*.md")}
    return names


def shipped_config_sections(uf: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        run([uf, "config", "init", "--dir", tmp])
        text = Path(tmp, ".uf/config.yaml").read_text()
    return re.findall(r"^#? ?([a-z_]+):\s*$", text, re.M)


# ---------------------------------------------------------------- markdown


@dataclass
class Section:
    level: int
    title: str
    start: int  # 1-based line of the heading
    lines: list[str]


def sections(text: str) -> list[Section]:
    out: list[Section] = []
    fence = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"(#{2,4}) (.+?)\s*$", line)
        if m:
            out.append(Section(len(m.group(1)), m.group(2), n, []))
        elif out:
            out[-1].lines.append(line)
    return out


def table_rows(lines: list[str]) -> list[list[str]]:
    rows = []
    for line in lines:
        if line.startswith("|") and not re.match(r"\|\s*-", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def code_names(cell: str) -> list[str]:
    return re.findall(r"`([^`]+)`", cell)


# ---------------------------------------------------------------- checks


def check_cli(site: Path, root: Command) -> list[Finding]:
    findings: list[Finding] = []
    doc = site / CLI_DOC
    secs = sections(doc.read_text())
    # The CLI part ends where the slash-command reference begins.
    cut = next((i for i, s in enumerate(secs) if s.title.startswith("OpenCode Slash")), len(secs))
    secs = secs[:cut]

    commands = {c.path: c for c in walk(root) if c.path}
    top = {c.path[0]: c for c in root.children}

    # Group every section under its top-level command (## heading).
    groups: dict[str, list[Section]] = {}
    current = None
    for s in secs:
        if s.level == 2:
            current = s.title.strip("`")
            groups[current] = []
        if current is not None:
            groups[current].append(s)

    for name in groups:
        if name in ("Overview", "See Also"):
            continue
        if name not in top:
            findings.append(Finding("commands", "error", f"{CLI_DOC}:{groups[name][0].start}",
                                    f"documents `uf {name}`, which the release does not have"))
    for name in top:
        if name not in groups and name not in UNSECTIONED_OK:
            findings.append(Finding("commands", "error", CLI_DOC,
                                    f"`uf {name}` ({' '.join(sorted(top[name].flags)) or 'no flags'}) has no section"))

    for name, group in groups.items():
        cmd = top.get(name)
        if cmd is None:
            continue
        subtree = list(walk(cmd))
        documented_subs: set[str] = set()
        for s in group:
            title = s.title.strip("`")
            if title.startswith(name + " "):
                documented_subs.add(title[len(name) + 1:])
            for row in table_rows(s.lines):
                if row and row[0].lower().strip("*") in ("subcommand", "command"):
                    continue
                first = code_names(row[0]) if row else []
                if first and not first[0].startswith("-") and s.title in ("Subcommands", "Commands"):
                    documented_subs.add(first[0].split()[0])
        for child in cmd.children:
            sub = child.path[-1]
            if sub not in documented_subs:
                findings.append(Finding("commands", "error", f"{CLI_DOC}:{group[0].start}",
                                        f"`uf {name} {sub}` is not listed in the `{name}` section"))
        for sub in sorted(documented_subs):
            if (name, sub) not in commands:
                findings.append(Finding("commands", "error", f"{CLI_DOC}:{group[0].start}",
                                        f"lists `uf {name} {sub}`, which the release does not have"))

        # A leaf command with flags but no flag table anywhere in its section.
        if not cmd.children and cmd.flags and not any(
            re.search(r"`-", row[0]) for s in group for row in table_rows(s.lines) if row
        ):
            findings.append(Finding("flags", "warn", f"{CLI_DOC}:{group[0].start}",
                                    f"`uf {name}` has flags ({', '.join('--' + f for f in sorted(cmd.flags))}) but its section has no flag table"))

        # Flags: a flag table belongs to the command its section names; under
        # the top-level heading or a non-command subsection it covers the
        # whole subtree.
        for s in group:
            title = s.title.strip("`")
            owner = cmd
            if title.startswith(name + " ") and (name, title[len(name) + 1:]) in commands:
                owner = commands[(name, title[len(name) + 1:])]
            scope = [owner] if owner is not cmd else subtree
            known = set().union(*(c.flags for c in scope))
            table_flags = []
            for n, line in enumerate(s.lines, s.start + 1):
                row = table_rows([line])
                if not row:
                    continue
                for token in code_names(row[0][0]):
                    for flag in re.findall(r"--([\w-]+)", token):
                        table_flags.append(flag)
                        if flag != "help" and flag not in known:
                            findings.append(Finding("flags", "error", f"{CLI_DOC}:{n}",
                                                    f"documents `--{flag}` for `uf {' '.join(owner.path)}`, which does not have it"))
            # Missing flags only where this section owns a flag table for
            # exactly one command, so subtree summaries are not held to it.
            if table_flags and len(scope) == 1:
                for flag in sorted(owner.flags - set(table_flags) - {"version"}):
                    findings.append(Finding("flags", "warn", f"{CLI_DOC}:{s.start}",
                                            f"`uf {' '.join(owner.path)} --{flag}` is not in the flag table"))
    return findings


def check_command_pages(site: Path, root: Command) -> list[Finding]:
    """Check the flag tables on a command's own reference page.

    Each `### <cmd> <sub>` heading owns the flag table under it, and
    `### <cmd> (...)` owns the bare command's table.
    """
    findings: list[Finding] = []
    commands = {c.path: c for c in walk(root) if c.path}
    for rel, name in COMMAND_PAGES.items():
        cmd = commands.get((name,))
        if cmd is None:
            findings.append(Finding("flags", "error", rel, f"is the page for `uf {name}`, which the release does not have"))
            continue
        headed: set[str] = set()
        for s in sections((site / rel).read_text()):
            m = re.match(rf"`?{re.escape(name)}(?: ([a-z][\w-]*)| \(.*\))?`?$", s.title)
            if not m or s.level < 3:
                continue
            owner = cmd
            if m.group(1):
                headed.add(m.group(1))
                owner = commands.get((name, m.group(1)))
                if owner is None:
                    findings.append(Finding("commands", "error", f"{rel}:{s.start}",
                                            f"documents `uf {name} {m.group(1)}`, which the release does not have"))
                    continue
            table_flags = []
            for n, line in enumerate(s.lines, s.start + 1):
                row = table_rows([line])
                if not row:
                    continue
                for flag in re.findall(r"--([\w-]+)", " ".join(code_names(row[0][0]))):
                    table_flags.append(flag)
                    if flag != "help" and flag not in owner.flags:
                        findings.append(Finding("flags", "error", f"{rel}:{n}",
                                                f"documents `--{flag}` for `uf {' '.join(owner.path)}`, which does not have it"))
            if table_flags:
                for flag in sorted(owner.flags - set(table_flags)):
                    findings.append(Finding("flags", "warn", f"{rel}:{s.start}",
                                            f"`uf {' '.join(owner.path)} --{flag}` is not in the flag table"))
        for child in cmd.children:
            if child.path[-1] not in headed:
                findings.append(Finding("commands", "warn", rel,
                                        f"has no `### {name} {child.path[-1]}` section"))
    return findings


def check_config(site: Path, shipped: list[str]) -> list[Finding]:
    findings = []
    text = (site / CONFIG_DOC).read_text()
    documented = {}
    for n, line in enumerate(text.splitlines(), 1):
        m = re.match(r"\|\s*\*\*([a-z_]+)\*\*\s*\|", line)
        if m:
            documented[m.group(1)] = n
    for name, why in CONFIG_RETIRED.items():
        if name not in shipped:
            findings.append(Finding("config", "warn", "scripts/check-reference.py",
                                    f"CONFIG_RETIRED lists `{name}` ({why}), but the release no longer writes it; drop the entry"))
    for name in shipped:
        if name not in documented and name not in CONFIG_RETIRED:
            findings.append(Finding("config", "error", CONFIG_DOC,
                                    f"`uf config init` writes a `{name}` section that the sections table leaves out"))
    for name, n in documented.items():
        if name not in shipped:
            findings.append(Finding("config", "error", f"{CONFIG_DOC}:{n}",
                                    f"documents a `{name}` section that `uf config init` does not write"))
    return findings


# A slash command starts a line, a code span, or a word, and is not part
# of a path (`/docs/foo`) or a URL.
SLASH_RE = re.compile(r"(?:^|(?<=[\s`(]))/([a-z][a-z0-9._:-]*[a-z0-9])(?=[`\s\]\[<()\",;]|[.:](?:\s|$)|$)")


def check_slash(site: Path, shipped: set[str]) -> list[Finding]:
    findings = []
    files = (sorted(site.glob("content/docs/**/*.md")) + sorted(site.glob("content/blog/**/*.md"))
             + sorted(site.glob("layouts/**/*.html")))
    for f in files:
        rel = f.relative_to(site).as_posix()
        if rel.startswith(SLASH_SKIP_DIRS):
            continue
        for n, line in enumerate(f.read_text().splitlines(), 1):
            for m in SLASH_RE.finditer(line):
                name = m.group(1)
                if "/" in name or name in shipped or name.replace(":", "-") in shipped:
                    continue
                hint = f"; did you mean `/uf.{name}`?" if f"uf.{name}" in shipped else ""
                findings.append(Finding("slash", "error", f"{rel}:{n}",
                                        f"`/{name}` is not a shipped slash command{hint}"))
    return findings


def check_changelog(site: Path, version: str | None) -> list[Finding]:
    if not version:
        # Without a version the changelog and banner checks cannot gate, so
        # this is an error: the build likely lost its `-X main.version`.
        return [Finding("changelog", "error", CHANGELOG_DOC, "could not read the release version from `uf --version`")]
    findings = []
    text = (site / CHANGELOG_DOC).read_text()
    if not re.search(rf"^## v?{re.escape(version)}\b", text, re.M):
        findings.append(Finding("changelog", "error", CHANGELOG_DOC, f"has no entry for v{version}"))
    # A "This page reflects `uf` vX" banner must name the release.
    for f in sorted(site.glob("content/docs/**/*.md")):
        for n, line in enumerate(f.read_text().splitlines(), 1):
            m = re.search(r"reflects `uf` v(\d+\.\d+\.\d+)", line)
            if m and m.group(1) != version:
                findings.append(Finding("changelog", "error", f"{f.relative_to(site).as_posix()}:{n}",
                                        f"says it reflects uf v{m.group(1)}, not v{version}"))
    return findings


def check_dewey(site: Path, version: str | None) -> list[Finding]:
    # Without a Dewey version there is nothing to compare: skip, not fail,
    # so local runs need only the uf build.
    if not version:
        return []
    findings = []
    banners = 0
    for f in sorted(site.glob("content/docs/**/*.md")):
        for n, line in enumerate(f.read_text().splitlines(), 1):
            m = re.search(r"reflects Dewey v(\d+\.\d+\.\d+)", line)
            if not m:
                continue
            banners += 1
            if m.group(1) != version:
                findings.append(Finding("dewey", "warn", f"{f.relative_to(site).as_posix()}:{n}",
                                        f"says it reflects Dewey v{m.group(1)}, not v{version}; "
                                        "re-check the page's version-specific claims, then update the banner"))
    if banners == 0:
        findings.append(Finding("dewey", "warn", "content/docs",
                                'no "This page reflects Dewey vX.Y.Z" banner found; if a banner was '
                                "reworded, update the pattern in check_dewey"))
    return findings


# ---------------------------------------------------------------- main


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--uf", required=True, help="built uf binary for the release under test")
    ap.add_argument("--uf-repo", required=True, type=Path, help="uf checkout at the same release tag")
    ap.add_argument("--dewey-version", help="latest Dewey release, X.Y.Z (enables the dewey check)")
    ap.add_argument("--site", default=".", type=Path, help="website checkout (default: .)")
    args = ap.parse_args()
    dewey_version = (args.dewey_version or "").removeprefix("v") or None
    if dewey_version and not re.fullmatch(r"\d+\.\d+\.\d+", dewey_version):
        ap.error(f"--dewey-version must be X.Y.Z, got {args.dewey_version!r}")

    global UF_HOME
    with tempfile.TemporaryDirectory() as home:
        UF_HOME = home
        try:
            version = uf_version(args.uf)
            root = load_command(args.uf, ())
            config = shipped_config_sections(args.uf)
            slash = shipped_slash_commands(args.uf, args.uf_repo)
        except (UfFailed, OSError) as e:
            print(f"Reference check could not read the release: {e}", file=sys.stderr)
            return 2
    findings = (
        check_cli(args.site, root)
        + check_command_pages(args.site, root)
        + check_config(args.site, config)
        + check_slash(args.site, slash)
        + check_changelog(args.site, version)
        + check_dewey(args.site, dewey_version)
    )

    print(f"Reference check against uf v{version or '?'}")
    checks = ["commands", "flags", "config", "slash", "changelog"] + (["dewey"] if dewey_version else [])
    for check in checks:
        group = [f for f in findings if f.check == check]
        errors = sum(f.level == "error" for f in group)
        print(f"\n{check}: {errors} error(s), {len(group) - errors} warning(s)")
        for f in group:
            print(f"  {f.level.upper():5} {f.where}: {f.message}")
    return 1 if any(f.level == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
