"""Carga del dataset Properati desde archivo local o ZIP público del repositorio."""
from __future__ import annotations

import shutil
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

from data_processing import MODEL_COLUMNS, prepare_properties

ZIP_NAME = "Evaluación Parcial 1 - Dataset.zip"
CSV_NAME = "DS1-18-Datos-Properati.csv"
PREPARED_NAME = "DS1-18-Datos-Properati-preparado.csv"

RAW_DATA_URLS = [
    "https://raw.githubusercontent.com/Nicricht/Machine-learning-1/"
    "evaluacion-transversal/Evaluaci%C3%B3n%20Parcial%201%20-%20Dataset.zip",
    "https://raw.githubusercontent.com/Nicricht/Machine-learning-1/"
    "evaluacion-parcial-2/Evaluaci%C3%B3n%20Parcial%201%20-%20Dataset.zip",
]


def _find_local_file(project_dir: Path, filename: str) -> Path | None:
    candidates = [
        project_dir / filename,
        project_dir / "data" / filename,
        project_dir.parent / filename,
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def _download_zip(destination: Path) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".part")
    errors: list[str] = []

    for url in RAW_DATA_URLS:
        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": "RadarInmobiliario-Streamlit/1.0"},
            )
            with urllib.request.urlopen(request, timeout=180) as response:
                with temporary.open("wb") as output:
                    shutil.copyfileobj(response, output)

            if not zipfile.is_zipfile(temporary):
                raise ValueError("La descarga recibida no es un archivo ZIP válido.")

            temporary.replace(destination)
            return destination
        except Exception as error:  # noqa: BLE001
            errors.append(f"{url}: {error}")
            temporary.unlink(missing_ok=True)

    raise RuntimeError(
        "No se pudo descargar Properati desde el repositorio público. "
        "Coloca el archivo 'Evaluación Parcial 1 - Dataset.zip' en la carpeta "
        "del proyecto o en la raíz del repositorio. Detalle: " + " | ".join(errors)
    )


def _read_csv_from_zip(zip_path: Path) -> pd.DataFrame:
    with zipfile.ZipFile(zip_path) as archive:
        csv_members = [name for name in archive.namelist() if name.endswith(CSV_NAME)]
        if not csv_members:
            raise FileNotFoundError(f"No se encontró {CSV_NAME} dentro del ZIP.")
        with archive.open(csv_members[0]) as csv_file:
            header = pd.read_csv(csv_file, nrows=0)
            available = set(header.columns)
        selected_columns = [column for column in MODEL_COLUMNS if column in available]
        with archive.open(csv_members[0]) as csv_file:
            return pd.read_csv(
                csv_file,
                usecols=selected_columns,
                low_memory=False,
            )


def load_properati(project_dir: Path) -> tuple[pd.DataFrame, dict[str, int | float], str]:
    """Carga y prepara Properati; devuelve datos, auditoría y fuente utilizada."""
    prepared_path = _find_local_file(project_dir, PREPARED_NAME)
    if prepared_path:
        raw = pd.read_csv(
            prepared_path,
            usecols=lambda column: column in MODEL_COLUMNS,
            low_memory=False,
        )
        data, report = prepare_properties(raw, apply_outlier_filter=False)
        report["source_prepared_csv"] = 1
        return data, report, PREPARED_NAME

    raw_csv_path = _find_local_file(project_dir, CSV_NAME)
    if raw_csv_path:
        raw = pd.read_csv(
            raw_csv_path,
            usecols=lambda column: column in MODEL_COLUMNS,
            low_memory=False,
        )
        source = raw_csv_path.name
    else:
        zip_path = _find_local_file(project_dir, ZIP_NAME)
        if zip_path is None:
            zip_path = _download_zip(project_dir / "data" / ZIP_NAME)
        raw = _read_csv_from_zip(zip_path)
        source = ZIP_NAME

    data, report = prepare_properties(raw, apply_outlier_filter=True)
    report["source_prepared_csv"] = 0
    return data, report, source
