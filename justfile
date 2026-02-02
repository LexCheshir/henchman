set dotenv-load


# Show just list
[group('UI')]
_show_just:
  @just --list

# Show help message (und build project just because)
[group('UI')]
help:
  uv run help
  

# Show dependeny info
[group('utils')]
info:
  uv tree

# Get id for login from env variable
[group('utils')]
twitch_id:
  uv run cred_bot

# Generate requirements files
[group('utils')]
gen_req:
  uv export -o requirements.txt --all-extras --no-dev --no-hashes
  uv export -o dev_requirements.txt --all-extras --no-hashes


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
  uv sync --all-extras

# Run tests
[group('dev')]
test:
  uv run pytest


# Build the project
[group('deploy')]
build:
  uv build --all-extras

# Start the project
[group('deploy')]
start:
  uv run bot --all-extras
