import json
import runpy
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "zh_hans_forge.py"
STABLE = "zh-Hans (Stable)"
TESTING = "zh-Hans (Testing)"


class ForgeLocalizationTest(unittest.TestCase):
    def setUp(self):
        self.option = SimpleNamespace(default="None")
        self.opts = SimpleNamespace(data={}, data_labels={"forge_preset": object(), "localization": self.option})
        self.files = {name: [name + ".json"] for name in (STABLE, TESTING)}
        self.unload = []
        self.modules = SimpleNamespace(
            shared=SimpleNamespace(opts=self.opts),
            localization=SimpleNamespace(localizations=self.files),
            script_callbacks=SimpleNamespace(on_script_unloaded=self.unload.append),
        )

    def load(self, language="zh_CN"):
        self.opts.localization = self.opts.data.get("localization", self.option.default)
        with patch.dict("sys.modules", {"modules": self.modules}), patch("locale.getlocale", return_value=(language, None)):
            runpy.run_path(str(SCRIPT))

    def test_reset_uses_a_temporary_default(self):
        self.load("Chinese (Simplified)_China")
        self.assertEqual(self.option.default, STABLE)
        self.assertEqual(self.opts.data, {})
        self.assertEqual(self.files[STABLE], [str(SCRIPT.with_suffix(".json")), STABLE + ".json"])
        self.unload.pop()()
        self.assertEqual(self.option.default, "None")

    def test_explicit_choice_wins(self):
        for choice in ("None", "fr_FR", STABLE, TESTING):
            with self.subTest(choice=choice):
                self.opts.data["localization"] = choice
                self.load()
                self.assertEqual(self.option.default, "None")
                self.assertEqual(self.opts.data["localization"], choice)
                self.assertFalse(self.unload)
                if choice in self.files:
                    first, last = self.files[choice]
                    self.assertEqual(json.loads(Path(first).read_text(encoding="utf-8"))["UI Preset"], "界面预设")
                    self.assertEqual(last, choice + ".json")

    def test_other_locales_and_hosts_keep_their_defaults(self):
        for language in ("en_US", "zh_TW", "zh_Hant", None):
            self.load(language)
        del self.opts.data_labels["forge_preset"]
        self.load()
        self.assertFalse(self.unload)
        self.assertEqual(self.files[STABLE], [STABLE + ".json"])

    def test_missing_or_single_file_dictionary_is_untouched(self):
        for entry in (None, [], "translation.json"):
            self.files[STABLE] = entry
            self.load()
            self.assertIs(self.files[STABLE], entry)
            self.assertEqual(self.option.default, "None")
            self.assertFalse(self.unload)
