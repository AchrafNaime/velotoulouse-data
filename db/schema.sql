-- Tables du projet VélôToulouse Data

-- Infos fixes de chaque station
CREATE TABLE stations (
    station_id  TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    address     TEXT,
    lat         DOUBLE PRECISION,
    lon         DOUBLE PRECISION,
    capacity    INTEGER
);

-- Un relevé par station toutes les 15 minutes
CREATE TABLE mesures (
    id             BIGSERIAL PRIMARY KEY,
    horodatage     TIMESTAMP NOT NULL,
    station_id     TEXT NOT NULL REFERENCES stations(station_id),
    velos_dispo    INTEGER,
    velos_meca     INTEGER,
    velos_elec     INTEGER,
    places_libres  INTEGER,
    en_service     BOOLEAN
);

-- Accélère les recherches par station et par date
CREATE INDEX idx_mesures_station_date ON mesures (station_id, horodatage);
