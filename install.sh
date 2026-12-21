#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/phaneendra2429/gtm_skills.git"
TOOL=""

usage() {
  cat <<'EOF'
0-to-1,000 Customer GTM Agency — Installer

Usage:
  curl -fsSL https://raw.githubusercontent.com/phaneendra2429/gtm_skills/main/install.sh | bash
  curl -fsSL https://raw.githubusercontent.com/phaneendra2429/gtm_skills/main/install.sh | bash -s -- --tool <antigravity|claude|codex|cursor>

Options:
  --tool <name>   Target AI coding tool: antigravity, claude, codex, cursor
  -h, --help      Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --tool)
      TOOL="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage
      exit 1
      ;;
  esac
done

if ! command -v git >/dev/null 2>&1; then
  echo "Error: git is required but not installed." >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1 && ! command -v python >/dev/null 2>&1; then
  echo "Warning: Python 3 was not found in PATH. Some helper scripts require Python 3." >&2
fi

if [[ -z "$TOOL" ]]; then
  if [[ -d "$HOME/.gemini" ]]; then
    TOOL="antigravity"
  elif [[ -d "$HOME/.claude" ]]; then
    TOOL="claude"
  elif [[ -d "$HOME/.codex" ]]; then
    TOOL="codex"
  elif [[ -d ".cursor" ]]; then
    TOOL="cursor"
  else
    TOOL="antigravity"
  fi
fi

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Installing 0-to-1,000 GTM Agency for '$TOOL'..."
git clone --depth 1 --quiet "$REPO_URL" "$TMP_DIR/gtm_skills"

case "$TOOL" in
  antigravity)
    TARGET="$HOME/.gemini/config/plugins/gtm-agency"
    rm -rf "$TARGET"
    mkdir -p "$(dirname "$TARGET")"
    cp -r "$TMP_DIR/gtm_skills" "$TARGET"
    rm -rf "$TARGET/.git"
    echo "Installed plugin to $TARGET"
    ;;
  claude)
    mkdir -p "$HOME/.claude/skills" "$HOME/.claude/agents"
    cp -r "$TMP_DIR/gtm_skills/skills/"* "$HOME/.claude/skills/"
    cp "$TMP_DIR/gtm_skills/agents/"*.md "$HOME/.claude/agents/"
    echo "Installed skills to $HOME/.claude/skills and agents to $HOME/.claude/agents"
    ;;
  codex)
    mkdir -p "$HOME/.codex/skills"
    cp -r "$TMP_DIR/gtm_skills/skills/"* "$HOME/.codex/skills/"
    echo "Installed skills to $HOME/.codex/skills"
    ;;
  cursor)
    mkdir -p ".agents/skills"
    cp -r "$TMP_DIR/gtm_skills/skills/"* ".agents/skills/"
    echo "Installed skills to ./.agents/skills"
    ;;
  *)
    echo "Error: unsupported tool '$TOOL'. Choose one of: antigravity, claude, codex, cursor." >&2
    exit 1
    ;;
esac

echo ""
echo "Done! Open your product folder and tell your AI agent:"
echo '  "Run a 0-to-1,000 GTM plan for my product. Start by interviewing me."'
