CREATE DATABASE IF NOT EXISTS laptops;

USE laptops;

DROP TABLE IF EXISTS predictions;

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ram INT,
    weight FLOAT,
    inches FLOAT,
    ssd INT,
    touch INT,
    predicted_price FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);