import json
import os

from .LineCount import count_lines
from .Hyperparams import Hyperparams as param


class CoverageManager:
    def __init__(self):
        self.executed_lines = set()

    def cover_line(self, iid):
        self.executed_lines.add(iid)

    def _save_metrics(self, file, predictor_name, output_path=None, output_format="pickle"):
        if param.dataset == "random_functions":
            project_name = file.split("/")[2]
        else:
            project_name = ""
        file_name = file.split("/")[-1].split('.')[0]
        total_lines = count_lines(file)

        if output_format == "json":
            data = [{
                'file': file,
                'predictor': predictor_name,
                'covered_lines': sorted(self.executed_lines),
                'num_covered_lines': len(self.executed_lines),
                'total_lines': total_lines,
                'coverage_percentage': len(self.executed_lines)/total_lines
            }]

            if output_path:
                os.makedirs(os.path.dirname(output_path), exist_ok=True)
                output_file = output_path
            else:
                output_file = f'./metrics/{param.dataset}/{predictor_name}/raw/metrics_{project_name}_{file_name}_coverage.json'
            with open(output_file, "w") as handle:
                json.dump(data, handle)
            return

        import pandas as pd
        
        df = pd.DataFrame() 
        df_new_data = pd.DataFrame({
            'file': [file],
            'predictor': [predictor_name],
            'covered_lines': [self.executed_lines],
            'num_covered_lines': [len(self.executed_lines)],
            'total_lines': [total_lines],
            'coverage_percentage': [len(self.executed_lines)/total_lines]
        })
        df = pd.concat([df, df_new_data])

        if output_path:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            df.to_pickle(output_path)
        else:
            df.to_pickle(f'./metrics/{param.dataset}/{predictor_name}/raw/metrics_{project_name}_{file_name}_coverage.pkl')


    def save(self, file, predictor_name, output_path=None, output_format="pickle"):
        self._save_metrics(file, predictor_name, output_path, output_format)
