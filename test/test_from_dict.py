import unittest

import markovify


class FromDictTest(unittest.TestCase):
    def setUp(self):
        self.model = markovify.Text("One short sentence.")

    def test_disable_original_retention(self):
        restored = markovify.Text.from_dict(self.model.to_dict(), retain_original=False)

        self.assertFalse(restored.retain_original)
        self.assertFalse(hasattr(restored, "parsed_sentences"))
        self.assertEqual(restored.make_sentence(), "One short sentence.")

    def test_custom_sentence_filter(self):
        restored = markovify.Text.from_dict(
            self.model.to_dict(), reject_reg="forbidden"
        )

        self.assertFalse(restored.test_sentence_input("A forbidden sentence."))
        self.assertTrue(restored.test_sentence_input("An allowed sentence."))

    def test_default_original_retention(self):
        restored = markovify.Text.from_dict(self.model.to_dict())

        self.assertTrue(restored.retain_original)
        self.assertEqual(restored.parsed_sentences, self.model.parsed_sentences)
        self.assertIsNone(restored.make_sentence())
