# Copyright 2026 lightcoloror. SPDX-License-Identifier: Apache-2.0
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

from local_rough_cut import cli
from local_rough_cut.errors import ContractError


class DemoReviewTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.gettempdir()) / ('rough-cut-demo-review-' + uuid4().hex)

    def test_success_uses_existing_commands_and_labels_human_review(self):
        def demo(root):
            root.mkdir()
        with patch.object(cli, 'demo', side_effect=demo) as run_demo, \
             patch.object(cli, 'review') as run_review, \
             patch.object(cli, 'retime_srt') as run_srt:
            summary = cli.demo_review(self.root)
        run_demo.assert_called_once_with(self.root.resolve())
        run_review.assert_called_once_with(self.root.resolve() / 'plan/plan.json', self.root.resolve() / 'boundary-review')
        self.assertTrue(run_srt.call_args.kwargs['reviewed'])
        self.assertEqual(run_srt.call_args.args[1].name, 'synthetic-subtitles.srt')
        result = json.loads(summary.read_text(encoding='utf-8'))
        self.assertEqual(result['human_playback'], 'not_verified')
        self.assertEqual(result['status'], 'technical_demo_completed')

    def test_failure_does_not_create_completion_summary(self):
        def demo(root):
            root.mkdir()
        with patch.object(cli, 'demo', side_effect=demo), \
             patch.object(cli, 'review', side_effect=ContractError('synthetic failure')), \
             patch.object(cli, 'retime_srt') as run_srt:
            with self.assertRaises(ContractError):
                cli.demo_review(self.root)
        self.assertFalse((self.root / 'demo-review.json').exists())
        run_srt.assert_not_called()

    def test_existing_output_is_refused(self):
        self.root.mkdir()
        (self.root / 'keep.txt').write_text('keep', encoding='utf-8')
        with self.assertRaises(ContractError):
            cli.demo_review(self.root)
        self.assertEqual((self.root / 'keep.txt').read_text(encoding='utf-8'), 'keep')


if __name__ == '__main__':
    unittest.main()
