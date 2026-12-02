import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-genjutsu"
GUIDE = BUNDLE / "references/visual-reference.md"
CONTRACTS = {
    "Policy": (
        r"restyle.{0,80}motion-recast",
        r"absent.{0,80}default-on",
        r"scene_image_enabled: true",
        r"workflow choice.{0,80}not.{0,40}api field",
        r"explicit off.{0,80}words-only.{0,80}no-image-generation.{0,80}win",
        r"no supplied image.{0,80}not.{0,40}opt-out",
        r"invalid.{0,80}pending",
        r"default-on.{0,80}not authorization",
        r"character.{0,80}scene-image.md",
        r"outfit.{0,80}product.{0,80}prop.{0,80}location.{0,80}vfx.{0,80}unchanged",
    ),
    "Ordered Inputs": (
        r"image1.{0,100}actual.{0,60}full source frame",
        r"image2\+.{0,100}optional.{0,80}style.{0,80}identity.{0,80}scene",
        r"source_sha256", r"frame_sha256", r"measured timestamp",
        r"frame_index", r"pts", r"time_base",
        r"no crop.{0,80}retouch",
        r"board-origin.{0,80}forbidden",
        r"missing.{0,80}pending.{0,80}not invented",
        r"@image1\.\.n.{0,100}supplied",
        r"@imagen\+1.{0,100}generated",
        r"no supplied references.{0,100}@image1",
        r"raw frame.{0,80}not automatically.{0,80}downstream",
    ),
    "Authority And Mapping": (
        r"original @video1.{0,100}motion.{0,80}camera.{0,80}timing",
        r"restyle.{0,100}people.{0,80}place.{0,80}layout",
        r"style references.{0,100}not.{0,80}subjects.{0,80}layout",
        r"every.{0,80}source subject.{0,80}explicit.{0,80}disposition",
        r"target anatomy and wardrobe.{0,80}win.{0,80}donor",
        r"contact anchors.{0,80}occlusions",
        r"uniform overall scale.{0,80}camera distance",
        r"approved brief.{0,100}no references",
        r"unclear target.{0,80}canonical.{0,80}pending.{0,80}no guessing",
        r"donor identities.{0,80}world.{0,80}replaced",
        r"generated still.{0,80}not.{0,80}first_frame.{0,80}editing master.{0,80}mask.{0,80}motion",
    ),
    "Both-Stage Capability Gate": (
        r"dola-seedream-5-5-261028",
        r"explicit.{0,80}pin.{0,80}conflict",
        r"video pins.{0,80}preserved",
        r"both.{0,80}full simultaneous.{0,80}combinations.{0,80}before.{0,80}dependent generation",
        r"exact model.{0,80}operation.{0,80}transport.{0,80}schema.{0,80}validity",
        r"1 \+ n.{0,80}image",
        r"original video.{0,80}n \+ 1.{0,80}image",
        r"individually supported.{0,80}not.{0,80}combined support",
        r"unknown.{0,80}unsupported.{0,80}unavailable.{0,80}pending",
        r"no downgrade.{0,80}implicit off",
        r"native draft.{0,80}promotion",
    ),
    "Still Prompt": (
        r"exactly one.{0,80}full-scene still",
        r"image1.{0,80}actual.{0,80}source frame",
        r"image2\+.{0,100}roles",
        r"restyle.{0,100}same people.{0,80}place.{0,80}layout",
        r"motion-recast.{0,100}mapping",
        r"target anatomy and wardrobe.{0,80}donor",
        r"no references.{0,80}approved brief",
        r"model.{0,80}settings.{0,80}outside",
    ),
    "Video Prompt And Handoff": (
        r"two prompt blocks.{0,80}chat",
        r"pending selected scene still",
        r"separate ordered inputs",
        r"@image1\.\.n.{0,80}supplied",
        r"@imagen\+1.{0,80}scene appearance",
        r"no supplied references.{0,80}@image1",
        r"@video1.{0,80}motion.{0,80}camera.{0,80}timing",
        r"cannot freeze",
        r"caller.{0,80}extraction.{0,80}uploads.{0,80}submits.{0,80}qa",
        r"exact prompt.{0,80}confirm.{0,80}each submit",
        r"no runtime.{0,80}catalog.{0,80}task state.{0,80}manual-review invocation",
        r"save only on request",
        r"audio.{0,80}unchanged",
    ),
    "Selection And Invalidation": (
        r"provider success.{0,80}not selection",
        r"failed.{0,80}unselected.{0,80}pending",
        r"reuse.{0,80}matching selected still",
        r"mode.{0,80}source.{0,80}frame.{0,80}timestamp",
        r"brief.{0,80}mapping.{0,80}roles.{0,80}ordered references",
        r"prompt.{0,80}parameters.{0,80}model",
        r"operation.{0,80}transport.{0,80}schema.{0,80}evidence",
        r"output hash.{0,80}selection evidence",
        r"changes.{0,80}new video draft",
        r"retain.{0,80}historical",
        r"missing.{0,80}stale.{0,80}pending",
    ),
}


def visual_contract_errors(document: object) -> list[str]:
    if not isinstance(document, str) or not document.strip():
        return ["missing visual-reference contract"]
    errors = []
    for heading, patterns in CONTRACTS.items():
        sections = re.findall(
            rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", document,
        )
        if len(sections) != 1:
            errors.append(heading)
            continue
        text = " ".join(sections[0].lower().split())
        if any(re.search(pattern, text) is None for pattern in patterns):
            errors.append(heading)
    return errors


class SeedGenjutsuVisualReferenceTests(unittest.TestCase):
    def test_default_on_two_stage_contract_covers_both_modes_and_failures(self):
        self.assertTrue(GUIDE.is_file(), "Missing visual-reference guide")
        self.assertEqual(visual_contract_errors(GUIDE.read_text()), [])

    def test_empty_invalid_and_duplicate_sections_are_rejected(self):
        documents: tuple[object, ...] = (
            None, {}, [], "", " ", "## Policy\nscene_image_enabled: true",
        )
        for document in documents:
            with self.subTest(document=document):
                self.assertTrue(visual_contract_errors(document))
        self.assertTrue(GUIDE.is_file())
        self.assertIn("Policy", visual_contract_errors(GUIDE.read_text() + "\n## Policy\n"))

    def test_each_removed_safety_branch_is_detected(self):
        self.assertTrue(GUIDE.is_file())
        document = GUIDE.read_text()
        self.assertEqual(visual_contract_errors(document), [])
        for heading, patterns in CONTRACTS.items():
            for pattern in patterns:
                with self.subTest(heading=heading, pattern=pattern):
                    section = re.search(
                        rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", document,
                    )
                    if section is None:
                        self.fail(f"Missing section: {heading}")
                    normalized = " ".join(section.group(1).lower().split())
                    changed, count = re.subn(pattern, "", normalized)
                    self.assertGreaterEqual(count, 1)

                    def replace_section(match: re.Match[str], text: str = changed) -> str:
                        return match.group(1) + text + "\n"

                    replacement = re.sub(
                        rf"(?ms)(^## {re.escape(heading)}\n).*?(?=^## |\Z)",
                        replace_section,
                        document, count=1,
                    )
                    self.assertIn(heading, visual_contract_errors(replacement))

    def test_modes_grammar_qa_and_callers_link_the_correct_guide(self):
        for relative in (
            "SKILL.md", "references/restyle.md", "references/restyle-grammar.md",
            "references/restyle-qa.md", "references/motion-recast.md",
            "references/recast-grammar.md", "references/multi-subject-mapping.md",
            "references/guards-and-failures.md",
        ):
            with self.subTest(relative=relative):
                self.assertIn("visual-reference.md", (BUNDLE / relative).read_text())
        for relative in (
            "AGENTS.md", "README.md", ".agents/contracts/video-to-video-inputs.md",
            ".agents/skills/template-factory/SKILL.md",
            ".agents/skills/seedance-prompt/references/video-editing.md",
            ".agents/skills/sync-skills/SKILL.md",
        ):
            with self.subTest(relative=relative):
                self.assertIn("visual-reference.md", (ROOT / relative).read_text())
        metadata = (BUNDLE / "agents/openai.yaml").read_text()
        for concept in ("restyle", "motion", "default-on", "Do not upload or generate media"):
            self.assertIn(concept.lower(), metadata.lower())

    def test_active_wording_does_not_keep_obsolete_other_modes_optout(self):
        paths = [
            ROOT / "AGENTS.md", ROOT / "README.md",
            ROOT / ".agents/skills/template-factory/SKILL.md",
            ROOT / ".agents/skills/seedance-prompt/references/video-editing.md",
            *BUNDLE.rglob("*.md"), BUNDLE / "agents/openai.yaml",
        ]
        for path in paths:
            with self.subTest(path=path.name):
                self.assertNotRegex(
                    " ".join(path.read_text().lower().split()),
                    r"other (?:swap )?classes/modes.{0,20}(?:remain|stay|are) unchanged"
                    r"|other swap classes and modes remain unchanged"
                    r"|motion-recast, restyle and vfx-edit remain unchanged",
                )

    def test_restyle_and_motion_grammar_expose_enabled_and_explicit_off_paths(self):
        for name in ("restyle-grammar.md", "recast-grammar.md"):
            text = (BUNDLE / "references" / name).read_text()
            with self.subTest(name=name):
                self.assertIn("## Scene image enabled (default)", text)
                self.assertIn("## Scene image disabled (explicit off)", text)
                enabled = text.split("## Scene image enabled (default)\n", 1)[1].split(
                    "\n## Scene image disabled (explicit off)", 1,
                )[0]
                for concept in ("@ImageN+1", "@Image1", "PENDING", "appearance only"):
                    self.assertIn(concept, enabled)
                self.assertNotIn("first_frame:", enabled)

    def test_current_evals_include_no_reference_defaults_and_failure_matrix(self):
        cases = json.loads((BUNDLE / "evals/evals.json").read_text())["evals"]
        selected = [case for case in cases if case.get("category") == "visual-reference"]
        self.assertGreaterEqual(len(selected), 20)
        for mode in ("restyle", "motion-recast"):
            subset = [case for case in selected if case["mode"] == mode]
            self.assertTrue(
                {"no-ref", "ref-order", "off", "missing", "capability", "unavailable",
                 "modelpin", "reuse", "state", "candidate"}
                <= {case["scenario"] for case in subset},
            )
            default = next(case for case in subset if case["scenario"] == "no-ref")
            for concept in ("no supplied image", "approved brief", "actual full source frame"):
                self.assertIn(concept, default["prompt"].lower())
            self.assertIn("two prompt blocks", default["expected_output"].lower())
        prompts = " ".join(case["prompt"].lower() for case in selected)
        for concept in ("words-only", "no-image-generation", "canonical", "ambiguous",
                        "crossing", "board", "expired", "wrong destination"):
            self.assertIn(concept, prompts)
        for case in selected:
            with self.subTest(case=case["id"]):
                self.assertEqual(case["files"], [])
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["expected_output"].strip())
                self.assertGreaterEqual(len(case["expectations"]), 3)
                self.assertIn("no media or generation", " ".join(case["expectations"]).lower())
                self.assertNotRegex(json.dumps(case), r"https?://|file://|/Users/|/home/")

    def test_all_42_prior_eval_payloads_are_unchanged(self):
        cases = json.loads((BUNDLE / "evals/evals.json").read_text())["evals"]
        retained = [case for case in cases if case.get("category") != "visual-reference"]
        self.assertEqual(len(retained), 42)
        self.assertEqual(
            hashlib.sha256(json.dumps(retained, sort_keys=True).encode()).hexdigest(),
            "1d4eeb24df129c6de58e598968526d3a959e77b87d3127fb9ab9edc345f4ef5e",
        )


if __name__ == "__main__":
    unittest.main()
