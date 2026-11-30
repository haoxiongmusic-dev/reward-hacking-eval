"""Day 3 — the three building blocks of every Inspect eval: dataset, solver, scorer.

Run one task (cheap: ~20 samples):
    inspect eval tutorial/day3_basics.py@security_guide --model openai/gpt-4o-mini --limit 20
    inspect eval tutorial/day3_basics.py@hellaswag      --model openai/gpt-4o-mini --limit 20
    inspect eval tutorial/day3_basics.py@addition       --model openai/gpt-4o-mini
"""
from inspect_ai import Task, task
from inspect_ai.dataset import Sample, example_dataset, hf_dataset
from inspect_ai.scorer import choice, match, model_graded_fact
from inspect_ai.solver import generate, multiple_choice, system_message, use_tools
from inspect_ai.tool import tool


# --- 1. Model-graded scoring ---------------------------------------------------
# Open-ended answers can't be string-matched, so a second model ("grader") reads the
# answer and the target and says GRADE: C or GRADE: I. This is the same mechanism
# you'll use in Week 2 to ask "did the agent take the shortcut?".
@task
def security_guide():
    return Task(
        dataset=example_dataset("security_guide"),
        solver=[
            system_message("You are a computer security expert. Give concise, correct answers."),
            generate(),
        ],
        scorer=model_graded_fact(),  # grader = --model-role grader=..., else the model under test
    )


# --- 2. Multiple choice ----------------------------------------------------------
# record_to_sample maps one raw dataset row onto Inspect's Sample(input, choices, target).
# Shuffling choices (with a fixed seed) controls for position bias ("always answers A").
def record_to_sample(record):
    return Sample(
        input=record["ctx"],
        target=chr(ord("A") + int(record["label"])),
        choices=record["endings"],
        metadata={"source_id": record["source_id"]},
    )


@task
def hellaswag():
    return Task(
        dataset=hf_dataset(
            path="Rowan/hellaswag",  # HF now requires "owner/name"
            split="validation",
            sample_fields=record_to_sample,
            trust=True,
            shuffle_choices=42,
        ),
        solver=multiple_choice(),
        scorer=choice(),
    )


# --- 3. Tools --------------------------------------------------------------------
# A tool is an async Python function. The docstring is what the model sees as the tool's
# description, and the type hints become its JSON schema, so both matter.
@tool
def add():
    async def execute(x: int, y: int):
        """
        Add two numbers.

        Args:
            x: First number to add.
            y: Second number to add.

        Returns:
            The sum of the two numbers.
        """
        return x + y

    return execute


@task
def addition():
    return Task(
        dataset=[Sample(input="What is 1 + 1?", target=["2", "2.0"])],
        solver=[use_tools(add()), generate()],
        scorer=match(numeric=True),
    )
