from pathlib import Path

import pytest

import data_tools


@pytest.fixture(autouse=True)
def clear_dataframe_cache() -> None:
    data_tools.DATAFRAME_CACHE.clear()


def test_list_csv_files_finds_module_datasets() -> None:
    files = data_tools.list_csv_files.invoke({})

    assert "classification-dataset.csv" in files
    assert "regression-dataset.csv" in files


def test_summaries_include_dataset_structure() -> None:
    summaries = data_tools.get_dataset_summaries.invoke(
        {"dataset_paths": ["classification-dataset.csv"]}
    )

    assert summaries[0]["file_name"] == "classification-dataset.csv"
    assert summaries[0]["rows"] > 0
    assert "target" in summaries[0]["column_names"]


def test_dataframe_method_rejects_unapproved_methods() -> None:
    result = data_tools.call_dataframe_method.invoke(
        {"file_name": "classification-dataset.csv", "method": "to_pickle"}
    )

    assert "Unsupported DataFrame method" in result


def test_classification_evaluation_returns_accuracy() -> None:
    result = data_tools.evaluate_classification_dataset.invoke(
        {"file_name": "classification-dataset.csv", "target_column": "target"}
    )

    assert "accuracy" in result
    assert isinstance(result["accuracy"], float)


def test_regression_evaluation_returns_regression_metrics() -> None:
    result = data_tools.evaluate_regression_dataset.invoke(
        {"file_name": "regression-dataset.csv", "target_column": "target"}
    )

    assert "r2_score" in result
    assert "mean_squared_error" in result
    assert all(isinstance(value, float) for value in result.values())


def test_evaluation_reports_missing_target() -> None:
    result = data_tools.evaluate_classification_dataset.invoke(
        {"file_name": "classification-dataset.csv", "target_column": "missing"}
    )

    assert "error" in result


def test_relative_dataset_path_resolves_from_module_directory() -> None:
    resolved = data_tools._resolve_dataset_path("classification-dataset.csv")

    assert resolved == (Path(data_tools.DATA_DIRECTORY) / "classification-dataset.csv").resolve()
