
import pandera.pandas as pa


bank_schema = pa.DataFrameSchema(
    {
        "age": pa.Column(
            int,
            checks=pa.Check.ge(18),
            nullable=False
        ),

        "job": pa.Column(str, nullable=False),

        "marital": pa.Column(str, nullable=False),

        "education": pa.Column(str, nullable=False),

        "default": pa.Column(str, nullable=False),

        "balance": pa.Column(int, nullable=False),

        "housing": pa.Column(str, nullable=False),

        "loan": pa.Column(str, nullable=False),

        "contact": pa.Column(str, nullable=False),

        "day": pa.Column(
            int,
            checks=pa.Check.in_range(1, 31),
            nullable=False
        ),

        "month": pa.Column(
            str,
            checks=pa.Check.isin([
                "jan", "feb", "mar", "apr",
                "may", "jun", "jul", "aug",
                "sep", "oct", "nov", "dec"
            ]),
            nullable=False
        ),

        "duration": pa.Column(
            int,
            checks=pa.Check.ge(0),
            nullable=False
        ),

        "campaign": pa.Column(
            int,
            checks=pa.Check.ge(1),
            nullable=False
        ),

        "pdays": pa.Column(
            int,
            checks=pa.Check.ge(-1),
            nullable=False
        ),

        "previous": pa.Column(
            int,
            checks=pa.Check.ge(0),
            nullable=False
        ),

        "poutcome": pa.Column(str, nullable=False),

        "y": pa.Column(
            str,
            checks=pa.Check.isin(["yes", "no"]),
            nullable=False
        ),
    },
    strict=True,
    coerce=False
)
