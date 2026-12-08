-- Index to improve PTSession searches by member
CREATE INDEX idx_ptsession_member
ON PTSession(member_id);

