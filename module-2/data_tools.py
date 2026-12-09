from __future__ import annotations

from io import StringIO
from pathlib import Path
from typing import Any

import pandas as pd
from langchain.tools import tool
from pandas import DataFrame
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


DATA_DIRECTORY = Path(__file__).resolve().parent
DATAFRAME_CACHE: dict[Path, DataFrame] = {}
DATAFRAME_METHODS = {"describe", "head", "info", "tail"}


def _resolve_dataset_path(file_name: str) -> Path:
    path = Path(file_name).expanduser()
    if path.is_absolute():
        return path.resolve()

    for candidate in (DATA_DIRECTORY / path, Path.cwd() / path):
        if candidate.is_file():
            return candidate.resolve()
    return (DATA_DIRECTORY / path).resolve()


def _load_dataframe(file_name: str) -> tuple[Path, DataFrame, bool]:
    path = _resolve_dataset_path(file_name)
    if path in DATAFRAME_CACHE:
        return path, DATAFRAME_CACHE[path], False

    try:
        dataframe = pd.read_csv(path)
    except FileNotFoundError as error:
        raise FileNotFoundError(f"Dataset '{file_name}' was not found.") from error
    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        raise ValueError(f"Could not read dataset '{file_name}': {error}") from error

    DATAFRAME_CACHE[path] = dataframe
    return path, dataframe, True


def _model_pipeline(features: DataFrame, model: Any) -> Pipeline:
    numeric_columns = features.select_dtypes(include="number").columns.tolist()
    categorical_columns = features.select_dtypes(exclude="number").columns.tolist()
    transformers: list[tuple[str, Pipeline, list[str]]] = []

    if numeric_columns:
        transformers.append(
            ("numeric", Pipeline([("imputer", SimpleImputer(strategy="median"))]), numeric_columns)
        )
    if categorical_columns:
        transformers.append(
            (
                "categorical",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        ("onehot", OneHotEncoder(handle_unknown="ignore")),
                    ]
                ),
                categorical_columns,
            )
        )

    preprocessor = ColumnTransformer(transformers)
    return Pipeline([("preprocessor", preprocessor), ("model", model)])


@tool
def list_csv_files() -> list[str]:
    """List CSV files available in the module-2 data directory."""
    return sorted(path.name for path in DATA_DIRECTORY.glob("*.csv") if path.is_file())


@tool
def preload_datasets(paths: list[str]) -> str:
    """Load CSV datasets into memory so subsequent analysis tools can reuse them."""
    loaded: list[str] = []
    already_cached: list[str] = []
    for file_name in paths:
        path, _, was_loaded = _load_dataframe(file_name)
        (loaded if was_loaded else already_cached).append(path.name)
    return f"Loaded datasets: {loaded}\nAlready cached: {already_cached}"


@tool
def get_dataset_summaries(dataset_paths: list[str]) -> list[dict[str, Any]]:
    """Return each dataset's file name, dimensions, columns, and data types."""
    summaries: list[dict[str, Any]] = []
    for file_name in dataset_paths:
        path, dataframe, _ = _load_dataframe(file_name)
        summaries.append(
            {
                "file_name": path.name,
                "rows": len(dataframe),
                "columns": len(dataframe.columns),
                "column_names": dataframe.columns.tolist(),
                "data_types": dataframe.dtypes.astype(str).to_dict(),
            }
        )
    return summaries


@tool
def call_dataframe_method(file_name: str, method: str) -> str:
    """Run head, tail, describe, or info on a cached or local CSV dataset."""
    method_name = method.strip().lower()
    if method_name not in DATAFRAME_METHODS:
        allowed = ", ".join(sorted(DATAFRAME_METHODS))
        return f"Unsupported DataFrame method '{method}'. Choose one of: {allowed}."

    try:
        _, dataframe, _ = _load_dataframe(file_name)
    except FileNotFoundError as error:
        return str(error)

    if method_name == "info":
        output = StringIO()
        dataframe.info(buf=output)
        return output.getvalue()
    return str(getattr(dataframe, method_name)())


def _prepare_model_data(
    file_name: str, target_column: str
) -> tuple[DataFrame, pd.Series] | dict[str, str]:
    try:
        _, dataframe, _ = _load_dataframe(file_name)
    except FileNotFoundError as error:
        return {"error": str(error)}

    if target_column not in dataframe.columns:
        return {
            "error": f"Target column '{target_column}' was not found in '{file_name}'."
        }

    clean_data = dataframe.dropna(subset=[target_column])
    target = clean_data[target_column]
    features = clean_data.drop(columns=[target_column])
    features = features.loc[:, features.notna().any()]
    if features.empty:
        return {"error": "The dataset needs at least one non-empty feature column."}
    if len(clean_data) < 2:
        return {"error": "The dataset needs at least two rows with a target value."}
    return features, target


def _evaluate_model(
    file_name: str, target_column: str, model: Any, *, classification: bool
) -> dict[str, float | str]:
    prepared = _prepare_model_data(file_name, target_column)
    if isinstance(prepared, dict):
        return prepared
    features, target = prepared

    if classification and target.nunique() < 2:
        return {"error": "Classification requires at least two distinct target values."}
    if not classification:
        try:
            target = pd.to_numeric(target, errors="raise")
        except (TypeError, ValueError) as error:
            return {"error": f"Regression target '{target_column}' must be numeric: {error}"}

    stratify = None
    if classification:
        class_counts = target.value_counts()
        test_rows = max(1, round(len(target) * 0.2))
        if class_counts.min() >= 2 and test_rows >= len(class_counts):
            stratify = target

    try:
        X_train, X_test, y_train, y_test = train_test_split(
            features,
            target,
            test_size=0.2,
            random_state=42,
            stratify=stratify,
        )
        pipeline = _model_pipeline(features, model)
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
    except ValueError as error:
        return {"error": f"Could not evaluate '{file_name}': {error}"}

    if classification:
        return {"accuracy": float(accuracy_score(y_test, predictions))}
    return {
        "r2_score": float(r2_score(y_test, predictions)),
        "mean_squared_error": float(mean_squared_error(y_test, predictions)),
    }


@tool
def evaluate_classification_dataset(file_name: str, target_column: str) -> dict[str, float | str]:
    """Train a random forest classifier and return its accuracy on a holdout set."""
    return _evaluate_model(
        file_name,
        target_column,
        RandomForestClassifier(n_estimators=100, random_state=42),
        classification=True,
    )


@tool
def evaluate_regression_dataset(file_name: str, target_column: str) -> dict[str, float | str]:
    """Train a random forest regressor and return R-squared and mean squared error."""
    return _evaluate_model(
        file_name,
        target_column,
        RandomForestRegressor(n_estimators=100, random_state=42),
        classification=False,
    )


DATA_TOOLS = [
    list_csv_files,
    preload_datasets,
    get_dataset_summaries,
    call_dataframe_method,
    evaluate_classification_dataset,
    evaluate_regression_dataset,
]
