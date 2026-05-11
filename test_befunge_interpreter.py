from befunge_interpreter import interpret


class TestBefungeInterpreter:
    def test_one_line(self):
        assert interpret(">987.:..@") == '788'
    def test_two_lines(self):
        assert interpret("123.v\n>5.<@") == '3'
    def test_codewars_sample(self):
        assert interpret(">987v>.v\nv456<  :\n>321 ^ _@") == "123456789"
