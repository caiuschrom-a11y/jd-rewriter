"""jd-rewriter CLI."""

from __future__ import annotations

from pathlib import Path

import click

from .rewrite import rewrite


@click.group()
def cli() -> None:
    """Job description rewriter."""


@cli.command()
@click.argument("jd_file", type=click.Path(exists=True, path_type=Path))
@click.option("--level", default="mid", show_default=True)
@click.option("--voice", default="")
@click.option("--out", type=click.Path(path_type=Path), required=True)
def fix(jd_file: Path, level: str, voice: str, out: Path) -> None:
    """Rewrite a JD."""
    text = jd_file.read_text(encoding="utf-8")
    r = rewrite(jd_text=text, role_level=level, company_voice=voice)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        f"# Rewritten JD\n\n{r.rewritten}\n\n## Issues fixed\n\n"
        + "\n".join(f"- {i}" for i in r.issues_fixed),
        encoding="utf-8",
    )
    click.echo(f"wrote {out} ({len(r.issues_fixed)} issues fixed)")


if __name__ == "__main__":
    cli()
