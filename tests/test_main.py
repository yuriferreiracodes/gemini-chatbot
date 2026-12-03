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

    assert prompts[0] == "User: My name is Yuri"
    assert prompts[1] == (
        "User: My name is Yuri\n"
        "Assistant: Hi Yuri!\n"
        "User: What is my name?"
    )


def test_old_messages_are_removed(monkeypatch):
    prompts = []

    def fake_ask_gemini(prompt):
        prompts.append(prompt)
        return "OK"

    monkeypatch.setattr(chatbot, "ask_gemini", fake_ask_gemini)
    fake_inputs(monkeypatch, ["one", "two", "three", "four", "exit"])

    chatbot.main()

    # After 3 questions the memory has 6 messages (more than 5),
    # so the 2 oldest ("one" and its answer) are removed.
    assert prompts[3] == (
        "User: two\n"
        "Assistant: OK\n"
        "User: three\n"
        "Assistant: OK\n"
        "User: four"
    )
