BEGIN TRANSACTION;
DROP TABLE IF EXISTS "students";

CREATE TABLE students (
    id TEXT PRIMARY KEY,               -- Format: 20YY-XXX
    first_name TEXT NOT NULL,          -- Alphanumeric
    middle_name TEXT NOT NULL,         -- Alphanumeric
    last_name TEXT NOT NULL,           -- Alphanumeric
    gender TEXT NOT NULL,              -- Male, Female, Others
    birthdate TEXT NOT NULL,           -- MM/DD/YYYY
    place_of_birth TEXT NOT NULL,      -- Any
    email_address TEXT UNIQUE NOT NULL, -- Standard email
    contact_number TEXT NOT NULL,      -- +639 or 09 format
    section TEXT NOT NULL,             -- Dahlia, Kamia, Rosal, Sampaguita
    league_color TEXT NOT NULL         -- Red, Yellow, Green, Blue
);
COMMIT;
