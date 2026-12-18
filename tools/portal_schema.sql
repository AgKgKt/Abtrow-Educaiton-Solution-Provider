-- ABTROW student portal database (Cloudflare D1). Run once in the D1 console, or:
--   npx wrangler d1 execute abtrow-portal --remote --file tools/portal_schema.sql
-- Safe to run again: every statement uses IF NOT EXISTS.

CREATE TABLE IF NOT EXISTS students (
  id TEXT PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  phone TEXT DEFAULT '',
  lang TEXT DEFAULT 'my',               -- my | en
  destination TEXT DEFAULT '',          -- united-kingdom, germany, ...
  level TEXT DEFAULT '',
  start_term TEXT DEFAULT '',
  stage INTEGER NOT NULL DEFAULT 1,     -- 1..11, see functions/api/_portal_content.js
  stage_updated_at INTEGER,
  counsellor TEXT DEFAULT '',
  notes_internal TEXT DEFAULT '',       -- staff only, never shown to the student
  email_ok INTEGER NOT NULL DEFAULT 1,  -- updates about their own application (needed for the portal)
  sms_ok INTEGER NOT NULL DEFAULT 0,    -- SMS alerts, separate consent
  marketing_ok INTEGER NOT NULL DEFAULT 0,
  consent_at INTEGER,
  consent_source TEXT DEFAULT '',       -- portal_register | staff_entry | enquiry_form
  source TEXT DEFAULT '',
  created_at INTEGER NOT NULL,
  last_login_at INTEGER,
  last_summary_at INTEGER
);
CREATE INDEX IF NOT EXISTS students_stage ON students(stage);

CREATE TABLE IF NOT EXISTS checklist (
  student_id TEXT NOT NULL,
  code TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'missing', -- missing | received | verified | fix
  note TEXT DEFAULT '',
  updated_at INTEGER,
  updated_by TEXT DEFAULT '',
  PRIMARY KEY (student_id, code)
);

-- Timeline shown to the student: stage changes, counsellor messages, checklist updates, student questions.
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id TEXT NOT NULL,
  kind TEXT NOT NULL,                   -- stage | message | checklist | question | system
  from_stage INTEGER,
  to_stage INTEGER,
  body TEXT DEFAULT '',
  by_email TEXT DEFAULT '',
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS events_student ON events(student_id, created_at);

-- Every email or SMS the portal tried to send (the "email record").
CREATE TABLE IF NOT EXISTS notifications (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id TEXT,
  event_id INTEGER,
  channel TEXT NOT NULL,                -- email | sms
  to_addr TEXT NOT NULL,
  kind TEXT NOT NULL,
  subject TEXT DEFAULT '',
  status TEXT NOT NULL,                 -- sent | failed | skipped | not_set_up
  provider_id TEXT DEFAULT '',
  error TEXT DEFAULT '',
  at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS notifications_student ON notifications(student_id, at);

CREATE TABLE IF NOT EXISTS otp_codes (
  email TEXT NOT NULL,
  role TEXT NOT NULL,                   -- student | staff
  code_hash TEXT NOT NULL,
  expires INTEGER NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0,
  sent_count INTEGER NOT NULL DEFAULT 0,
  window_start INTEGER NOT NULL,
  PRIMARY KEY (email, role)
);

CREATE TABLE IF NOT EXISTS sessions (
  id TEXT PRIMARY KEY,                  -- SHA-256 of the cookie token, never the token itself
  email TEXT NOT NULL,
  role TEXT NOT NULL,
  expires INTEGER NOT NULL,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  actor TEXT,
  action TEXT NOT NULL,
  target TEXT,
  detail TEXT,
  ip TEXT,
  at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS audit_action ON audit_log(action, ip, at);
