#!/bin/sh
set -eu

if ! command -v copilot >/dev/null 2>&1; then
    printf '%s\n' 'Install GitHub Copilot CLI before running this example.' >&2
    exit 127
fi
if [ -z "${THEROUTER_API_KEY:-}" ]; then
    printf '%s\n' 'Set THEROUTER_API_KEY to your workspace API key first.' >&2
    exit 2
fi

work_dir=$(mktemp -d "${TMPDIR:-/tmp}/therouter-copilot.XXXXXXXX")
trap 'rm -rf -- "$work_dir"' EXIT
trap 'exit 1' HUP INT TERM
mkdir "$work_dir/workspace" "$work_dir/tmp"
cd "$work_dir/workspace"

export TMPDIR="$work_dir/tmp"
export COPILOT_HOME="$work_dir/config"
export COPILOT_OFFLINE=true
export COPILOT_PROVIDER_TYPE=openai
export COPILOT_PROVIDER_BASE_URL=https://api.therouter.ai/v1
export COPILOT_PROVIDER_API_KEY="$THEROUTER_API_KEY"
export COPILOT_MODEL="${1:-openai/gpt-4o-mini}"

copilot --silent --no-auto-update --disable-builtin-mcps \
    --no-custom-instructions --available-tools=none \
    --prompt 'Reply with exactly OK. Do not call any tools.'
