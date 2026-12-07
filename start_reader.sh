#!/usr/bin/env bash
# Future OS Report Reader Portal Launcher
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR/portal"
PORT=${PORT:-3000}
echo "🚀 Starting Future OS Report Reader Portal on http://localhost:$PORT..."
npm start
