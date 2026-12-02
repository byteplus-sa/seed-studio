import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-genjutsu"
REFERENCES = BUNDLE / "references"
EXAMPLES = (
    (
        "restyle-grammar.md", "restyle-example.md",
        b"## Worked example: terrace clip to claymation\n",
        "326daf049810ec0f6854d8f6de9b672ca86fe05ff9bf5ff4449dbfee9163c67c",
        "089f4bea2178b2d26faa78f9f0b8cf1814d7ea617d0a1592771bfd3b3d1dd43e",
    ),
    (
        "recast-grammar.md", "recast-example.md",
        b"## Worked example: two dancers, new cast, new location\n",
        "6eaec60cd999aab42a867002862668d4e0c7b7b7ffeec1db4dcf747701938f2f",
        "cd110e42fec8f6b41929940f3c8bb2c2df8892e13b41f81bf578642cce4a5be7",
    ),
    (
        "swap-templates.md", "swap-example.md",
        b"## Worked example: hand-held can to product\n",
        "92332fac6c252c447cb44e17605856c8bd091e288ad73e17a3e81eef86ed06ad",
        "ed96d68d08e943b103251e4342810db7caf0695985ec887f03b37c179ffa3006",
    ),
)


class SeedGenjutsuLazyExampleTests(unittest.TestCase):
    def test_rules_templates_and_anchor_lists_keep_pre_extraction_bytes(self):
        for source, _, heading, expected, _ in EXAMPLES:
            with self.subTest(source=source):
                document = (REFERENCES / source).read_bytes()
                self.assertEqual(document.count(heading), 1)
                rules, _, _ = document.partition(heading)
                self.assertEqual(hashlib.sha256(rules).hexdigest(), expected)

    def test_full_examples_keep_original_heading_content_and_caveat_bytes(self):
        for _, example, heading, _, expected in EXAMPLES:
            with self.subTest(example=example):
                path = REFERENCES / example
                self.assertTrue(path.is_file(), f"Missing optional example: {example}")
                document = path.read_bytes()
                self.assertEqual(document.count(heading), 1)
                _, marker, body = document.partition(heading)
                self.assertEqual(hashlib.sha256(marker + body).hexdigest(), expected)

    def test_original_headings_offer_only_explicitly_optional_example_links(self):
        for source, example, heading, _, _ in EXAMPLES:
            with self.subTest(source=source):
                document = (REFERENCES / source).read_bytes()
                self.assertEqual(document.count(heading), 1)
                _, marker, body = document.partition(heading)
                self.assertEqual(
                    marker + body,
                    heading + (
                        f"\nOptional: [Full worked example]({example}); "
                        "load only when an illustration is needed.\n"
                    ).encode(),
                )
                self.assertTrue((REFERENCES / example).is_file())

    def test_entrypoint_modes_and_other_references_do_not_eagerly_link_examples(self):
        for source, example, _, _, _ in EXAMPLES:
            for path in BUNDLE.rglob("*.md"):
                if path == REFERENCES / source:
                    continue
                with self.subTest(example=example, path=path.name):
                    self.assertNotIn(example, path.read_text())


if __name__ == "__main__":
    unittest.main()
