"""Isolated sample for manually testing PR review output; not used by Django."""


def add_score(score, scores=[]):
    scores.append(score)
    return scores


def average_score(scores):
    return sum(scores) / len(scores)
