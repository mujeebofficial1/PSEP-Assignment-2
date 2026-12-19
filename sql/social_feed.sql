
-- Create social feed table
CREATE TABLE IF NOT EXISTS social_feed (
    post_id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL,
    likes INTEGER DEFAULT 0
);

-- Create follows relationship table
CREATE TABLE IF NOT EXISTS follows (
    follower_id INTEGER NOT NULL,
    followee_id INTEGER NOT NULL,
    PRIMARY KEY (follower_id, followee_id)
);

-- Insert sample posts
INSERT OR IGNORE INTO social_feed
(post_id, user_id, content, created_at, likes)
VALUES
(1, 101, 'Learning Python', '2026-12-01 10:00:00', 15),
(2, 102, 'Machine Learning Basics', '2026-12-02 11:00:00', 25),
(3, 101, 'Working with SQL', '2026-12-03 12:00:00', 10),
(4, 103, 'AI Projects', '2026-12-04 13:00:00', 30),
(5, 102, 'Data Analysis', '2026-12-05 14:00:00', 20);

-- Insert sample follow relationships
INSERT OR IGNORE INTO follows
(follower_id, followee_id)
VALUES
(101, 102),
(101, 103),
(102, 101),
(103, 102);
