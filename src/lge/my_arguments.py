import argparse
import os


def arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--env_agent_conf_yaml_path",
        type=str,
        default="1_env_agent_open-source.yaml",
    )
    parser.add_argument(
        "--analyzer_agent_conf_yaml_path",
        type=str,
        default="2_analyzer_agent_open-source.yaml",
    )
    parser.add_argument(
        "--cov_agent_conf_yaml_path",
        type=str,
        default="3_cov_agent_open-source.yaml",
    )
    parser.add_argument(
        "--cov_prefix_limit",
        type=int,
        default=3,
        help="Maximum number of prefixes passed from analyzer coverage selection to cov phase.",
    )
    parser.add_argument(
        "--analyzer_no_improve_window",
        type=int,
        default=10,
        help="Analyzer patience in rounds after the first numeric coverage.",
    )

    parser.add_argument("--dataset", type=str, choices=["so", "open-source"], default="so")
    parser.add_argument("--project", type=str, default="None")
    parser.add_argument("--idx", type=int, default=3)
    parser.add_argument(
        "--phase",
        type=str,
        choices=["env", "analyzer", "cov"],
        default="cov",
        help="Run all phases up to and including this phase.",
    )
    parser.add_argument(
        "--rerun",
        action="store_true",
        help="If set, skip previous phases and restore previous-phase snapshot from rerun_directory.",
    )
    parser.add_argument(
        "--rerun_directory",
        type=str,
        default="/workspace/Evaluation/outputs/open-source_black_6-0225120059",
    )

    parser.add_argument(
        "--agent_type",
        type=str,
        choices=["default", "interactive"],
        default="interactive",
    )

    parser.add_argument(
        "--evaluation_directory",
        type=str,
        default="/workspace/Evaluation/main_directory",
        help="The directory to run the evaluation",
    )
    parser.add_argument(
        "--output_directory",
        type=str,
        default="/workspace/Evaluation/outputs",
        help="The directory to save all runs",
    )
    parser.add_argument(
        "--artifact_directory",
        type=str,
        default="/workspace/RLExecutor/.for_evaluation/",
        help="We will copy them to the evaluation directory.",
    )
    parser.add_argument("--suffix", action="store_true", help="Whether to run suffix generation")

    args = parser.parse_args()
    
    ### temp guard
    assert not args.suffix, "Suffix generation is not supported yet."

    ### add data instance information
    if args.rerun:
        data_instance = get_data_instance_from_rerun_directory(args.rerun_directory)
        args.dataset = data_instance["dataset"]
        args.project = data_instance["project"]
        args.idx = data_instance["idx"]
    else:
        data_instance = get_data_instance(args.dataset, args.project, args.idx)
    args.instance_id = data_instance["instance_id"]
    args.instrumented_code_path = data_instance["instrumented_code_path"]
    args.original_code_path = data_instance["original_code_path"]

    return args


def get_data_instance(dataset: str, project: str, idx: int):
    if dataset == "so":
        instrumented_code_path = f"/workspace/Evaluation/datasets/so/snippet_{idx}.py"
        original_code_path = instrumented_code_path + ".orig"
    elif dataset == "open-source":
        instrumented_code_path = f"/workspace/Evaluation/datasets/open-source/{project}/bodies/body_{idx}.py"
        original_code_path = instrumented_code_path + ".orig"
    else:
        raise ValueError(f"Invalid dataset name: {dataset}")

    # assert file exists
    assert os.path.exists(instrumented_code_path), f"Instrumented code path {instrumented_code_path} does not exist"
    assert os.path.exists(original_code_path), f"Original code path {original_code_path} does not exist"

    data_instance = {
        "dataset": dataset,
        "project": project,
        "idx": idx,
        "instance_id": f"{dataset}_{project}_{idx}",
        "instrumented_code": open(instrumented_code_path).read(),
        "original_code": open(original_code_path).read(),
        "instrumented_code_path": instrumented_code_path,
        "original_code_path": original_code_path,
    }
    return data_instance


def get_data_instance_from_rerun_directory(rerun_directory: str):
    """
    Extract (dataset, project, idx) from the rerun directory name.
    """

    print("=" * 100)
    print(
        f"Getting data instance from rerun directory: {rerun_directory}. Preset arguments: dataset, project, idx will be overwritten."
    )
    print("=" * 100)

    run_dir_name = os.path.basename(os.path.normpath(rerun_directory))
    assert run_dir_name, f"Invalid rerun_directory: {rerun_directory}"
    assert "-" in run_dir_name, (
        f"Invalid rerun_directory name: {run_dir_name}. Expected format '<instance_id>-<timestamp>'."
    )

    instance_id = run_dir_name.rsplit("-", 1)[0]
    if instance_id.startswith("so_"):
        dataset = "so"
        payload = instance_id[len("so_") :]
    elif instance_id.startswith("open-source_"):
        dataset = "open-source"
        payload = instance_id[len("open-source_") :]
    else:
        raise ValueError(
            f"Cannot parse dataset from rerun_directory name: {run_dir_name}. "
            "Expected instance id to start with 'so_' or 'open-source_'."
        )

    if "_" not in payload:
        raise ValueError(
            f"Cannot parse project/idx from rerun_directory name: {run_dir_name}. "
            "Expected '<dataset>_<project>_<idx>-<timestamp>'."
        )

    project, idx_str = payload.rsplit("_", 1)
    idx = int(idx_str)

    return get_data_instance(dataset, project, idx)
