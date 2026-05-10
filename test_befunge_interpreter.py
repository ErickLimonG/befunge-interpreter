from befunge_interpreter import interpret


class TestBefungeInterpreter:
    def test_normal(self):
        assert interpret(">987v>.v\nv456<  :\n>321 ^ _@") == "123456789"
