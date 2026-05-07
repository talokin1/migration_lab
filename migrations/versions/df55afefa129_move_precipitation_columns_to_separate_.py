"""move precipitation columns to separate table

Revision ID: df55afefa129
Revises: ed13020751a2
Create Date: 2026-05-07 19:35:09.393788

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'df55afefa129'
down_revision: Union[str, Sequence[str], None] = 'ed13020751a2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None
from alembic import op
import sqlalchemy as sa


def upgrade():
    op.create_table(
        "precipitation_info",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("weather_record_id", sa.Integer(), nullable=False),
        sa.Column("precip_mm", sa.Float(), nullable=True),
        sa.Column("precip_in", sa.Float(), nullable=True),
        sa.Column(
            "precipitation_level",
            sa.Enum(
                "NO_PRECIPITATION",
                "LIGHT",
                "MODERATE",
                "HEAVY",
                name="precipitationlevel",
                native_enum=False
            ),
            nullable=False
        ),
        sa.Column("is_good_to_go_out", sa.Boolean(), nullable=False),
        sa.ForeignKeyConstraint(
            ["weather_record_id"],
            ["weather_records.id"],
            ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("weather_record_id")
    )

    op.execute("""
        INSERT INTO precipitation_info (
            weather_record_id,
            precip_mm,
            precip_in,
            precipitation_level,
            is_good_to_go_out
        )
        SELECT
            id,
            precip_mm,
            precip_in,
            CASE
                WHEN precip_mm IS NULL THEN 'NO_PRECIPITATION'
                WHEN precip_mm = 0 THEN 'NO_PRECIPITATION'
                WHEN precip_mm > 0 AND precip_mm <= 1 THEN 'LIGHT'
                WHEN precip_mm > 1 AND precip_mm <= 5 THEN 'MODERATE'
                ELSE 'HEAVY'
            END AS precipitation_level,
            CASE
                WHEN precip_mm IS NULL THEN 1
                WHEN precip_mm <= 1 THEN 1
                ELSE 0
            END AS is_good_to_go_out
        FROM weather_records
        """)

    op.drop_column("weather_records", "precip_mm")
    op.drop_column("weather_records", "precip_in")


def downgrade():
    op.add_column(
        "weather_records",
        sa.Column("precip_mm", sa.Float(), nullable=True)
    )

    op.add_column(
        "weather_records",
        sa.Column("precip_in", sa.Float(), nullable=True)
    )

    bind = op.get_bind()
    dialect = bind.dialect.name

    if dialect == "postgresql":
        op.execute("""
            UPDATE weather_records
            SET
                precip_mm = precipitation_info.precip_mm,
                precip_in = precipitation_info.precip_in
            FROM precipitation_info
            WHERE weather_records.id = precipitation_info.weather_record_id
        """)

    elif dialect == "mysql":
        op.execute("""
            UPDATE weather_records wr
            JOIN precipitation_info pi
                ON wr.id = pi.weather_record_id
            SET
                wr.precip_mm = pi.precip_mm,
                wr.precip_in = pi.precip_in
        """)

    op.drop_table("precipitation_info")