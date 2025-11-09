import pytest
import numpy as np
import sys
import os
from io import StringIO

# Add parent directory to path to import kappa module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kappa


class TestKappaCalculations:
    """Test the kappa calculation functionality"""

    def test_perfect_agreement(self, tmp_path):
        """Test with perfect agreement between raters"""
        # Create test data with perfect agreement
        data_file = tmp_path / "perfect.txt"
        data_file.write_text("0 0\n1 1\n2 2\n0 0\n1 1\n")

        # Capture output
        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main([str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        # Perfect agreement should give kappa = 1.0
        result = float(output.strip())
        assert abs(result - 1.0) < 0.0001, f"Expected kappa ~1.0, got {result}"

    def test_no_agreement(self, tmp_path):
        """Test with no agreement between raters"""
        # Create test data with no agreement
        data_file = tmp_path / "no_agreement.txt"
        data_file.write_text("0 2\n1 0\n2 1\n0 1\n1 2\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main([str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        # No agreement should give kappa close to 0 or negative
        result = float(output.strip())
        assert result < 0.5, f"Expected low kappa for no agreement, got {result}"

    def test_unweighted_option(self, tmp_path):
        """Test unweighted (Cohen's Kappa) calculation"""
        data_file = tmp_path / "test.txt"
        data_file.write_text("0 0\n0 1\n1 1\n1 1\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main(["-u", str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        result = float(output.strip())
        assert isinstance(result, float)
        assert -1 <= result <= 1, f"Kappa should be between -1 and 1, got {result}"

    def test_squared_weights(self, tmp_path):
        """Test squared weights calculation"""
        data_file = tmp_path / "test.txt"
        data_file.write_text("0 0\n0 1\n1 1\n2 2\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main(["-s", str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        result = float(output.strip())
        assert isinstance(result, float)

    def test_linear_weights_default(self, tmp_path):
        """Test linear weights (default) calculation"""
        data_file = tmp_path / "test.txt"
        data_file.write_text("0 0\n0 1\n1 1\n2 2\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main([str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        result = float(output.strip())
        assert isinstance(result, float)

    def test_verbose_output(self, tmp_path):
        """Test verbose output includes categories and subjects"""
        data_file = tmp_path / "test.txt"
        data_file.write_text("0 0\n1 1\n2 2\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main(["-v", str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        assert "Kappa" in output
        assert "Categories:" in output
        assert "Subjects:" in output

    def test_csv_format(self, tmp_path):
        """Test CSV format input"""
        data_file = tmp_path / "test.csv"
        data_file.write_text("0,0\n1,1\n2,2\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main(["-c", str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        result = float(output.strip())
        assert abs(result - 1.0) < 0.0001, f"Expected kappa ~1.0 for perfect agreement, got {result}"


class TestUsageFunction:
    """Test the usage function"""

    def test_usage_output(self):
        """Test that usage() prints help text"""
        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.usage()
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        assert "usage:" in output
        assert "FILENAME" in output
        assert "Options:" in output
        assert "-l --linear" in output
        assert "-u --unweighted" in output
        assert "-s --squared" in output
        assert "-v --verbose" in output
        assert "-c --csv" in output


class TestFileFormats:
    """Test different file format handling"""

    def test_whitespace_separated(self, tmp_path):
        """Test space-separated values"""
        data_file = tmp_path / "space.txt"
        data_file.write_text("0 0\n1 1\n2 2\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main([str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        result = float(output.strip())
        assert isinstance(result, float)

    def test_tab_separated(self, tmp_path):
        """Test tab-separated values"""
        data_file = tmp_path / "tab.txt"
        data_file.write_text("0\t0\n1\t1\n2\t2\n")

        old_stdout = sys.stdout
        sys.stdout = StringIO()

        kappa.main([str(data_file)])
        output = sys.stdout.getvalue()

        sys.stdout = old_stdout

        result = float(output.strip())
        assert isinstance(result, float)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
