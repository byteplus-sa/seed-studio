import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
MODES = SKILLS / "seed-genjutsu/references"


def text(path):
    return " ".join((ROOT / path).read_text().lower().split())


class AudioFinalizationPolicyTests(unittest.TestCase):
    def test_native_audio_needs_no_finishing_pass(self):
        for path in (
            "AGENTS.md", "README.md",
            ".agents/contracts/audio-video-alignment.md",
            ".agents/contracts/production-policy.md",
        ):
            with self.subTest(path=path):
                content = text(path)
                self.assertIn("native audio", content)
                self.assertIn("unchanged", content)
                self.assertIn("finalization alone does not authorize", content)

    def test_source_routes_do_not_require_mute_extract_or_mux(self):
        paths = [ROOT / ".agents/contracts/video-to-video-inputs.md"]
        for bundle in (MODES.parent, SKILLS / "seedance-restoration"):
            paths.extend(bundle.rglob("*.md"))
            paths.extend(bundle.rglob("*.json"))
        forbidden = (
            "muted master", "muted source", "silent output. sound is added in post",
            "after the user muxes", "the final duration equals the picture",
            "original audio re-mux happens",
        )
        for path in paths:
            content = text(path)
            for phrase in forbidden:
                with self.subTest(path=path.relative_to(ROOT), phrase=phrase):
                    self.assertNotIn(phrase, content)

    def test_preparation_needs_independent_capability_and_authorization(self):
        content = text(".agents/contracts/video-to-video-inputs.md")
        for phrase in (
            "independently verified", "explicit authorization",
            "exact model", "operation", "transport", "separate copy",
            "unknown", "unresolved", "native audio", "not guaranteed",
        ):
            self.assertIn(phrase, content)
        self.assertNotRegex(content, r"-af\s+apad|(?<!`) -shortest ")

    def test_effects_do_not_suppress_native_audio_or_create_post_beds(self):
        for path in (SKILLS / "seedance-effects-studio").rglob("*.md"):
            content = text(path)
            for phrase in (
                "false by default", "native audio off", "audio off with original",
                "sound is added in post", "add sfx in post by default",
                "bed in post is preferred", "generate_audio stays false",
                "so it stays off", "then mux the saved source audio",
            ):
                with self.subTest(path=path.relative_to(ROOT), phrase=phrase):
                    self.assertNotIn(phrase, content)
            self.assertNotRegex(content, r"`generate_audio(?:: false`|` false)")

    def test_manual_review_accepts_native_audio_without_exception_or_legacy_rule(self):
        rules = json.loads((ROOT / ".agents/contracts/rules.json").read_text())["rules"]
        by_id = {rule["id"]: rule for rule in rules}
        self.assertNotIn("v2v.muted_source", by_id)
        self.assertIn("v2v.audio_preservation", by_id)
        for rule_id in ("v2v.audio_preservation", "recast.audio_route"):
            self.assertIn("unchanged", by_id[rule_id]["summary"].lower())
            self.assertEqual(by_id[rule_id]["exceptions"], [])
        for path in (
            ".agents/skills/prompt-review/references/review-checklists.md",
            ".agents/skills/prompt-review/references/rule-provenance.json",
        ):
            content = text(path)
            self.assertNotIn("v2v.muted_source", content)
            self.assertIn("v2v.audio_preservation", content)
            self.assertNotIn("muted master", content)
            self.assertNotIn("no post-audio route, is major", content)

    def test_silence_exact_song_and_unequal_tails_remain_scoped(self):
        alignment = text(".agents/contracts/audio-video-alignment.md")
        for phrase in ("explicit silence", "exact supplied-song", "stream-copy",
                       "decoded samples", "listening", "explicit authorization"):
            self.assertIn(phrase, alignment)
        recast = text(MODES / "audio-and-lipsync.md")
        for phrase in (
            "independent fractional", "complete audio tail",
            "do not use `-shortest`", "do not pad", "equal picture and sound",
            "exact authorized", "matching excerpt", "unresolved", "voice consent",
        ):
            self.assertIn(phrase, recast)

    def test_diagnostics_and_missing_listening_do_not_authorize_repairs(self):
        alignment = text(".agents/contracts/audio-video-alignment.md")
        for phrase in ("read-only", "ffprobe", "full decode", "unavailable",
                       "unresolved", "word-level", "explicit authorization"):
            self.assertIn(phrase, alignment)
        for path in (
            ".agents/skills/seedance-prompt-25-filipino/SKILL.md",
            ".agents/skills/seedance-prompt-25-filipino/references/native-audio.md",
        ):
            self.assertIn("explicit audio-edit authorization", text(path))
        voice = text(".agents/skills/seedance-ai-avatar/references/voice-reference.md")
        self.assertNotIn("loudnorm=", voice)
        self.assertNotIn("afade=", voice)

    def test_prompt_only_and_generation_authority_remain_separate(self):
        for mode in ("motion-recast", "object-swap", "restyle"):
            content = text(MODES / f"{mode}.md")
            self.assertIn("this mode writes prompts only", content)
            self.assertIn("never generates", content)
        root = text("AGENTS.md")
        self.assertIn("confirm each submit", root)
        self.assertIn("calling agent owns", root)
        self.assertIn("read-only", root)

    def test_policy_evals_cover_native_silence_failure_and_preservation(self):
        path = ROOT / ".agents/contracts/audio-finalization-evals.json"
        self.assertTrue(path.is_file(), "Audio policy scenarios are missing")
        cases = json.loads(path.read_text())["cases"]
        names = [case["name"] for case in cases]
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue({
            "unchanged_native", "wordless_native", "explicit_silence",
            "exact_supplied_song", "longer_audio_tail", "shorter_audio_span",
            "unknown_capability", "required_prep_not_authorized",
            "required_prep_authorized", "missing_listening",
            "explicit_audio_edit", "generic_finalize_not_word_surgery",
        }.issubset(names))
        for case in cases:
            self.assertTrue(case["input"].strip())
            self.assertTrue(case["expected"])
            self.assertTrue(all(isinstance(item, str) and item.strip()
                                for item in case["expected"]))

    def test_sync_guidance_preserves_local_audio_overlay(self):
        content = text(".agents/skills/sync-skills/SKILL.md")
        for phrase in ("audio-preservation overlay", "selective manual comparison",
                       "native audio", "finalization alone"):
            self.assertIn(phrase, content)

    def test_other_visual_edits_do_not_suppress_or_modify_sound_by_default(self):
        for relative in (
            "seed-genjutsu/references/vfx-edit.md",
            "seed-genjutsu/references/integration-and-timing.md",
            "seed-genjutsu/references/seedance-25-edit.md",
            "seed-genjutsu/references/compact-legacy.md",
        ):
            content = text(SKILLS / relative)
            with self.subTest(path=relative):
                self.assertIn("unchanged", content)
                self.assertNotIn("diegetic only", content)
                self.assertNotIn("keep audio diegetic", content)
                self.assertNotIn("sfx [and source dialogue] only", content)
        graybox = text(SKILLS / "seedance-graybox-world/SKILL.md")
        self.assertIn("independently verified", graybox)
        self.assertIn("explicit authorization", graybox)
        self.assertNotIn("ask the user to trim it to", graybox)
        failure = text(SKILLS / "seedance-frame-break/references/failure-modes.md")
        self.assertIn("explicit audio-edit authorization", failure)


if __name__ == "__main__":
    unittest.main()
