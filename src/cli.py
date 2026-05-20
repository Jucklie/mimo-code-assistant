import click
from rich.console import Console

from .generator import generate_code
from .reviewer import review_code
from .refactor import suggest_refactor

console = Console()


@click.group()
@click.version_option(version="0.1.0")
def main():
    """MiMo Code Assistant — AI-powered dev toolkit."""
    pass


@main.command()
@click.argument("prompt")
@click.option("--lang", "-l", default="python", help="Target language")
@click.option("--output", "-o", default=None, help="Output file path")
def gen(prompt: str, lang: str, output: str | None):
    """Generate code from a natural language prompt."""
    console.print(f"[bold blue]Generating {lang} code...[/]")
    result = generate_code(prompt, lang)

    if output:
        with open(output, "w") as f:
            f.write(result)
        console.print(f"[green]Written to {output}[/]")
    else:
        console.print(result)


@main.command()
@click.argument("filepath", type=click.Path(exists=True))
@click.option("--focus", "-f", default="all", help="Focus area: security|performance|style|all")
def review(filepath: str, focus: str):
    """Review code for issues and improvements."""
    console.print(f"[bold blue]Reviewing {filepath}...[/]")
    with open(filepath) as f:
        code = f.read()
    result = review_code(code, focus)
    console.print(result)


@main.command()
@click.argument("filepath", type=click.Path(exists=True))
@click.option("--pattern", "-p", default=None, help="Refactoring pattern to apply")
def refactor(filepath: str, pattern: str | None):
    """Suggest refactoring improvements."""
    console.print(f"[bold blue]Analyzing {filepath}...[/]")
    with open(filepath) as f:
        code = f.read()
    result = suggest_refactor(code, pattern)
    console.print(result)


if __name__ == "__main__":
    main()
