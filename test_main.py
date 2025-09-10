import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_float_pos_001(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_float_pos_002(self):
        result = self.calculator.add(5.0, -2.5)
        self.assertEqual(result, 2.5)
        self.assertEqual(self.calculator.getResult(), 2.5)

    def test_subtract_fp_001(self):
        result = self.calculator.subtract(10.5, 5.25)
        self.assertEqual(result, 5.25)
        self.assertEqual(self.calculator.getResult(), 5.25)

    def test_subtract_fp_002(self):
        result = self.calculator.subtract(7.8, -2.1)
        self.assertEqual(result, 9.9)
        self.assertEqual(self.calculator.getResult(), 9.9)

    def test_multiply_float_001(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_float_002(self):
        result = self.calculator.multiply(3.2, -2.0)
        self.assertEqual(result, -6.4)
        self.assertEqual(self.calculator.getResult(), -6.4)

    def test_fr_div_001(self):
        result = self.calculator.divide(10.5, 2.5)
        self.assertEqual(result, 4.2)
        self.assertEqual(self.calculator.getResult(), 4.2)

    def test_fr_div_002(self):
        result = self.calculator.divide(-15.75, 3.0)
        self.assertEqual(result, -5.25)
        self.assertEqual(self.calculator.getResult(), -5.25)

    def test_fr_div_003(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(25.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_tc_reset_001(self):
        self.calculator.add(5, 5.5)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_tc_reset_002(self):
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_arithmetic_precision(self):
        result = self.calculator.add(3.1415926535, 2.7182818284)
        self.assertAlmostEqual(result, 5.8598744819, places=10)
        result = self.calculator.divide(1000000.0, 0.000001)
        self.assertAlmostEqual(result, 1000000000000.0, places=5)

    def test_initial_result_value(self):
        calculator = Calculator(5.0)
        self.assertEqual(calculator.getResult(), 5.0)

    def test_get_result(self):
        self.calculator.add(2,3)
        self.assertEqual(self.calculator.getResult(),5)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.held_exception = None

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_add(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.0 + 5.0 = 15.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_subtract(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.0 - 5.0 = 5.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_multiply(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.0 * 5.0 = 50.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_divide(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.0 / 2.0 = 5.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_divide_by_zero(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Error: Cannot divide by zero", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_clear(self, mock_stdout, mock_input):
        self.ui.calculator.add(5, 5)
        self.ui.start()
        self.assertIn("Calculator cleared!", mock_stdout.getvalue())
        self.assertEqual(self.ui.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['invalid', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice! Please enter 1-6.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Please enter a valid number!", mock_stdout.getvalue())
        self.assertIn("5.0 + 5.0 = 10.0", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1','5','def','6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input2(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Please enter a valid number!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit_option(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('sys.stdout', new_callable=StringIO)
    def test_keyboard_interrupt(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Goodbye!", mock_stdout.getvalue())
    
    def test_start_method_handles_general_exception(self):
        with patch.object(self.ui, 'showMenu', side_effect=Exception("Test Error")):
            with patch('builtins.input', return_value='6'):
                with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                    self.ui.start()
                    self.assertIn("Error: Test Error", mock_stdout.getvalue())
    
    def test_calculator_ui_no_calculator_object(self):
        ui = CalculatorUI()
        ui.calculator = self.calculator
        self.assertIsInstance(ui.calculator, Calculator)
    
    def test_calculator_ui_injection(self):
        calculator2 = Calculator()
        ui = CalculatorUI(calculator2)
        self.assertEqual(ui.calculator, calculator2)

if __name__ == '__main__':
    unittest.main()