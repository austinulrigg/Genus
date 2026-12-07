# SPDX-FileCopyrightText: 2026 Alexander Metzger
# SPDX-License-Identifier: GPL-2.0-only
"""Compute graph genus embeddings."""

from ._core import GraphGenusError, cite, embed, is_polyhedral

__all__ = ["GraphGenusError", "cite", "embed", "is_polyhedral"]
__version__ = "0.1.4"
