"""Тест 5: хук-напоминание `hooks/writing-reminder.sh` про правила текста writing-check.

Зачем: решение 2026-11-17 — правила `writing-check/references/style-rules.md` (вместе с проходом humanizer)
должны применяться и к файлам, которые пишутся вне скиллов armarium. Хук получает JSON на стандартный ввод и
либо молчит, либо печатает JSON с напоминанием для Claude. Тест подставляет временную домашнюю папку и
временную папку состояния: ваши настоящие файлы не затрагиваются.
Сценарии: 1. README.md — напоминание; 2. тот же файл в той же сессии — тишина; 3. тот же файл в другой
сессии — напоминание; 4. файл .TXT (регистр) — напоминание; 5. код .py — тишина; 6. служебные файлы в
~/.claude (память, планы, чужие плагины) — тишина, а справка скилла в ~/.claude/skills — напоминание; 7. файл во временной папке — тишина; 8. без session_id — напоминание каждый раз; 9. в напоминании
есть путь к style-rules.md, и этот файл существует.
Нужны bash и jq; если jq нет, тест пропускается. Токены не тратятся.
"""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
HOOK = PLUGIN / "hooks/writing-reminder.sh"
RULES = PLUGIN / "skills/writing-check/references/style-rules.md"


@unittest.skipUnless(shutil.which("jq"), "утилита jq не найдена")
class TestWritingHook(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.home = self.tmp / "home"
        (self.home / ".claude").mkdir(parents=True)
        self.state = self.tmp / "state"      # папка состояния вместо $XDG_RUNTIME_DIR
        self.state.mkdir()
        self.tmpdir = self.tmp / "t"          # подменённый $TMPDIR
        self.tmpdir.mkdir()

    def run_hook(self, file_path: str, session: str | None = "s1") -> str:
        event: dict[str, object] = {"tool_input": {"file_path": file_path}}
        if session is not None:
            event["session_id"] = session
        # Сама папка теста лежит в /tmp, поэтому временной для хука объявляем только self.tmpdir.
        env = {**os.environ, "HOME": str(self.home), "XDG_RUNTIME_DIR": str(self.state),
               "TMPDIR": str(self.tmpdir), "ARMARIUM_WRITING_SKIP": str(self.tmpdir)}
        result = subprocess.run(["bash", str(HOOK)], input=json.dumps(event), capture_output=True,
                                text=True, env=env, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)   # хук не должен падать ни в одном сценарии
        return result.stdout.strip()

    @staticmethod
    def is_reminder(output: str) -> bool:
        if not output:
            return False
        return "writing-check" in json.loads(output)["hookSpecificOutput"]["additionalContext"]

    def test_scenarios(self):
        readme = str(self.home / "proj" / "README.md")
        self.assertTrue(self.is_reminder(self.run_hook(readme)), "1: README.md")
        self.assertFalse(self.is_reminder(self.run_hook(readme)), "2: тот же файл, та же сессия")
        self.assertTrue(self.is_reminder(self.run_hook(readme, "s2")), "3: тот же файл, другая сессия")
        self.assertTrue(self.is_reminder(self.run_hook(str(self.home / "proj" / "NOTES.TXT"))), "4: .TXT")
        self.assertFalse(self.is_reminder(self.run_hook(str(self.home / "proj" / "main.py"))), "5: код")
        mem = str(self.home / ".claude" / "projects" / "x" / "memory" / "MEMORY.md")
        self.assertFalse(self.is_reminder(self.run_hook(mem)), "6: память Claude")
        plan = str(self.home / ".claude" / "plans" / "plan.md")
        self.assertFalse(self.is_reminder(self.run_hook(plan)), "6: план Claude")
        plug = str(self.home / ".claude" / "plugins" / "marketplaces" / "x" / "SKILL.md")
        self.assertFalse(self.is_reminder(self.run_hook(plug)), "6: чужой установленный плагин")
        own = str(self.home / ".claude" / "skills" / "my" / "SKILL.md")
        self.assertTrue(self.is_reminder(self.run_hook(own)), "6: свой скилл в ~/.claude/skills")
        self.assertFalse(self.is_reminder(self.run_hook(str(self.tmpdir / "draft.md"))), "7: временная папка")
        other = str(self.home / "proj" / "docs" / "guide.md")
        self.assertTrue(self.is_reminder(self.run_hook(other, None)), "8: без session_id, первый раз")
        self.assertTrue(self.is_reminder(self.run_hook(other, None)), "8: без session_id, второй раз")
        out = json.loads(self.run_hook(str(self.home / "proj" / "CHANGES.md")))
        self.assertIn(str(RULES), out["hookSpecificOutput"]["additionalContext"], "9: путь к правилам")
        self.assertTrue(RULES.is_file(), "9: style-rules.md существует")


if __name__ == "__main__":
    unittest.main()
