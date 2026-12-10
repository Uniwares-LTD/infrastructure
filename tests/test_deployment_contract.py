"""Image-owned diagnostics flag: opt-in per environment, production included."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from deployment_contract import load, project

APP = ROOT / 'tests/fixtures/application/deploy'


class DiagnosticsFlagTests(unittest.TestCase):
    def test_any_environment_may_turn_diagnostics_on(self):
        contract = load(APP / 'contract.json')
        for environment in ('staging', 'production'):
            config = json.loads((APP / f'environments/{environment}.json').read_text(encoding='utf-8'))
            for value in ('true', 'false'):
                config['runtime']['DIAGNOSTICS_ENABLED'] = value
                self.assertNotIn('DIAGNOSTICS_ENABLED', project(config, contract)['runtime'])
            for value in ('yes', '', None, True):
                config['runtime']['DIAGNOSTICS_ENABLED'] = value
                with self.assertRaises(ValueError): project(config, contract)


if __name__ == '__main__':
    unittest.main()
