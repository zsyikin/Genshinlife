import pytest
from project import name, choice, start

def test_name(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Bill")
    name = input("Please type in your name: ")
    assert name == "Bill"

def test_choice():
    assert choice("no") == 0

def test_start(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "play")
    prompt = input("Type 'play' to begin. ")
    assert prompt == "play"




