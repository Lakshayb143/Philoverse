from pathlib import Path

import click

from philosopher_agents.application import LongTermMemoryCreator
from philosopher_agents.config import settings
from philosopher_agents.domain.philosopher import PhilosopherData

@click.command()
@click.option(
    "--metadata-file",
    type=click.Path(exists=True, path_type=Path),
    default=settings.EXTRACTION_META_DATA_FILE_PATH,
    help="Path to the philosophers extraction metadata JSON file.",
)
def main(metadata_file : Path) -> None:
    """
    CLI command to create long-term memory for philosophers.

    Args:
        metadata_file: Path to the philosophers extraction metadata JSON file.

    """
    philosophers = PhilosopherData.from_json(metadata_file)

    long_term_memory_creator = LongTermMemoryCreator.build_from_settings()

    long_term_memory_creator(philosophers)


if __name__ == "__main__":
    main()

