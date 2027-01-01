"""Regression tests for brand-naming/scripts/phonetic_profile.py.

Run from the repository root:  python3 -m unittest discover -s tests -v

These pin the cases the profiler has got wrong before: syllable counts for names that say
their final e, accented letters, and hidden-word false alarms.
"""

import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "brand-naming" / "scripts"
sys.path.insert(0, str(SCRIPTS))

from phonetic_profile import profile  # noqa: E402


def syl(name):
    p = profile(name)
    return (p.syllables, p.syllables_max)


class Syllables(unittest.TestCase):
    def test_final_e_is_reported_as_a_range(self):
        # English spelling says silent; these brands say it. The script cannot know which.
        for name, expected in [("Nike", (1, 2)), ("Acme", (1, 2)), ("Adobe", (2, 3)),
                               ("Porsche", (1, 2)), ("Cafe", (1, 2))]:
            self.assertEqual(syl(name), expected, name)

    def test_accented_final_e_is_said(self):
        self.assertEqual(syl("Café"), (2, 2))
        self.assertEqual(syl("Nestlé"), (2, 2))

    def test_unambiguous_counts(self):
        for name, n in [("Google", 2), ("Apple", 2), ("Rhythm", 2), ("Kit Kat", 2),
                        ("Coca-Cola", 4), ("Lululemon", 4), ("Toyota", 3), ("Oreo", 3),
                        ("Nokia", 3), ("Notion", 2), ("Vogue", 1), ("Maya", 2), ("Yoyo", 2),
                        ("Edge", 1), ("Pulse", 1), ("Facebook", 2), ("Firefox", 2),
                        ("Saab", 1), ("Häagen-Dazs", 3), ("Ben & Jerry's", 3)]:
            self.assertEqual(syl(name), (n, n), name)

    def test_initialisms_are_spelled_out(self):
        self.assertEqual(syl("BMW"), (5, 5))
        self.assertEqual(syl("H&M"), (2, 2))


class Letters(unittest.TestCase):
    def test_accents_are_folded_not_dropped(self):
        p = profile("Häagen-Dazs")
        self.assertEqual(p.letters, 10)
        flags = " ".join(p.ambiguity_flags)
        self.assertIn("accented letters", flags)
        self.assertNotIn("digits", flags)
        self.assertNotIn("symbols", flags)

    def test_digits_and_symbols_are_flagged(self):
        self.assertIn("digits", " ".join(profile("7-Eleven").ambiguity_flags))
        self.assertIn("symbols", " ".join(profile("H&M").ambiguity_flags))

    def test_non_latin_script_is_reported(self):
        p = profile("北京")
        self.assertEqual(p.letters, 0)
        self.assertTrue(any("non-Latin" in n for n in p.notes))


class HiddenWords(unittest.TestCase):
    def test_ordinary_words_raise_no_alarm(self):
        for name in ["Midnight Orchard", "Nightcap", "Titan", "Opus", "Glass", "Shampoo",
                     "Butterfly", "Cocktail Club", "Grapefruit", "Analytics", "Skillshare"]:
            p = profile(name)
            self.assertEqual(p.hidden_words, [], name)

    def test_run_together_hits_are_flagged(self):
        for name, word in [("Pen Island", "penis"), ("Experts Exchange", "sex"),
                           ("Who Represents", "whore"), ("Therapist Finder", "rapist")]:
            self.assertTrue(any(h.startswith(word) for h in profile(name).hidden_words), name)

    def test_short_hit_inside_one_word_is_low_priority(self):
        p = profile("Sextant Lab")          # a listed carrier: silent
        self.assertEqual(p.hidden_words, [])
        p = profile("Cumora")               # not a carrier: low priority, not an alarm
        self.assertEqual(p.hidden_words, [])
        self.assertTrue(any(h.startswith("cum") for h in p.hidden_words_low))

    def test_other_language_traps(self):
        self.assertTrue(any(h.startswith("mist (German") for h in profile("Silver Mist").hidden_words))
        self.assertTrue(any(h.startswith("sida") for h in profile("Sida").hidden_words))
        low = profile("Lululemon").hidden_words_low
        self.assertTrue(any(h.startswith("lul (Dutch") for h in low))


class SoundSymbolism(unittest.TestCase):
    def test_bouba_is_round_and_kiki_is_sharp(self):
        self.assertLess(profile("Bouba").sharpness_index, -0.2)
        self.assertGreater(profile("Kiki").sharpness_index, 0.2)

    def test_back_vowel_reads_bigger_than_front_vowel(self):
        self.assertGreater(profile("Frosh").size_index, profile("Frish").size_index)

    def test_in_out_direction(self):
        self.assertTrue(profile("BENOKA").in_out.startswith("inward"))
        self.assertTrue(profile("KENOBA").in_out.startswith("outward"))

    def test_short_names_carry_a_weak_signal_note(self):
        self.assertIn("weak signal", profile("Acme").size_label)
        self.assertNotIn("weak signal", profile("Lululemon").size_label)

    def test_doubled_consonant_counts_once(self):
        self.assertEqual(profile("Apple").consonant_counts["vl_stop"], 1)

    def test_no_cluster_flag_for_a_doubled_letter(self):
        self.assertFalse(any("cluster" in f for f in profile("Apple").ambiguity_flags))
        self.assertTrue(any("cluster" in f for f in profile("Strength").ambiguity_flags))


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPTS / "phonetic_profile.py"), *args],
                              capture_output=True, text=True)

    def test_table_mode_prints_one_line_per_name(self):
        out = self.run_cli("--table", "Kit Kat", "Nike", "", "Nike")
        self.assertEqual(out.returncode, 0, out.stderr)
        rows = [ln for ln in out.stdout.splitlines() if ln.startswith(("Kit Kat", "Nike"))]
        self.assertEqual(len(rows), 2)  # blank and repeated names are dropped

    def test_json_mode_is_valid_json(self):
        import json
        out = self.run_cli("--json", "Pen Island")
        data = json.loads(out.stdout)
        self.assertEqual(data[0]["name"], "Pen Island")
        self.assertIn("syllables_max", data[0])

    def test_no_names_is_an_error(self):
        self.assertNotEqual(self.run_cli().returncode, 0)


if __name__ == "__main__":
    unittest.main()
