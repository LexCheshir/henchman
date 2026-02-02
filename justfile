set dotenv-load

# Show just list
[group('UI')]
_show_just:
  @just --list


# Show help message (und build project just because)
[group('UI')]
help:
  uv run help


# Delete tmp files (env, db, etc)
[group('dev')]
clear:
  rm -rf .venv
  rm -f tokens.db
  rm -f tokens.db-shm
  rm -f tokens.db-wal

# Sync virtual environment
[group('dev')]
sync:
  uv sync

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


# Show dependeny info
[group('utils')]
info:
  uv tree

# Get id for login from env variable
[group('utils')]
twitch_id:
  uv run cred_bot
