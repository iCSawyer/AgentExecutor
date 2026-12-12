import sys
import atexit

from .CoverageManager import CoverageManager


file = sys.argv[0]
predictor = sys.argv[1]
output_path = sys.argv[2] if len(sys.argv) > 2 else None
output_format = sys.argv[3] if len(sys.argv) > 3 else "pickle"

coverage_manager = CoverageManager()
atexit.register(coverage_manager.save, file, predictor, output_path, output_format)

def _l_(iid):
    if coverage_manager is not None:
        coverage_manager.cover_line(iid)
        coverage_manager.save(file, predictor, output_path, output_format)
