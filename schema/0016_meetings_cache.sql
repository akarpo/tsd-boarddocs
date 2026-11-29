-- The browse timeline (/api/meetings), stored between writes (2026-11-29). Building the list
-- reads every row of `chunks` (FTS5, so its metadata columns cannot be indexed). Rebuilt on
-- every page view, it was 86% of the database's reads from 11-04 to 11-29. One row: the list
-- and the signature of the data it came from (FTS5 structure record + the recordings list).
-- The Worker rebuilds it when the signature changes; see meetingRows() in worker.js.
-- Safe to empty at any time (DELETE FROM meetings_cache): the next request rebuilds it.
-- Apply before deploying the Worker that reads it (the Worker falls back to building every
-- time while the table is missing).
CREATE TABLE IF NOT EXISTS meetings_cache (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  sig TEXT NOT NULL,
  body TEXT NOT NULL,
  built_at TEXT NOT NULL
);
