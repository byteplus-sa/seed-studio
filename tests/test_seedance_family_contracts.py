import json
import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / ".agents/skills"


class SeedanceFamilyContractsTests(unittest.TestCase):
    def text(self, relative):
        return " ".join((SKILLS / relative).read_text().lower().split())

    def factory_storyboard_delegate(self):
        entrypoint = (SKILLS / "template-factory/SKILL.md").read_text()
        link = re.search(
            r"Author storyboard prompts per \[storyboard-prompts\.md\]\(([^)]+)\)",
            entrypoint,
        )
        if link is None:
            self.fail("Factory storyboard delegate link is missing")
        delegate = SKILLS / "template-factory" / link.group(1)
        self.assertEqual(
            delegate, SKILLS / "template-factory/references/storyboard-prompts.md",
        )
        return " ".join(delegate.read_text().lower().split())

    def assert_no_named_board_routes(self, text):
        board = r"(?<!non-)\b(?:panel|storyboard|board|grid cell|thumbnail)\b"
        redraw = r"(?:re-?author|redraw|repaint|rebuild|regenerat\w*|fresh render)"
        anchor = (
            r"(?:video keyframe|first[- ]frame|last[- ]frame|"
            r"opening reference|closing anchor|r2v|motion reference)"
        )
        binding = r"\b(?:attach|bind|feed|upload|use)\b"
        routes = (
            (
                rf"{board}.*?\b(?:must|should|can|may)\b.*?"
                rf"(?:become|serve|use|{redraw}).*?{anchor}"
            ),
            rf"{redraw}.*?{board}.*?\b(?:as|for|into)\b.*?{anchor}",
            rf"{binding}.*?(?:{board}|{redraw}).*?{anchor}",
        )
        prohibition = r"\b(?:never|do not|don't|cannot|can't|must not|should not|may not)\s*$"
        negated_match = r"\b(?:not|never|cannot|can't|don't)\b"
        previous_redraw = False
        clauses = re.split(
            r"[.!?;]|\b(?:but|however|instead)\b",
            " ".join(text.lower().split()),
        )
        for clause in clauses:
            active_routes = list(routes)
            if previous_redraw:
                active_routes.append(
                    rf"{binding}.*?\b(?:it|the result|that render)\b.*?{anchor}",
                )
            for route in active_routes:
                for match in re.finditer(route, clause):
                    prohibited = (
                        re.search(prohibition, clause[:match.start()]) is not None
                        or re.search(negated_match, match.group()) is not None
                    )
                    self.assertTrue(prohibited, "board-redraw conditioning route")
            redraw_match = re.search(rf"{redraw}.*{board}", clause)
            previous_redraw = (
                redraw_match is not None
                and re.search(prohibition, clause[:redraw_match.start()]) is None
                and re.search(negated_match, redraw_match.group()) is None
            )

    def assert_factory_planning_handoff(self, text):
        self.assert_no_named_board_routes(text)
        for concept in (
            "planning-image authoring only", "regenerating from a panel prompt",
            "preserves planning origin", "planning-only", "animatics",
            "first/last-frame", "r2v", "motion", "translate", "text",
        ):
            self.assertIn(concept, text)

    def test_factory_loaded_delegate_matches_board_owner_and_video_slot_handoff(self):
        delegate = self.factory_storyboard_delegate()
        self.assert_factory_planning_handoff(delegate)
        for path in (
            "seedream-storyboard/SKILL.md",
            "template-factory/SKILL.md",
        ):
            with self.subTest(path=path):
                owner = self.text(path)
                for concept in ("planning-only", "panels", "grids", "crops",
                                "translate", "text", "production still"):
                    self.assertIn(concept, owner)
        self.assertIn(
            "regenerating a standalone from its panel prompt is not independence",
            self.text("seedream-storyboard/SKILL.md"),
        )

    def test_factory_handoff_rejects_alternate_redraw_routes_even_with_origin_fence(self):
        delegate = self.factory_storyboard_delegate()
        self.assert_factory_planning_handoff(delegate)
        for directive in (
            "Repaint the selected thumbnail without labels as the opening reference.",
            "Rebuild the grid cell in full color for a last-frame closing anchor.",
            "A cleaned board may serve as an R2V reference after selection.",
            "Regenerate the panel from its saved prompt as the motion reference.",
            "Attach the fresh render from the recorded beat as the first-frame image.",
        ):
            with (
                self.subTest(directive=directive),
                self.assertRaisesRegex(AssertionError, "board-redraw conditioning route"),
            ):
                self.assert_factory_planning_handoff(
                    f"{delegate} {directive.lower()}",
                )

    def test_factory_handoff_rejects_direct_and_adjacent_sentence_board_bindings(self):
        delegate = self.factory_storyboard_delegate()
        for directive in (
            "Bind the selected storyboard panel as the first-frame image.",
            "Upload the grid cell as an R2V reference.",
            "Use the thumbnail as the opening reference.",
            (
                "Regenerate the selected panel from its recorded prompt. "
                "Bind the result as the last-frame image."
            ),
            (
                "Repaint the thumbnail in full color. "
                "Use it as the motion reference."
            ),
            (
                "Never bind the storyboard panel as the first-frame image, "
                "use the storyboard panel as the last-frame image."
            ),
        ):
            with (
                self.subTest(directive=directive),
                self.assertRaisesRegex(AssertionError, "board-redraw conditioning route"),
            ):
                self.assert_factory_planning_handoff(
                    f"{delegate} {directive.lower()}",
                )

    def test_factory_handoff_accepts_safe_prohibitions_and_independent_inputs(self):
        delegate = self.factory_storyboard_delegate()
        for directive in (
            "Never regenerate the selected panel as the first-frame image.",
            "Do not repaint the thumbnail as the opening reference.",
            "The board must not serve as an R2V reference.",
            "Never bind the storyboard panel as the first-frame image.",
            (
                "Regenerate the selected panel for planning-image authoring only. "
                "Do not bind the result as the last-frame image."
            ),
            (
                "Use the independently authored non-board production still "
                "as the first-frame image."
            ),
            "Use the independent animated blockout as the motion reference.",
            (
                "Never regenerate the selected panel. "
                "Bind the independently authored production still as the first-frame image."
            ),
            (
                "Never regenerate the selected panel as the first-frame image; "
                "instead use the independent animated blockout as the motion reference."
            ),
        ):
            with self.subTest(directive=directive):
                self.assert_factory_planning_handoff(
                    f"{delegate} {directive.lower()}",
                )

    def test_storyboard_loaded_panel_recipe_is_planning_only(self):
        entrypoint = (SKILLS / "seedream-storyboard/SKILL.md").read_text()
        link = re.search(
            r"\[Panel And Grid Prompts\]\(([^)]+)\)", entrypoint,
        )
        if link is None:
            self.fail("Storyboard panel recipe link is missing")
        delegate = SKILLS / "seedream-storyboard" / link.group(1)
        self.assertEqual(
            delegate,
            SKILLS / "seedream-storyboard/references/panel-and-grid-prompts.md",
        )
        text = " ".join(delegate.read_text().lower().split())
        self.assertNotIn("become a video keyframe", text)
        for concept in (
            "planning-image authoring only", "preserves planning origin",
            "../skill.md#seedance-handoff", "independent",
        ):
            self.assertIn(concept, text)
        self.assert_no_named_board_routes(text)
        for concept in (
            "exact", "model", "operation", "transport",
            "hashes", "lineage", "qa", "historical",
        ):
            self.assertIn(concept, self.text("seedream-storyboard/SKILL.md"))

    def test_named_board_route_controls_accept_empty_and_unrelated_text(self):
        for text in ("", " ", "Preserve the source timing.", "Version 2.5 remains selected."):
            with self.subTest(text=text):
                self.assert_no_named_board_routes(text)

    def test_factory_preserves_independent_stills_and_blockouts_with_existing_gates(self):
        delegate = self.factory_storyboard_delegate()
        self.assert_factory_planning_handoff(delegate)
        for text in (delegate, self.text("seedream-storyboard/SKILL.md")):
            for concept in (
                "independently authored", "selected", "text-free", "non-board",
                "production still", "independent animated blockout", "exact",
                "model", "operation", "transport", "role",
                "current canonical hashes", "source lineage", "artifact-specific qa",
                "motion and appearance", "preserve historical",
            ):
                self.assertIn(concept, text)

    def test_remaining_board_owners_reject_origin_laundering(self):
        for path in (
            "seedance-prompt/references/parameter-reference.md",
            "seedream-storyboard/SKILL.md",
            "seedream-storyboard/references/scene-density.md",
        ):
            with self.subTest(path=path):
                text = self.text(path)
                for concept in (
                    "grids", "panels", "crops", "animatics", "planning-only",
                    "crop", "cleanup", "approval", "selection", "hash",
                    "board-derived regeneration", "do not change planning origin",
                    "translate", "text", "historical",
                ):
                    self.assertIn(concept, text)
                for stale in (
                    "submit only the promoted panel",
                    "submit only the two promoted panels",
                    "submit the approved panel",
                    "promote only approved panels to video keyframes",
                    "a storyboard panel may later become a keyframe",
                    "bind the whole grid in a seedance prompt only when",
                    "when a board is bound to a seedance prompt",
                    "hand a board that conditions a seedance prompt",
                    "approved-panel and explicit supported-conditioning rules",
                ):
                    self.assertNotIn(stale, text)

    def test_remaining_board_owners_preserve_independent_eligible_inputs(self):
        for path in (
            "seedance-prompt/references/parameter-reference.md",
            "seedream-storyboard/SKILL.md",
            "seedream-storyboard/references/scene-density.md",
        ):
            with self.subTest(path=path):
                text = self.text(path)
                for concept in (
                    "independently authored", "text-free", "non-board",
                    "production still", "independent animated blockout",
                    "exact", "model", "operation", "transport", "role",
                    "source lineage", "qa",
                ):
                    self.assertIn(concept, text)
                self.assertIn("preserve historical", text)

    def test_studio_02_consolidated_references_and_review_keep_board_origin(self):
        paths = (
            "seedance-prompt/references/reference-inputs.md",
            "seedance-prompt/references/parameter-reference.md",
            "seedance-prompt/references/keyframes-storyboards-blockouts.md",
            "prompt-review/references/review-checklists.md",
        )
        for path in paths:
            with self.subTest(path=path):
                text = self.text(path)
                for concept in ("grids", "panels", "crops", "animatics",
                                "planning-only", "independent", "production still",
                                "selection", "hash", "origin"):
                    self.assertIn(concept, text)
                for stale in ("submit only the promoted panel",
                              "submit the approved panel",
                              "eligible storyboard conditioning",
                              "optional monochrome conditioning",
                              "@image 1 is a planning sheet",
                              "intentional conditioning exception"):
                    self.assertNotIn(stale, text)

    def test_studio_03_full_take_preserves_separate_picture_and_sound_spans(self):
        text = self.text("seed-genjutsu/references/audio-and-lipsync.md")
        for concept in ("picture", "sound", "independent", "fractional",
                        "offset", "audio tail", "full", "delivery", "unresolved",
                        "retain", "original", "explicit", "derivative"):
            self.assertIn(concept, text)
        self.assertNotIn("trim the saved audio to the exact span bound", text)
        self.assertIn("do not use `-shortest`", text)
        self.assertIn("do not pad", text)
        self.assertIn("matching excerpt", text)
        self.assertIn("exact authorized", text)
        self.assertIn("listening", text)
        self.assertIn("selected, supported role", text)

    def test_studio_03_audio_span_evals_cover_tails_equal_shorter_and_authorized_probe(self):
        data = json.loads((SKILLS / "seed-genjutsu/evals/evals.json").read_text())
        cases = {case["id"]: case for case in data["evals"]}
        scenarios = {
            "motion-recast-104": ("8.375", "9.000", "no probe"),
            "motion-recast-105": ("8.375", "8.375", "equal"),
            "motion-recast-106": ("9.000", "8.375", "no padding"),
            "motion-recast-107": ("2.125", "4.500", "only"),
            "motion-recast-108": ("full take", "probe", "not authorized"),
        }
        for case_id, concepts in scenarios.items():
            with self.subTest(case=case_id):
                self.assertIn(case_id, cases)
                case = cases[case_id]
                for concept in concepts:
                    self.assertIn(concept, case["prompt"].lower())
                expectations = " ".join(case["expectations"]).lower()
                self.assertIn("original", expectations)
                self.assertIn("no", expectations)
                self.assertTrue(case["expected_output"].strip())
                self.assertEqual(case["files"], [])
                self.assertGreaterEqual(len(case["expectations"]), 3)

    def test_recast_preserves_fractional_source_and_audio_tail(self):
        for relative in ("seed-genjutsu/references/motion-recast.md",
                         "seed-genjutsu/references/recast-grammar.md"):
            with self.subTest(relative=relative):
                text = self.text(relative)
                self.assertIn("fractional", text)
                self.assertIn("audio tail", text)
                self.assertNotIn("trim to whole seconds", text)
                self.assertNotIn("whole-second source length", text)

    def test_recast_probes_require_explicit_selection(self):
        text = self.text("seed-genjutsu/references/motion-recast.md")
        self.assertIn("probes are opt-in", text)
        self.assertNotIn("start them with their own 480p probe", text)
        self.assertNotIn("starts with its own 480p probe", text)
        self.assertIn("full-duration", text)

    def test_restoration_first_draft_is_not_final_resolution(self):
        text = self.text("seedance-restoration/SKILL.md")
        self.assertNotIn("`resolution` 1080p", text)
        self.assertIn("first-pass", text)
        self.assertIn("final delivery target", text)
        self.assertIn('`resolution: "480p"`', text)
        self.assertIn("`draft: true`", text)
        self.assertIn("draft_task_id", text)

    def test_restoration_does_not_accept_blanket_timing_drift(self):
        text = self.text("seedance-restoration/SKILL.md")
        self.assertIn("fractional", text)
        self.assertIn("measured", text)
        self.assertNotIn("trim to ≤29s", text)
        self.assertNotIn("±0.3s", text)

    def test_preservation_evals_cover_empty_denied_and_changed_inputs(self):
        for skill in ("seed-genjutsu", "seedance-restoration"):
            with self.subTest(skill=skill):
                data = json.loads((SKILLS / skill / "evals/evals.json").read_text())
                cases = data["evals"]
                if skill == "seed-genjutsu":
                    cases = [case for case in cases if case["id"].startswith("motion-recast-")]
                self.assertEqual(data["skill_name"], skill)
                self.assertEqual(len(cases), len({case["id"] for case in cases}))
                prompts = " ".join(case["prompt"].lower() for case in cases)
                for scenario in ("fractional", "no source", "no probe", "changed"):
                    self.assertIn(scenario, prompts)
                for case in cases:
                    self.assertTrue(case["expected_output"].strip())
                    self.assertEqual(case["files"], [])
                    self.assertGreaterEqual(len(case["expectations"]), 3)
                if skill == "seed-genjutsu":
                    crowded = next(case for case in cases if case["id"] == "motion-recast-4")
                    self.assertNotIn("exceed the recommended",
                                     crowded["expected_output"].lower())
                    self.assertIn("evidence", crowded["expected_output"].lower())


if __name__ == "__main__":
    unittest.main()
