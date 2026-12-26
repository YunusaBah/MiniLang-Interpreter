import unittest

from interpreter.environment import RuntimeError_
from interpreter.lexer import Lexer
from interpreter.parser import Parser
from interpreter.runtime import Interpreter


class MiniLangTests(unittest.TestCase):
    def execute(self, source):
        output = []
        tokens = Lexer(source).scan_tokens()
        program = Parser(tokens).parse()
        Interpreter(output=output.append).interpret(program)
        return output

    def test_arithmetic_precedence(self):
        self.assertEqual(self.execute("print 2 + 3 * 4;"), ["14"])

    def test_variable_assignment(self):
        self.assertEqual(self.execute("let value = 5; value = value + 2; print value;"), ["7"])

    def test_if_else(self):
        self.assertEqual(self.execute('if (2 > 1) { print "yes"; } else { print "no"; }'), ["yes"])

    def test_while_loop(self):
        self.assertEqual(self.execute("let n = 1; while (n <= 3) { print n; n = n + 1; }"), ["1", "2", "3"])

    def test_function_parameters_and_return(self):
        source = "function add(a, b) { return a + b; } print add(4, 6);"
        self.assertEqual(self.execute(source), ["10"])

    def test_undefined_variable_fails(self):
        with self.assertRaises(RuntimeError_):
            self.execute("print missing;")

    def test_division_by_zero_fails(self):
        with self.assertRaises(RuntimeError_):
            self.execute("print 10 / 0;")


if __name__ == "__main__":
    unittest.main()
