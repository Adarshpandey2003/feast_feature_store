# This is an example feature definition file

from datetime import timedelta

import pandas as pd

from feast import (
    Entity,
    FeatureService,
    FeatureView,
    Field,
    FileSource,
    Project,
    PushSource,
    RequestSource,
    ValueType,
)
from feast.feature_logging import LoggingConfig
from feast.infra.offline_stores.file_source import FileLoggingDestination
from feast.on_demand_feature_view import on_demand_feature_view
from feast.types import Float32, Float64, Int64, Json, Map, String, Struct


patient = Entity(
    name="patient_id",
    value_type=ValueType.INT64,
    description="Patient ID",
)

file_source = FileSource(path=r"data/predictor_df.parquet", timestamp_field="event_timestamp")

df1_fv=FeatureView(
    name="prediction_df_feature_view",
    ttl=timedelta(days=2),
    entities=[patient],
    schema=[Field(name="Pregnancies", dtype=Int64),
            Field(name="Glucose", dtype=Int64),
            Field(name="BloodPressure", dtype=Int64),
            Field(name="SkinThickness", dtype=Int64),
            Field(name="Insulin", dtype=Int64),
            Field(name="BMI", dtype=Float64),
            Field(name="DiabetesPedigreeFunction", dtype=Float64),
            Field(name="Age", dtype=Int64)],
    source=file_source,
    online=True,
    tags={},
)

# target feature view
file_source_tgt = FileSource(path=r"data/target_df.parquet", timestamp_field="event_timestamp")
target_fv=FeatureView(
    name="target_feature_view",
    ttl=timedelta(days=2),
    entities=[patient],
    schema=[Field(name="Outcome", dtype=Int64)],
    source=file_source_tgt,
    online=True,
    tags={},
)