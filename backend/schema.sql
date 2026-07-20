CREATE TABLE IF NOT EXISTS products (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL CHECK (price >= 0),
    quantity INTEGER NOT NULL CHECK (quantity >= 0)
);

INSERT OR IGNORE INTO products (id, name, price, quantity) VALUES
    ('001', 'Fanta', 100, 10),
    ('002', 'Coca', 200, 20),
    ('003', 'Idol', 300, 30),
    ('004', 'Sting', 400, 40),
    ('005', 'Yoes', 500, 50),
    ('006', 'Milk', 600, 60);
