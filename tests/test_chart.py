"""Exhaustive comparison with a separately transcribed source chart."""
import json
from pathlib import Path
import unittest

import clips
from engine import Session

CHART = json.loads((Path(__file__).resolve().parents[1] / 'docs/chart.json').read_text())
GRAPH = CHART['questions']


def chart_paths(question=CHART['root'], steps=()):
    if question in {attribute for attribute, _ in steps}:
        raise AssertionError('The source chart contains a cycle.')
    for value, destination in GRAPH[question].items():
        path = steps + ((question, value),)
        if destination.startswith('='):
            yield path, destination[1:]
        else:
            assert destination.startswith('?'), destination
            yield from chart_paths(destination[1:], path)


PATHS = tuple(chart_paths())


class ChartTests(unittest.TestCase):
    def test_every_complete_source_path(self):
        visited_questions = set()
        visited_edges = set()
        reached_instruments = set()
        for path, instrument in PATHS:
            with self.subTest(path=path, expected=instrument):
                session = Session()
                for attribute, value in path:
                    question = session.question
                    self.assertIsNotNone(question, f'Missing {attribute}')
                    self.assertIsNone(session.result)
                    self.assertEqual(question.attribute, attribute)
                    self.assertEqual({str(o.value) for o in question.options}, set(GRAPH[attribute]))
                    self.assertEqual(question.mode, 'single')
                    self.assertEqual(sum(f.template.name == 'active-question' for f in session._env.facts()), 1)
                    self.assertTrue(all(isinstance(o.value, clips.Symbol) for o in question.options))
                    symbol = next(o.value for o in question.options if o.value == value)
                    session.answer((symbol,))
                    answers = [f for f in session._env.facts()
                               if f.template.name == 'answer' and f['attribute'] == attribute]
                    self.assertEqual(len(answers), 1)
                    self.assertIsInstance(answers[0]['value'], clips.Symbol)
                    self.assertEqual(answers[0]['value'], symbol)
                    visited_questions.add(attribute)
                    visited_edges.add((attribute, value))
                self.assertIsNone(session.question)
                self.assertIsNotNone(session.result)
                self.assertEqual(session.result.instrument, instrument)
                self.assertEqual(sum(f.template.name == 'conclusion' for f in session._env.facts()), 1)
                reached_instruments.add(instrument)
        self.assertEqual(visited_questions, set(GRAPH))
        self.assertEqual(visited_edges, {(q, v) for q, choices in GRAPH.items() for v in choices})
        self.assertEqual(reached_instruments, {d[1:] for options in GRAPH.values()
                                              for d in options.values() if d.startswith('=')})

    def test_reset_contains_no_answers_or_precomputed_solutions(self):
        session = Session()
        session._env.reset()
        names = {f.template.name for f in session._env.facts()}
        self.assertEqual(names, {'question'})

    def test_decisions_are_not_hidden_in_rule_actions(self):
        session = Session()
        for rule in session._env.rules():
            with self.subTest(rule=rule.name):
                source = str(rule)
                actions = source.split('=>', 1)[1]
                self.assertNotRegex(actions, r'\((if|while|loop-for-count|switch|foreach)\b')
                self.assertNotIn('salience', source)

    def test_invalid_answers_leave_current_question_unchanged(self):
        for values in [(), ('age-0-5',), (clips.Symbol('unknown'),),
                       (clips.Symbol('age-0-5'), clips.Symbol('age-6-12')),
                       (clips.Symbol('age-0-5'), clips.Symbol('age-0-5'))]:
            with self.subTest(values=values):
                session = Session()
                before = session.question
                with self.assertRaises(ValueError):
                    session.answer(values)
                self.assertEqual(session.question, before)
                self.assertFalse(any(f.template.name == 'answer' for f in session._env.facts()))

    def test_completed_session_rejects_another_answer(self):
        session = Session()
        for value in ['age-0-5', 'yes']:
            session.answer((next(o.value for o in session.question.options if o.value == value),))
        with self.assertRaises(ValueError):
            session.answer((clips.Symbol('yes'),))
        self.assertEqual(session.result.instrument, 'violin')


if __name__ == '__main__':
    print(f'{len(GRAPH)} questions; {sum(map(len, GRAPH.values()))} labeled edges; {len(PATHS)} complete paths')
    unittest.main()
