from gemini_chatbot import main as chatbot


def fake_inputs(monkeypatch, answers):
    """Make input() return the given answers, one by one."""
    it = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt: next(it))


def test_exit_finishes_the_chat(monkeypatch, capsys):
    fake_inputs(monkeypatch, ["exit"])

    chatbot.main()

    assert "Bye!" in capsys.readouterr().out


def test_exit_ignores_case_and_spaces(monkeypatch, capsys):
    fake_inputs(monkeypatch, ["  EXIT  "])

    chatbot.main()

    assert "Bye!" in capsys.readouterr().out


def test_history_is_sent_to_gemini(monkeypatch):
    prompts = []

    def fake_ask_gemini(prompt):
        prompts.append(prompt)
        return "Hi Yuri!"

    monkeypatch.setattr(chatbot, "ask_gemini", fake_ask_gemini)
    fake_inputs(monkeypatch, ["My name is Yuri", "What is my name?", "exit"])

    chatbot.main()

    assert prompts[0] == "User: My name is Yuri\n"
    assert prompts[1] == (
        "User: My name is Yuri\n"
        "Assistant: Hi Yuri!\n"
        "User: What is my name?\n"
    )
