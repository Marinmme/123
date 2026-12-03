#!/usr/bin/env bash
# PreToolUse hook: chan "git commit" neu phan staged co dau hieu bi mat.
# Exit 2 = chan lenh, stderr gui ve cho Claude.
input="$(cat)"
cmd="$(printf '%s' "$input" | jq -r '.tool_input.command // empty' 2>/dev/null)"
case "$cmd" in
  *"git commit"*|*"git "*" commit"*) ;;
  *) exit 0 ;;
esac

cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

# File cam commit
bad_files="$(git diff --cached --name-only | grep -Ei '(^|/)(\.env(\..*)?|.*\.pem|.*\.key|.*\.p12|id_rsa.*|secrets?/.*|credentials.*\.json|\.claude/settings\.local\.json)$' | grep -v '\.env\.example$')"
# Noi dung nghi la bi mat (bo qua chinh file hook nay)
pattern='(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(api[_-]?key|secret|token|passw(or)?d)[[:space:]]*[:=][[:space:]]*["'"'"'][^"'"'"']{8,})'
bad_lines="$(git diff --cached -U0 -- . ':(exclude).claude/hooks/chan-bi-mat.sh' | grep -E '^\+' | grep -Eio "$pattern" | head -5)"

if [ -n "$bad_files" ] || [ -n "$bad_lines" ]; then
  {
    echo "CHẶN COMMIT: phát hiện dấu hiệu bí mật trong phần đã stage."
    [ -n "$bad_files" ] && echo "File cấm: $bad_files"
    [ -n "$bad_lines" ] && echo "Nội dung nghi ngờ (đã cắt): $(printf '%s' "$bad_lines" | cut -c1-12)…"
    echo "Gỡ khỏi stage (git restore --staged <file>), chuyển bí mật ra ngoài repo, rồi báo người dùng."
  } >&2
  exit 2
fi
exit 0
