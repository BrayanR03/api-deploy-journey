# Funciones auxiliares compartidas por servicios y blueprints.

import pandas as pd
import pickle
import uuid

import boto3
from io import BytesIO
import os

## Función de predicción (S3)
def predict_evaluation_model_ml(
    data: dict
) -> int:

    ## Valores que el usuario envía mediante request
    values = list(data.values())
    columns = list(data.keys())

    ## Convertimos a un DataFrame
    df = pd.DataFrame(data=[values], columns=columns)

    ## Cliente de AWS S3
    s3_client = boto3.client(
        "s3",
        region_name="us-east-2"
    )

    ## Recuperamos el modelo desde S3
    response = s3_client.get_object(
        Bucket=os.environ.get("BUCKET_NAME"),
        Key=os.environ.get("OBJECT_NAME_BUCKET")
    )

    ## Leemos el modelo en formato binary desde memoria
    model_data = pickle.load(
        BytesIO(response["Body"].read())
    )

    ## Utilizamos la función predict()
    result = int(model_data.predict(df)[0])

    ## Retornamos el resultado
    return result

## Clase para el manejo de errores con UUID
class InvalidUUIDError(ValueError):
    """El identificador enviado no tiene formato UUID válido."""

## Función para validar el formato del UUID
def parse_uuid(value: str) -> uuid.UUID:
    try:
        parsed = uuid.UUID(value)
    except (ValueError, AttributeError, TypeError):
        raise InvalidUUIDError("El identificador no es un UUID válido")

    # uuid.UUID acepta variantes (sin guiones, con llaves, prefijo urn:).
    # Si quieres aceptar solo el formato estándar con guiones:
    if str(parsed) != value.lower():
        raise InvalidUUIDError("El identificador no es un UUID válido")
    return parsed