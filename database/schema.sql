-- Inicialización de la base de datos del sistema bancario (SQLite)
-- El programa ejecuta estas mismas sentencias automáticamente al abrirse.
-- Para crear la base manualmente: sqlite3 banco.db < database/schema.sql

CREATE TABLE IF NOT EXISTS cuentas(
    numero TEXT PRIMARY KEY,      -- número de cuenta único (0001, 0002...)
    titular TEXT NOT NULL,        -- nombre del titular
    saldo REAL NOT NULL           -- saldo actual en MXN
);

CREATE TABLE IF NOT EXISTS movimientos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero TEXT NOT NULL,         -- cuenta a la que pertenece el movimiento
    operacion TEXT NOT NULL,      -- 'Depósito' o 'Retiro'
    importe REAL NOT NULL,        -- importe de la operación
    saldo REAL NOT NULL,          -- saldo de la cuenta después de la operación
    fecha TEXT NOT NULL           -- fecha y hora (dd/mm/aaaa hh:mm)
);
