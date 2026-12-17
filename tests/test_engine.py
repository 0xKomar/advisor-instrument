"""Behavioral tests against the supplied Instrument Flow Chart."""
import importlib.util
import unittest


class SessionTests(unittest.TestCase):
    def session(self):
        self.assertIsNotNone(importlib.util.find_spec('engine'), 'Session engine is not implemented')
        from engine import Session
        return Session()

    def choose(self, session, attribute, value):
        self.assertEqual(session.question.attribute, attribute)
        option = next(option for option in session.question.options if option.value == value)
        session.answer((option.value,))

    def test_child_prodigy_is_violin(self):
        session = self.session()
        self.assertTrue(hasattr(session, 'answer'), 'Answer submission is not implemented')
        self.choose(session, 'age-range', 'age-0-5')
        self.choose(session, 'child-prodigy', 'yes')
        self.assertIsNone(session.question)
        self.assertEqual(session.result.instrument, 'violin')
        self.assertEqual(session.result.text, 'Violin')

    def assert_path(self, steps, expected):
        session = self.session()
        for attribute, value in steps:
            self.assertIsNotNone(session.question, f'Missing question {attribute}')
            self.choose(session, attribute, value)
        self.assertIsNotNone(session.result, f'Missing result {expected}')
        self.assertEqual(session.result.instrument, expected)
        self.assertIsNone(session.question)

    def test_practice_gives_piano_for_school_age_and_young_nonprodigy(self):
        for prefix in [ [('age-range', 'age-6-12')],
                        [('age-range', 'age-0-5'), ('child-prodigy', 'happy-to-play')] ]:
            with self.subTest(prefix=prefix):
                self.assert_path(prefix + [('practice-time', 'yes')], 'piano')

    def test_unlimited_resources_give_harp(self):
        self.assert_path([('age-range', 'age-13-plus'), ('unlimited-resources', 'yes')], 'harp')

    def test_no_musical_ability_gives_comb(self):
        self.assert_path([('age-range', 'age-13-plus'), ('unlimited-resources', 'not-really'), ('musical-ability', 'not-an-iota')], 'comb-and-tissue-paper')

    def test_nerves_of_steel_or_not_choose_horn_or_piano(self):
        prefix = [('age-range', 'age-13-plus'), ('unlimited-resources', 'not-really'), ('musical-ability', 'amazing')]
        for value, expected in [('steel', 'french-horn'), ('not-quite', 'piano')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('nerves', value)], expected)

    def test_composer_mozart_gives_piano(self):
        self.assert_path([('age-range', 'age-13-plus'), ('unlimited-resources', 'not-really'), ('musical-ability', 'some'), ('composer', 'yes'), ('composer-style', 'mozart')], 'piano')

    def test_family_mad_gives_recorder(self):
        self.assert_path([('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'wouldnt-i-just')], 'recorder')

    def test_mccartney_connector_gives_acoustic_guitar(self):
        self.assert_path([('age-range', 'age-13-plus'), ('unlimited-resources', 'not-really'), ('musical-ability', 'some')] + [('composer', 'yes'), ('composer-style', 'mccartney')], 'acoustic-guitar')

    def test_centre_of_attention_star_gives_piano(self):
        self.assert_path([('age-range', 'age-13-plus'), ('unlimited-resources', 'not-really'), ('musical-ability', 'some')] + [('composer', 'not-particularly'), ('centre-of-attention', 'star')], 'piano')

    def test_church_home_gives_organ_from_child_and_adult_context(self):
        for prefix in [[('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat')], [('age-range', 'age-13-plus'), ('unlimited-resources', 'not-really'), ('musical-ability', 'some')] + [('composer', 'not-particularly'), ('centre-of-attention', 'team-player')]]:
            with self.subTest(prefix=prefix):
                self.assert_path(prefix + [('house-space', 'church')], 'organ')

    def test_orchestra_noise_arrow_returns_to_piano(self):
        self.assert_path([('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat')] + [('house-space', 'plenty'), ('orchestra', 'too-many-people')], 'piano')

    def test_heavyweights_jazz_answers_give_double_bass_or_tuba(self):
        prefix = [('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat')] + [('house-space', 'plenty'), ('orchestra', 'symphony'), ('heavy-weights', 'superman')]
        for value, expected in [('sure-thing', 'double-bass'), ('noise', 'tuba')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('jazz', value)], expected)

    def test_compact_house_nice_neighbours_folk_or_digital(self):
        prefix = [('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat')] + [('house-space', 'compact'), ('neighbours', 'quite-nice')]
        for value, expected in [('flowers', 'acoustic-guitar'), ('not-a-hippy', 'digital-piano')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('folk-music', value)], expected)

    def test_hostile_neighbours_rhythm_percussion_or_trombone(self):
        prefix = [('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat')] + [('house-space', 'compact'), ('neighbours', 'with-a-passion')]
        for value, expected in [('human-metronome', 'percussion'), ('ok', 'trombone')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('rhythm-timing', value)], expected)

    def test_baroque_sitteth_lute_standeth_harpsichord_as_printed(self):
        prefix = [('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat')] + [('house-space', 'plenty'), ('orchestra', 'baroque')]
        for value, expected in [('sitteth', 'lute'), ('standeth', 'harpsichord')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('sit-or-stand', value)], expected)

    def test_dry_players_joke_answers_choose_viola_or_cello(self):
        prefix = [('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat'), ('house-space', 'plenty'), ('orchestra', 'symphony'), ('heavy-weights', 'not-a-wimp')] + [('condensation', 'stay-dry')]
        for value, expected in [('sensitive', 'cello'), ('good-laugh', 'viola')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('jokes', value)], expected)

    def test_real_challenge_gives_oboe(self):
        self.assert_path([('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat'), ('house-space', 'plenty'), ('orchestra', 'symphony'), ('heavy-weights', 'not-a-wimp')] + [('condensation', 'music-above-hygiene'), ('challenge', 'bring-it-on')], 'oboe')

    def test_reeds_challenge_gives_bassoon(self):
        self.assert_path([('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat'), ('house-space', 'plenty'), ('orchestra', 'symphony'), ('heavy-weights', 'not-a-wimp')] + [('condensation', 'music-above-hygiene'), ('challenge', 'life-too-short'), ('reeds', 'like-challenge')], 'bassoon')

    def test_no_reeds_loud_trumpet_elegant_flute(self):
        prefix = [('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat'), ('house-space', 'plenty'), ('orchestra', 'symphony'), ('heavy-weights', 'not-a-wimp')] + [('condensation', 'music-above-hygiene'), ('challenge', 'life-too-short'), ('reeds', 'too-much-hassle')]
        for value, expected in [('louder', 'trumpet'), ('elegant', 'flute')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('sound-style', value)], expected)

    def test_cover_band_solo_saxophone_or_clarinet(self):
        prefix = [('age-range', 'age-6-12'), ('practice-time', 'just-playing'), ('family-mad', 'not-a-brat'), ('house-space', 'plenty'), ('orchestra', 'symphony'), ('heavy-weights', 'not-a-wimp')] + [('condensation', 'music-above-hygiene'), ('challenge', 'life-too-short'), ('reeds', 'manual-tasks')]
        for value, expected in [('own-solo', 'saxophone'), ('definitely-not', 'clarinet')]:
            with self.subTest(value=value):
                self.assert_path(prefix + [('cover-band', value)], expected)

    def test_initial_question_is_age_with_original_ranges(self):
        session = self.session()
        self.assertEqual(session.question.attribute, 'age-range')
        self.assertEqual([o.label for o in session.question.options], ['0-5', '6-12', '13+'])
        self.assertIsNone(session.result)


if __name__ == '__main__':
    unittest.main()
