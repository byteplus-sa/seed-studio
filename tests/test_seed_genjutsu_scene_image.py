import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-genjutsu"
GUIDE = BUNDLE / "references/scene-image.md"
CONTRACTS = {
    "Policy": (
        r"character-class object swaps only",
        r"scene_image_enabled: true",
        r"absent.{0,80}default-on",
        r"explicit user off wins",
        r"workflow choice.{0,100}not.{0,80}api field",
        r"invalid.{0,80}unresolved",
        r"outfit.{0,100}product.{0,100}prop.{0,100}location",
        r"vfx-edit.{0,100}unchanged",
        r"motion-recast.{0,100}restyle.{0,100}visual-reference.md",
        r"default-on is not authorization",
        r"no image.{0,80}permission.{0,100}unresolved",
    ),
    "Inputs And Lineage": (
        r"image1.{0,100}individual character view",
        r"image2.{0,100}actual unmodified source frame",
        r"face-only.{0,100}unresolved",
        r"measured timestamp",
        r"source_sha256",
        r"frame_sha256",
        r"frame_index",
        r"time_base",
        r"when available",
        r"missing.{0,100}provisional.{0,100}not invented",
        r"board-origin crops.{0,100}forbidden",
        r"no crop.{0,100}retouch",
    ),
    "Capability Gate": (
        r"dola-seedream-5-5-261028",
        r"selected exact downstream video model",
        r"explicit image model pin.{0,100}conflict",
        r"full simultaneous.{0,80}combination.{0,120}before",
        r"image model inputs.{0,100}before.{0,60}dependent assets",
        r"exact model.{0,100}operation.{0,100}transport.{0,100}schema",
        r"two.{0,60}images.{0,80}one.{0,60}still",
        r"one.{0,60}video.{0,80}two.{0,60}images",
        r"all additional.{0,80}views.{0,80}total image count",
        r"opaque.{0,80}2k.{0,80}supported",
        r"separate settings.{0,120}not blind flags",
        r"native draft.{0,80}promotion",
        r"unknown support.{0,80}unresolved",
        r"seedream.{0,80}availability.{0,100}unresolved",
        r"no silent downgrade.{0,100}skip",
        r"no acr.{0,80}kyc.{0,80}access prechecks",
    ),
    "Still Prompt": (
        r"exactly one still",
        r"image1.{0,120}identity",
        r"image2.{0,160}original scene",
        r"camera.{0,100}framing.{0,100}placement.{0,100}pose",
        r"contacts.{0,100}occlusions",
        r"unrelated content",
        r"target body proportions and clothing win",
        r"uniform overall scale",
        r"source.{0,80}camera distance",
        r"contact anchors",
        r"joint positions and.{0,80}outline may differ",
        r"do not pin feet",
        r"keep source outfit",
        r"identity and body proportions still win",
        r"source silhouette",
    ),
    "Downstream Authority": (
        r"@video1.{0,120}sole editing master",
        r"@video1.{0,160}motion.{0,100}camera.{0,100}timing",
        r"@image1.{0,120}identity",
        r"@image2.{0,120}scene appearance only",
        r"never.{0,100}first_frame.{0,100}mask.{0,100}editing master",
        r"source frame.{0,100}not.{0,80}downstream @image2",
        r"pending placeholder.{0,100}selected scene asset",
        r"@image3 onward",
        r"@image2.{0,80}reserved.{0,80}scene",
        r"cannot freeze",
        r"audio.{0,80}unchanged",
        r"no audio processing.{0,80}extraction.{0,80}mute",
    ),
    "Handoff And Selection": (
        r"two-stage prompt handoff.{0,100}pending scene slot",
        r"@image2: pending selected scene still",
        r"no fabricated path or hash",
        r"caller.{0,140}per-submit opt-in",
        r"provider success is not selection",
        r"failed or unselected still.{0,80}pending",
        r"reuse.{0,100}matching selected scene",
        r"source.{0,160}timestamp.{0,160}character",
        r"brief.{0,160}clothing.{0,160}model",
        r"changes invalidate dependent requests and selection",
        r"retain history",
        r"save only on explicit request",
        r"manual review.{0,100}user",
    ),
}


def scene_contract_errors(document: object) -> list[str]:
    if not isinstance(document, str) or not document.strip():
        return ["missing scene-image contract"]
    errors = []
    for heading, patterns in CONTRACTS.items():
        sections = re.findall(
            rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", document,
        )
        if len(sections) != 1:
            errors.append(heading)
            continue
        section = " ".join(sections[0].lower().split())
        if any(re.search(pattern, section) is None for pattern in patterns):
            errors.append(heading)
    return errors


class SeedGenjutsuSceneImageTests(unittest.TestCase):
    def test_default_on_handoff_preserves_authorities_and_unresolved_failure_paths(self):
        self.assertTrue(GUIDE.is_file(), "Missing prompt-only scene-image guide")
        self.assertEqual(scene_contract_errors(GUIDE.read_text()), [])

    def test_empty_invalid_and_duplicate_sections_cannot_pass_contract_checks(self):
        documents: tuple[object, ...] = (
            None, {}, [], "", " ", "## Policy\nscene_image_enabled: true",
        )
        for document in documents:
            with self.subTest(document=document):
                self.assertTrue(scene_contract_errors(document))
        self.assertTrue(GUIDE.is_file())
        self.assertIn("Policy", scene_contract_errors(GUIDE.read_text() + "\n## Policy\n"))

    def test_removing_each_safety_branch_fails_its_contract_section(self):
        self.assertTrue(GUIDE.is_file())
        document = GUIDE.read_text()
        self.assertEqual(scene_contract_errors(document), [])
        for heading, patterns in CONTRACTS.items():
            for pattern in patterns:
                with self.subTest(heading=heading, pattern=pattern):
                    match = re.search(
                        rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", document,
                    )
                    if match is None:
                        self.fail(f"Missing section: {heading}")
                    section = match.group(1)
                    changed, count = re.subn(pattern, "", " ".join(section.lower().split()))
                    self.assertGreaterEqual(count, 1)

                    def replace_section(match: re.Match[str], text: str = changed) -> str:
                        return match.group(1) + text + "\n"

                    replacement = re.sub(
                        rf"(?ms)(^## {re.escape(heading)}\n).*?(?=^## |\Z)",
                        replace_section,
                        document, count=1,
                    )
                    self.assertIn(heading, scene_contract_errors(replacement))

    def test_mode_and_callers_expose_choice_without_runtime_or_sibling_invocation(self):
        for relative in ("SKILL.md", "references/object-swap.md", "references/swap-contract.md",
                         "references/swap-templates.md", "references/swap-qa.md"):
            with self.subTest(relative=relative):
                self.assertIn("scene-image.md", (BUNDLE / relative).read_text())
        for relative in (
            "AGENTS.md", "README.md",
            ".agents/skills/template-factory/SKILL.md",
            ".agents/skills/seedance-prompt/references/video-editing.md",
        ):
            with self.subTest(caller=relative):
                text = (ROOT / relative).read_text()
                self.assertIn("scene-image.md", text)
                self.assertIn("scene_image_enabled", text)
        metadata = (BUNDLE / "agents/openai.yaml").read_text().lower()
        self.assertIn("default-on", metadata)
        self.assertIn("character", metadata)
        self.assertIn("do not upload or generate media", metadata)
        self.assertFalse((BUNDLE / "scripts").exists())
        for path in BUNDLE.rglob("*.md"):
            with self.subTest(path=path):
                self.assertNotRegex(
                    path.read_text(),
                    r"(?i)(?:load|invoke|call) `(?:seedream-prompt|seed-genjutsu)`",
                )
                self.assertNotRegex(path.read_text(), r"source-subject-map|seedance-vfx-pipeline")

    def test_enabled_character_template_does_not_treat_scene_as_second_identity_view(self):
        text = (BUNDLE / "references/swap-templates.md").read_text()
        character = text.split("## Character swap\n", 1)[1].split(
            "\n## Prop or object swap", 1,
        )[0]
        self.assertIn("### Scene image enabled (default)", character)
        self.assertIn("### Scene image disabled (explicit off)", character)
        enabled, disabled = character.split("### Scene image disabled (explicit off)", 1)
        normalized = " ".join(enabled.lower().split())
        for pattern in (
            r"@video1.{0,120}sole editing master",
            r"@image1.{0,100}identity",
            r"@image2.{0,100}scene appearance only",
            r"never.{0,100}first_frame.{0,100}mask",
            r"pending.{0,100}selected scene still",
            r"body proportions.{0,100}clothing win",
        ):
            self.assertRegex(normalized, pattern)
        self.assertNotRegex(normalized, r"@image\s*2\s*\(full")
        self.assertIn("@Image 2 (full", disabled)
        self.assertIn("keep source outfit", character.lower())
        for heading in ("Product swap", "Outfit swap", "Prop or object swap", "Location swap"):
            match = re.search(rf"(?ms)^## {heading}\n(.*?)(?=^## |\Z)", text)
            if match is None:
                self.fail(f"Missing section: {heading}")
            section = match.group(1)
            with self.subTest(heading=heading):
                self.assertNotIn("scene_image_enabled", section)
                self.assertNotIn("scene appearance", section.lower())

    def test_evals_cover_optout_unavailable_missing_permissions_noncharacter_pin_and_reuse(self):
        cases = json.loads((BUNDLE / "evals/evals.json").read_text())["evals"]
        selected = [case for case in cases if case.get("category") == "scene-image"]
        self.assertGreaterEqual(len(selected), 3)
        self.assertTrue(
            {"default", "enabled", "off", "missing", "unsupported", "permission",
             "unavailable", "noncharacter", "modelpin", "reuse", "boards", "outfit", "failure"}
            <= {case.get("scenario") for case in selected},
        )
        for case in selected:
            with self.subTest(case=case["id"]):
                self.assertEqual(case["files"], [])
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["expected_output"].strip())
                self.assertGreaterEqual(len(case["expectations"]), 3)
                self.assertIn("no media or generation", " ".join(case["expectations"]).lower())
                self.assertNotRegex(
                    json.dumps(case), r"https?://|file://|/Users/|/home/|[A-Za-z]:\\\\",
                )


if __name__ == "__main__":
    unittest.main()
