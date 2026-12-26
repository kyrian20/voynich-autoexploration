import copy
import hashlib
from pathlib import Path
import tempfile
import unittest

from run_integrated import (
    scientific_compare,
    validate_source_reuse,
    reference_audit_compare,
)


class IntegrationContracts(unittest.TestCase):
    def _audit(self):
        row = {'script': 'old.py', 'input': 'latin/vulgate.txt', 'lines': [7]}
        expected = {
            'files': [{'path': 'data/reference_corpora/latin/vulgate.txt',
                       'sha256': 'original', 'issue': True}],
            'issue_files': 1,
            'static_references': [row],
            'distinct_scripts_with_direct_reference': 1,
        }
        return expected, row

    def test_new_static_mentions_are_additive_without_changing_historical_facts(self):
        expected, _ = self._audit()
        actual = copy.deepcopy(expected)
        added = {'script': 'new.py', 'input': 'latin/vulgate.txt', 'lines': [9]}
        actual['static_references'].append(added)
        actual['distinct_scripts_with_direct_reference'] = 2

        result = reference_audit_compare(expected, actual)
        self.assertEqual(result['added_corpus_files'], [])
        self.assertEqual(result['added_static_references'], [added])
        self.assertEqual(reference_audit_compare(expected, expected),
                         {'added_corpus_files': [], 'added_static_references': []})

        changed = copy.deepcopy(actual)
        changed['files'][0]['sha256'] = 'changed'
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, changed)

        changed = copy.deepcopy(actual)
        changed['static_references'][0]['lines'] = [8]
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, changed)

        removed = copy.deepcopy(actual)
        removed['static_references'] = [added]
        removed['distinct_scripts_with_direct_reference'] = 1
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, removed)

        invalid = copy.deepcopy(actual)
        invalid['distinct_scripts_with_direct_reference'] = 1
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, invalid)

        invalid = copy.deepcopy(actual)
        invalid['static_references'].append(added)
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, invalid)

    def test_new_corpus_files_are_reported_but_historical_files_remain_strict(self):
        expected, _ = self._audit()
        actual = copy.deepcopy(expected)
        added = {'path': 'data/reference_corpora/latin/new.txt',
                 'sha256': 'new-hash', 'issue': False}
        actual['files'].append(added)
        result = reference_audit_compare(expected, actual)
        self.assertEqual(result['added_corpus_files'], [added])
        changed = copy.deepcopy(actual)
        changed['files'][0]['path'] = 'data/reference_corpora/latin/renamed.txt'
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, changed)

    def test_duplicate_inventory_keys_are_rejected(self):
        expected, _ = self._audit()
        duplicate = copy.deepcopy(expected)
        duplicate['files'].append(copy.deepcopy(duplicate['files'][0]))
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, duplicate)
        duplicate = copy.deepcopy(expected)
        duplicate['static_references'].append(copy.deepcopy(duplicate['static_references'][0]))
        with self.assertRaises(ValueError):
            reference_audit_compare(expected, duplicate)

    def test_only_interpreter_metadata_may_differ(self):
        a = {'python': '3.11', 'results': [{'gain': .01}], 'sha256': {'input': 'abc'}}
        b = copy.deepcopy(a)
        b['python'] = '3.12'
        scientific_compare(a, b)
        b['results'][0]['gain'] = .02
        with self.assertRaises(ValueError):
            scientific_compare(a, b)
        b = copy.deepcopy(a)
        b['sha256']['input'] = 'changed'
        with self.assertRaises(ValueError):
            scientific_compare(a, b)

    def test_quarantined_baseline_rejected_even_if_hash_matches(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / 'data/bad.txt'
            p.parent.mkdir()
            p.write_bytes(b'unchanged')
            inputs = {'raw_sources': [{
                'path': 'data/bad.txt',
                'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
            }]}
            review = {'excluded_from_new_language_baselines': [{'path': 'data/bad.txt'}]}
            with self.assertRaises(ValueError):
                validate_source_reuse(root, inputs, review)

    def test_source_drift_rejected_and_original_not_changed(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / 'data/good.txt'
            p.parent.mkdir()
            p.write_bytes(b'good')
            inputs = {'raw_sources': [{
                'path': 'data/good.txt',
                'sha256': hashlib.sha256(b'good').hexdigest(),
            }]}
            review = {'excluded_from_new_language_baselines': []}
            validate_source_reuse(root, inputs, review)
            p.write_bytes(b'drift')
            with self.assertRaises(ValueError):
                validate_source_reuse(root, inputs, review)
            self.assertEqual(p.read_bytes(), b'drift')

    def test_duplicate_review_path_rejected(self):
        with self.assertRaises(ValueError):
            validate_source_reuse(
                Path('/tmp'),
                {'raw_sources': []},
                {'excluded_from_new_language_baselines': [
                    {'path': 'data/x'}, {'path': 'data/x'}
                ]},
            )

    def test_symlink_escape_from_canonical_data_tree_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / 'repo'
            data = root / 'data'
            data.mkdir(parents=True)
            outside = Path(d) / 'outside.txt'
            outside.write_text('external')
            link = data / 'linked.txt'
            link.symlink_to(outside)
            inputs = {'raw_sources': [{
                'path': 'data/linked.txt',
                'sha256': hashlib.sha256(b'external').hexdigest(),
            }]}
            review = {'excluded_from_new_language_baselines': []}
            with self.assertRaises(ValueError):
                validate_source_reuse(root, inputs, review)

    def test_symlinked_data_root_outside_repository_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / 'repo'
            root.mkdir()
            outside = Path(d) / 'outside'
            outside.mkdir()
            (root / 'data').symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                validate_source_reuse(
                    root,
                    {'raw_sources': []},
                    {'excluded_from_new_language_baselines': []},
                )


if __name__ == '__main__':
    unittest.main()
