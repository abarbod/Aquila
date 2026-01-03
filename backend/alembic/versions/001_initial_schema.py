"""Initial schema

Revision ID: 001
Revises: 
Create Date: 2026-01-01

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create rate_books table
    op.create_table(
        'rate_books',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('version', sa.String(), nullable=False),
        sa.Column('parameters', postgresql.JSON(astext_type=sa.Text()), nullable=False),
        sa.Column('effective_date', sa.DateTime(timezone=True), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_rate_books_version'), 'rate_books', ['version'], unique=True)
    op.create_index(op.f('ix_rate_books_id'), 'rate_books', ['id'], unique=False)
    
    # Create quote_audit_logs table
    op.create_table(
        'quote_audit_logs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('quote_id', sa.String(), nullable=False),
        sa.Column('input_hash', sa.String(), nullable=False),
        sa.Column('quote_hash', sa.String(), nullable=False),
        sa.Column('request_json', postgresql.JSON(astext_type=sa.Text()), nullable=False),
        sa.Column('response_json', postgresql.JSON(astext_type=sa.Text()), nullable=False),
        sa.Column('rate_book_version', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_quote_audit_logs_quote_id'), 'quote_audit_logs', ['quote_id'], unique=False)
    op.create_index(op.f('ix_quote_audit_logs_input_hash'), 'quote_audit_logs', ['input_hash'], unique=False)
    op.create_index(op.f('ix_quote_audit_logs_quote_hash'), 'quote_audit_logs', ['quote_hash'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_quote_audit_logs_quote_hash'), table_name='quote_audit_logs')
    op.drop_index(op.f('ix_quote_audit_logs_input_hash'), table_name='quote_audit_logs')
    op.drop_index(op.f('ix_quote_audit_logs_quote_id'), table_name='quote_audit_logs')
    op.drop_table('quote_audit_logs')
    op.drop_index(op.f('ix_rate_books_id'), table_name='rate_books')
    op.drop_index(op.f('ix_rate_books_version'), table_name='rate_books')
    op.drop_table('rate_books')


