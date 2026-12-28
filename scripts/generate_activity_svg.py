"""
Compatibility wrapper delegating to generate_stats_cards.py so any legacy
workflow invocation continues to produce the Aurora Obsidian cards.
"""

from __future__ import annotations

from generate_stats_cards import main


if __name__ == "__main__":
    main()
