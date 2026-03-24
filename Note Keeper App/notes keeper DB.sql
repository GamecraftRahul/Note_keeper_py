-- Create the database
CREATE DATABASE IF NOT EXISTS notekeeperdb;

-- Select the database
USE notekeeperdb;

-- Create the notes table
CREATE TABLE IF NOT EXISTS notes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    content TEXT
);

-- Insert sample notes
INSERT INTO notes (title, content) VALUES
("Sample Note 1", "This is the first sample note."),
("Sample Note 2", "This is another simple example note."),
("Welcome Note", "Welcome to the Note Keeper application!"),
("Reminder", "Don't forget to practice Python today."),
("Ideas", "Write down your project ideas here.");
