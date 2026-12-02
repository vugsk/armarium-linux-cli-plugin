#!/usr/bin/env bash
# Хук PostToolUse (Edit|Write) плагина armarium: напоминание про правила текста writing-check.
# Решено 2026-11-17 (выбор пользователя): правила должны работать и вне скиллов armarium.
# Читает JSON со стандартного ввода и берёт путь изменённого файла.
# Если это текстовый файл (.md, .markdown, .txt, .rst, .adoc), выводит JSON, по которому Claude получает
# напоминание пройти references/style-rules.md скилла writing-check (включая проход humanizer).
#
# Чтобы не шуметь, по каждому файлу напоминает один раз за сессию: пути, о которых уже напомнил,
# записываются в файл состояния во временной папке ($XDG_RUNTIME_DIR или $TMPDIR, иначе /tmp), отдельно
# для каждого session_id. Нет session_id — напоминает каждый раз.
#
# Молчит для служебных файлов Claude в ~/.claude (projects — память и журналы сессий, plans, plugins —
# установленные чужие плагины) и во временных папках (/tmp, $TMPDIR). Скиллы в ~/.claude/skills и
# ~/.claude/CLAUDE.md не пропускаются: на справки скиллов правила writing-check тоже действуют.
# Пути не прописаны в скрипте: папка плагина вычисляется от расположения скрипта.

INPUT=$(cat)
FILE=$(printf '%s' "$INPUT" | jq -r '.tool_input.file_path // .tool_response.filePath // empty' 2>/dev/null)
[ -z "$FILE" ] && exit 0                                    # пути нет — делать нечего

# Только текстовые файлы. Регистр расширения не важен.
case "${FILE,,}" in
  *.md|*.markdown|*.txt|*.rst|*.adoc) ;;
  *) exit 0 ;;
esac

# Служебные и временные файлы — молчим. Временные папки: /tmp и $TMPDIR; тесты подменяют список
# переменной ARMARIUM_WRITING_SKIP (пути через двоеточие).
TMP_ROOT="${TMPDIR:-/tmp}"
case "$FILE" in
  "$HOME"/.claude/projects/*|"$HOME"/.claude/plans/*|"$HOME"/.claude/plugins/*) exit 0 ;;
esac
IFS=: read -r -a SKIP <<< "${ARMARIUM_WRITING_SKIP-/tmp:$TMP_ROOT}"
for DIR in "${SKIP[@]}"; do
  [ -n "$DIR" ] || continue
  case "$FILE" in
    "${DIR%/}"/*) exit 0 ;;
  esac
done

# Один раз на файл за сессию.
SESSION=$(printf '%s' "$INPUT" | jq -r '.session_id // empty' 2>/dev/null)
if [ -n "$SESSION" ]; then
  STATE_DIR="${XDG_RUNTIME_DIR:-$TMP_ROOT}"
  # session_id идёт в имя файла: оставляем только безопасные символы.
  STATE="$STATE_DIR/armarium-writing-${SESSION//[^A-Za-z0-9_-]/_}"
  if [ -f "$STATE" ] && grep -Fxq -- "$FILE" "$STATE"; then
    exit 0                                                  # об этом файле уже напоминали
  fi
  printf '%s\n' "$FILE" >> "$STATE" 2>/dev/null
fi

# Папка плагина: на уровень выше папки hooks, где лежит этот скрипт.
PLUGIN_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RULES="$PLUGIN_ROOT/skills/writing-check/references/style-rules.md"

MSG="Записан текстовый файл ($FILE). Если в нём есть связный текст, который написал ты, и правила writing-check к нему в этой сессии ещё не применялись, прочитай $RULES (раздел по языку текста и раздел «Проход humanizer») и молча исправь найденное. Текст пользователя и чужие цитаты не переписывай. Код не правь; таблицы и списки команд через humanizer не прогоняй, но правила языка в них действуют."
jq -n --arg m "$MSG" '{hookSpecificOutput:{hookEventName:"PostToolUse",additionalContext:$m}}'
