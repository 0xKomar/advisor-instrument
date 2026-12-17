"""Domain-independent adapter between a GUI and CLIPS."""
from dataclasses import dataclass
from pathlib import Path

import clips


@dataclass(frozen=True)
class Option:
    value: clips.Symbol
    label: str


@dataclass(frozen=True)
class Question:
    attribute: clips.Symbol
    text: str
    mode: clips.Symbol
    options: tuple[Option, ...]


@dataclass(frozen=True)
class Result:
    instrument: clips.Symbol
    text: str


class Session:
    def __init__(self):
        self._env = clips.Environment()
        knowledge = Path(__file__).resolve().parent / 'knowledge'
        self._env.load(str(knowledge / 'model.clp'))
        self._env.load(str(knowledge / 'rules.clp'))
        self._env.reset()
        self._env.run()

    def answer(self, values):
        question = self.question
        if question is None:
            raise ValueError('There is no question awaiting an answer.')
        selected = tuple(values)
        allowed = {option.value for option in question.options}
        if (not selected or len(set(selected)) != len(selected)
                or any(not isinstance(value, clips.Symbol) or value not in allowed
                       for value in selected)
                or (question.mode == 'single' and len(selected) != 1)):
            raise ValueError('Select a valid answer to the current question.')
        for value in selected:
            self._env.find_template('answer').assert_fact(
                attribute=question.attribute, value=value)
        for fact in list(self._env.facts()):
            if fact.template.name == 'active-question':
                fact.retract()
        self._env.run()

    @property
    def question(self):
        active = [f for f in self._env.facts() if f.template.name == 'active-question']
        if not active:
            return None
        attribute = active[0]['attribute']
        data = next(f for f in self._env.facts()
                    if f.template.name == 'question' and f['attribute'] == attribute)
        return Question(attribute, data['text'], data['mode'],
                        tuple(Option(value, label) for value, label
                              in zip(data['values'], data['labels'], strict=True)))

    @property
    def result(self):
        found = [f for f in self._env.facts() if f.template.name == 'conclusion']
        return Result(found[0]['instrument'], found[0]['text']) if found else None
