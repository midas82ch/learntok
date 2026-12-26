PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS fassungen (
    methode TEXT NOT NULL,
    fassung INTEGER NOT NULL CHECK (fassung > 0),
    inhalt TEXT NOT NULL,
    angelegt_utc TEXT NOT NULL,
    PRIMARY KEY (methode, fassung)
) STRICT;

CREATE TABLE IF NOT EXISTS entscheidungen (
    nr INTEGER PRIMARY KEY,
    methode TEXT NOT NULL,
    fassung INTEGER NOT NULL,
    bereich TEXT NOT NULL CHECK (bereich IN ('test', 'einsatz')),
    entscheid TEXT NOT NULL CHECK (entscheid IN ('freigegeben', 'zurueckgezogen')),
    verantwortlich TEXT NOT NULL CHECK (length(trim(verantwortlich)) > 0),
    zeit_utc TEXT NOT NULL,
    FOREIGN KEY (methode, fassung) REFERENCES fassungen(methode, fassung)
) STRICT;

CREATE INDEX IF NOT EXISTS letzter_entscheid
    ON entscheidungen (methode, fassung, bereich, nr DESC);

CREATE TRIGGER IF NOT EXISTS feste_fassung BEFORE UPDATE ON fassungen
BEGIN SELECT RAISE(ABORT, 'Fassungen bleiben unverändert'); END;
CREATE TRIGGER IF NOT EXISTS feste_fassung_loeschen BEFORE DELETE ON fassungen
BEGIN SELECT RAISE(ABORT, 'Fassungen bleiben erhalten'); END;
CREATE TRIGGER IF NOT EXISTS fester_entscheid BEFORE UPDATE ON entscheidungen
BEGIN SELECT RAISE(ABORT, 'Entscheidungen bleiben unverändert'); END;
CREATE TRIGGER IF NOT EXISTS fester_entscheid_loeschen BEFORE DELETE ON entscheidungen
BEGIN SELECT RAISE(ABORT, 'Entscheidungen bleiben erhalten'); END;
