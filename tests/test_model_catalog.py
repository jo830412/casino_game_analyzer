import unittest

from model_catalog import MODEL_IDS, model_display_name


class ModelCatalogTests(unittest.TestCase):
    def test_model_ids_preserve_supported_provider_values(self):
        self.assertEqual(
            [
                "gemini-4-hydrogen",
                "gemini-4-neon",
                "gemini-4-carbon",
                "gemini-3.5-flash-lite",
            ],
            MODEL_IDS,
        )

    def test_model_ids_have_clear_user_facing_labels(self):
        self.assertEqual(
            [
                "Gemini 4 Hydrogen（推薦）",
                "Gemini 4 Neon（付費）",
                "Gemini 4 Carbon（付費）",
                "Gemini 3.5 Flash-Lite（省成本）",
            ],
            [model_display_name(model_id) for model_id in MODEL_IDS],
        )

    def test_historical_model_ids_keep_their_labels(self):
        self.assertEqual(
            "Gemini 3.5 Flash（推薦）",
            model_display_name("gemini-3.5-flash"),
        )
        self.assertEqual(
            "Gemini 3 Flash Preview（較低成本／預覽版）",
            model_display_name("gemini-3-flash-preview"),
        )
        self.assertEqual(
            "Gemini 3.1 Pro Preview（高品質／付費）",
            model_display_name("gemini-3.1-pro-preview"),
        )
        self.assertEqual(
            "Gemini 2.5 Flash（省成本）",
            model_display_name("gemini-2.5-flash"),
        )
        self.assertEqual(
            "Gemini 2.5 Pro（舊版高品質）",
            model_display_name("gemini-2.5-pro"),
        )

    def test_unknown_historical_model_keeps_its_original_id(self):
        self.assertEqual(
            "gemini-retired-model",
            model_display_name("gemini-retired-model"),
        )


if __name__ == "__main__":
    unittest.main()
