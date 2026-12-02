import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
BUNDLE = SKILLS / "seed-genjutsu"
MODES = ("object-swap", "motion-recast", "restyle", "vfx-edit")
RETIRED = (
    "seedance-object-swap", "seedance-motion-recast",
    "seedance-restyle", "seedance-vfx-prompt",
)
DETAILS = (
    "swap-contract", "swap-qa", "swap-templates", "audio-and-lipsync",
    "guards-and-failures", "multi-subject-mapping", "recast-grammar",
    "style-presets", "restyle-grammar", "restyle-qa", "style-catalog",
    "compact-legacy", "fidelity-and-continuity", "integration-and-timing",
    "legacy-source-and-change", "legacy-vfx-levels", "seedance-25-edit",
    "scene-image", "visual-reference",
    "restyle-example", "recast-example", "swap-example",
)
EVAL_BASELINES = {
    "object-swap": "822a049f730f2b98a9f13675169260238a49c0dc1d2e4c6b7d082ce8a8ccda25",
    "motion-recast": "d06d999f0fc291a776c0fa6c71b2be94b550e6f759557c48407d71d2a586f070",
    "restyle": "dd9a948d4d6ecfedba667ac2b3372de8df6b86d35e6122909c51342fa044ab43",
    "vfx-edit": "899b5f4c0de7de9bf62d4e017aea350d0fbc83ec8ef6ba08c4963adbe2469e9c",
}


class SeedGenjutsuConsolidationTests(unittest.TestCase):
    def test_compact_entrypoint_routes_all_modes_and_keeps_adjacent_skills_separate(self):
        text = (BUNDLE / "SKILL.md").read_text()
        self.assertIn("name: seed-genjutsu\n", text)
        self.assertLess(len(text.splitlines()), 120)
        for mode in MODES:
            self.assertIn(f"references/{mode}.md", text)
        for skill in ("seedance-prompt", "template-factory",
                      "seedream-character-sheet", "seedance-ai-avatar"):
            self.assertIn(skill, text)
            self.assertTrue((SKILLS / skill / "SKILL.md").is_file())
        for concept in ("chat-first", "save-on-request", "manual review",
                        "caller owns", "direct", "real people", "brief",
                        "no uploads", "no media generation", "no production state",
                        "no task lifecycle"):
            self.assertIn(concept, text.lower())

    def test_only_one_owned_bundle_metadata_file_and_alias_remain(self):
        for name in RETIRED:
            with self.subTest(name=name):
                self.assertFalse((SKILLS / name).exists())
                alias = ROOT / ".claude/skills" / name
                self.assertFalse(alias.exists())
                self.assertFalse(alias.is_symlink())
        alias = ROOT / ".claude/skills/seed-genjutsu"
        self.assertTrue(alias.is_symlink())
        self.assertEqual(alias.resolve(), BUNDLE)
        self.assertEqual(
            [path.name for path in (BUNDLE / "agents").iterdir()],
            ["openai.yaml"],
        )
        self.assertIn("$seed-genjutsu", (BUNDLE / "agents/openai.yaml").read_text())
        self.assertEqual(len(list(BUNDLE.rglob("SKILL.md"))), 1)

    def test_complete_flat_references_have_resolving_links_and_anchors(self):
        references = BUNDLE / "references"
        self.assertEqual(
            {path.name for path in references.iterdir()},
            {f"{name}.md" for name in (*MODES, *DETAILS)},
        )
        for path in BUNDLE.rglob("*.md"):
            text = path.read_text()
            self.assertEqual(sum(line.startswith("```") for line in text.splitlines()) % 2, 0)
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if "://" in target:
                    continue
                relative, _, anchor = target.partition("#")
                destination = (path.parent / relative).resolve() if relative else path
                with self.subTest(path=path.name, target=target):
                    self.assertTrue(destination.is_file())
                    if anchor and destination.is_file():
                        headings = re.findall(r"(?m)^#{1,6} (.+)$", destination.read_text())
                        self.assertIn(anchor, {
                            re.sub(r"[^\w\s-]", "", heading.lower()).replace(" ", "-")
                            for heading in headings
                        })

    def test_all_29_historical_eval_payloads_survive_with_mode_prefixed_ids(self):
        data = json.loads((BUNDLE / "evals/evals.json").read_text())
        self.assertEqual(data["skill_name"], "seed-genjutsu")
        cases = data["evals"]
        self.assertEqual(len(cases), len({case["id"] for case in cases}))
        historical_count = 0
        for mode, expected in EVAL_BASELINES.items():
            retained = []
            for case in cases:
                if re.fullmatch(rf"{mode}-\d+", case["id"]):
                    retained.append({**case, "id": int(case["id"].removeprefix(f"{mode}-"))})
            historical_count += len(retained)
            with self.subTest(mode=mode):
                actual = hashlib.sha256(json.dumps(retained, sort_keys=True).encode()).hexdigest()
                self.assertEqual(actual, expected)
        self.assertEqual(historical_count, 29)

    def test_active_callers_have_no_retired_routes_except_immutable_upstream_urls(self):
        paths = [ROOT / "AGENTS.md", ROOT / "README.md"]
        paths.extend((ROOT / ".agents").rglob("*"))
        for path in paths:
            if not path.is_file() or path.suffix not in {".md", ".json", ".yaml"}:
                continue
            if "sync-skills" in path.parts:
                continue
            text = re.sub(r"https://github\.com/[^)\s]+", "", path.read_text())
            with self.subTest(path=str(path.relative_to(ROOT))):
                for name in RETIRED:
                    self.assertNotIn(name, text)

    def test_sync_excludes_family_and_retired_names_and_keeps_18_unique_entries(self):
        text = (SKILLS / "sync-skills/scripts/sync.sh").read_text()
        match = re.search(r'^ALLOWLIST="([^"]+)"', text, re.MULTILINE)
        if match is None:
            self.fail("Sync allowlist is missing")
        allowlist = match.group(1).split()
        self.assertEqual(len(allowlist), 18)
        self.assertEqual(len(set(allowlist)), 18)
        for name in (*RETIRED, "seed-genjutsu"):
            self.assertNotIn(name, allowlist)
        policy = (SKILLS / "sync-skills/SKILL.md").read_text()
        for concept in ("18 skills", "seed-genjutsu", "never allowlist",
                        "ownership", "same-path", "agents/", "dirty"):
            self.assertIn(concept, policy)

    def test_mode_rule_owners_and_manual_review_provenance_point_to_references(self):
        rules = json.loads((ROOT / ".agents/contracts/rules.json").read_text())["rules"]
        for rule in rules:
            if rule["id"].startswith(("swap.", "restyle.")):
                mode = "object-swap" if rule["id"].startswith("swap.") else "restyle"
                self.assertEqual(
                    rule["owner_path"], f".agents/skills/seed-genjutsu/references/{mode}.md",
                )
        review = (SKILLS / "prompt-review/references/review-checklists.md").read_text()
        for mode in MODES:
            self.assertIn(f"seed-genjutsu/references/{mode}.md", review)

    def test_bundle_has_no_runtime_or_absent_pipeline_dependencies(self):
        for path in BUNDLE.rglob("*"):
            if not path.is_file():
                continue
            self.assertIn(path.suffix, {".md", ".json", ".yaml"})
            self.assertNotRegex(path.read_text(), r"source-subject-map|seedance-vfx-pipeline")
        self.assertFalse((BUNDLE / "scripts").exists())
        self.assertFalse((ROOT / ".agents/catalog").exists())

    def test_mode_details_keep_direct_inputs_and_provisional_writing_available(self):
        for mode in MODES:
            text = " ".join((BUNDLE / f"references/{mode}.md").read_text().lower().split())
            with self.subTest(mode=mode):
                for concept in ("../skill.md", "caller", "chat", "save", "manual review"):
                    self.assertIn(concept, text)
                self.assertNotIn("open ambiguities block prompt writing", text)
                self.assertNotIn("end-to-end submission, poll, and save are outside this workspace", text)
        mapping = " ".join((BUNDLE / "references/multi-subject-mapping.md").read_text().lower().split())
        self.assertNotIn("prompt writing does not start", mapping)
        self.assertNotIn("extract frames with local", mapping)
        self.assertIn("historical", mapping)
        self.assertIn("verified", mapping)
        self.assertIn("provisional", mapping)
        swap = (BUNDLE / "references/swap-contract.md").read_text().lower()
        self.assertNotIn("sound is not part of the edit; it returns in post", swap)
        fidelity = (BUNDLE / "references/fidelity-and-continuity.md").read_text().lower()
        self.assertIn("direct", fidelity)
        self.assertNotIn("ensuring visual continuity", fidelity)

    def test_internal_references_are_modes_not_recursive_skill_invocations(self):
        for path in (BUNDLE / "references").glob("*.md"):
            text = " ".join(path.read_text().lower().split())
            with self.subTest(reference=path.name):
                self.assertNotIn("this leaf", text)
                self.assertNotIn("this skill", text)
                self.assertNotIn("read [the entrypoint]", text)
                self.assertNotIn("`seed-genjutsu", text)
                self.assertNotIn("$seed-genjutsu", text)
                self.assertIn("entrypoint", text)
                self.assertIn("scope", text)

    def test_scope_precedence_keeps_historical_evals_and_recipes_non_authoritative(self):
        text = " ".join((BUNDLE / "SKILL.md").read_text().lower().split())
        for concept in (
            "repository contracts", "take precedence", "historical eval",
            "not execution instructions", "identity-registration prerequisite",
            "mandatory probe", "current brief",
        ):
            self.assertIn(concept, text)
        vfx = " ".join((BUNDLE / "references/vfx-edit.md").read_text().lower().split())
        self.assertIn("does not override repository scope", vfx)
        self.assertNotIn("prefer the live page over this mode where they conflict", vfx)

    def test_readme_documents_one_family_and_correct_prompt_skill_count(self):
        text = (ROOT / "README.md").read_text()
        self.assertEqual(len(re.findall(r"(?m)^\| \*\*seed-genjutsu\*\* \|", text)), 1)
        count = len(list(SKILLS.glob("*/SKILL.md"))) - 1
        self.assertIn(f"{count} prompt-composition skills + sync-skills", text)
        self.assertIn("18 allowlisted", text)


if __name__ == "__main__":
    unittest.main()
