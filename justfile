set dotenv-load

# Show just list
[group('UI')]
_show_just:
  @just --list


# Delete virtual environment
[group('dev')]
clear:
  rm -rf .venv

# Sync virtual environment
[group('dev')]
sync: clear
  uv sync

# Show dependeny info
[group('dev')]
info:
  uv tree

# Run tests
[group('dev')]
test:
  uv run pytest


# Build the project
[group('deploy')]
build:
  uv build

# Start the project
[group('deploy')]
start:
  uv run bot
