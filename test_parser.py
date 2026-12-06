import unittest

from lexer.lexer import Lexer
from parser.parser import Parser
from poetree_error import PoetreeError


class ParserTests(unittest.TestCase):

    def test_empty_poem(self):
        """Tests an empty poem."""

        source = 'poem "Hello" {}'
        result = Parser(Lexer(source).tokenize()).parse()

        self.assertEqual(result[1][1], "Hello")


    def test_speak(self):
        """Tests a speak statement."""

        source = 'poem "Hello" { speak "Hello World"; }'
        result = Parser(Lexer(source).tokenize()).parse()

        statements = result[1][2][1]

        self.assertEqual(statements[0][0], "SpeakNode")
        self.assertEqual(statements[0][1][1], "Hello World")


    def test_invalid_syntax(self):
        """Tests a missing semicolon."""

        source = 'poem "Hello" { speak "Hello" }'

        with self.assertRaises(PoetreeError):
            Parser(Lexer(source).tokenize()).parse()


    def test_arithmetic(self):
        """Tests arithmetic and operator precedence."""

        source = 'poem "Math" { speak 5 + 3 * 2; }'
        result = Parser(Lexer(source).tokenize()).parse()

        statements = result[1][2][1]
        expression = statements[0][1]

        self.assertEqual(expression[0], "BinaryOpNode")
        self.assertEqual(expression[2], "+")
        self.assertEqual(expression[3][2], "*")


    def test_variables(self):
        """Tests variable declaration and assignment."""

        source = 'poem "Test" { let x = 5; x = 10; speak x; }'
        result = Parser(Lexer(source).tokenize()).parse()

        statements = result[1][2][1]

        self.assertEqual(statements[0][0], "VariableDeclNode")
        self.assertEqual(statements[0][1], "x")

        self.assertEqual(statements[1][0], "AssignmentNode")
        self.assertEqual(statements[1][1], "x")

        self.assertEqual(statements[2][0], "SpeakNode")
        self.assertEqual(statements[2][1][0], "VariableNode")


    def test_conditions(self):
        """Tests if, else-if and else statements."""

        source = '''poem "Test" {
            when x > 5 {
                speak "Greater";
            }
            otherwise when x == 5 {
                speak "Equal";
            }
            otherwise {
                speak "Smaller";
            }
        }'''

        result = Parser(Lexer(source).tokenize()).parse()
        statements = result[1][2][1]

        self.assertEqual(statements[0][0], "IfNode")
        self.assertEqual(len(statements[0][1]), 2)
        self.assertEqual(statements[0][2][0], "BlockNode")


    def test_loop(self):
        """Tests a while loop."""

        source = '''poem "Test" {
            let x = 5;

            refrain while x > 0 {
                speak x;
                x = x - 1;
            }
        }'''

        result = Parser(Lexer(source).tokenize()).parse()
        statements = result[1][2][1]

        self.assertEqual(statements[1][0], "WhileNode")
        self.assertEqual(statements[1][1][0], "BinaryOpNode")
        self.assertEqual(statements[1][2][0], "BlockNode")


    def test_function(self):
        """Tests function declaration and recursion."""

        source = '''poem "Factorial" {
            verse factorial(n) {
                when n <= 1 {
                    echo 1;
                }
                echo n * factorial(n - 1);
            }

            speak factorial(5);
        }'''

        result = Parser(Lexer(source).tokenize()).parse()
        statements = result[1][2][1]

        self.assertEqual(statements[0][0], "FunctionDeclNode")
        self.assertEqual(statements[0][1], "factorial")
        self.assertEqual(statements[0][2], ["n"])

        body = statements[0][3][1]

        self.assertEqual(body[1][0], "ReturnNode")
        self.assertEqual(body[1][1][3][0], "FunctionCallNode")

        self.assertEqual(statements[1][1][0], "FunctionCallNode")


    def test_strings(self):
        """Tests string operations, indexing and logical operators."""

        source = '''poem "Strings" {
            let word = "Hello";
            speak word[0];
            speak length(word);
            speak "Hello" + " World";
            speak inspire and not silent;
        }'''

        result = Parser(Lexer(source).tokenize()).parse()
        statements = result[1][2][1]

        self.assertEqual(statements[0][2][0], "StringNode")
        self.assertEqual(statements[1][1][0], "CharAccessNode")
        self.assertEqual(statements[2][1][0], "FunctionCallNode")
        self.assertEqual(statements[3][1][2], "+")
        self.assertEqual(statements[4][1][2], "and")
        self.assertEqual(statements[4][1][3][0], "UnaryOpNode")


    def test_poetry(self):
        """Tests poetry-specific statements."""

        source = '''poem "Autumn" {
            form haiku;
            theme nature;
            mood quiet;

            stanza {
                line "The first leaf drifts down";
                line "the cold wind carries it far";
                line "into the still pond";
            }

            recite;
            check;
        }'''

        result = Parser(Lexer(source).tokenize()).parse()
        statements = result[1][2][1]

        self.assertEqual(statements[0][0], "FormNode")
        self.assertEqual(statements[0][1], "haiku")

        self.assertEqual(statements[1][0], "ThemeNode")
        self.assertEqual(statements[1][1], "nature")

        self.assertEqual(statements[2][0], "MoodNode")
        self.assertEqual(statements[2][1], "quiet")

        self.assertEqual(statements[3][0], "StanzaNode")

        lines = statements[3][1][1]

        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0][0], "LineNode")

        self.assertEqual(statements[4][0], "ReciteNode")
        self.assertEqual(statements[5][0], "CheckNode")


if __name__ == "__main__":
    unittest.main()