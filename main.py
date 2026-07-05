"""
main.py — SafeVoice entry point.

Bootstraps config/logging, then starts the SafeVoice setup CLI
which guides the user through configuration and launches the
continuous distress detection daemon.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from core.config import setup_logging
from core.safevoice_engine import SafeVoiceEngine
from interface.cli_interface import SafeVoiceCLI


def main() -> None:
    setup_logging()
    engine = SafeVoiceEngine()
    cli = SafeVoiceCLI(engine)
    cli.run()


if __name__ == "__main__":
    main()
