CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE CHECK(length(slug) BETWEEN 1 AND 100),
    name TEXT NOT NULL UNIQUE CHECK(length(name) BETWEEN 1 AND 100),
    category TEXT NOT NULL CHECK(category IN ('Damage','Healing','Movement','Defense','Utility')),
    effect TEXT NOT NULL CHECK(length(effect) BETWEEN 1 AND 500),
    stacking TEXT NOT NULL CHECK(length(stacking) BETWEEN 1 AND 500),
    stack_type TEXT NOT NULL CHECK(stack_type IN ('Linear','Hyperbolic','Consumable','None'))
);
CREATE INDEX IF NOT EXISTS idx_items_category ON items(category);
