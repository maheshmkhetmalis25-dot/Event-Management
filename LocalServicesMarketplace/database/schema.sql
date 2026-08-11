CREATE DATABASE IF NOT EXISTS local_services
CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE local_services;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS requests;
DROP TABLE IF EXISTS freelancers;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE freelancers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    skills VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    hourly_rate DECIMAL(10,2) NOT NULL,
    bio TEXT NOT NULL,
    email VARCHAR(150) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    image VARCHAR(255) NOT NULL DEFAULT 'freelancer-default.jpg',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_freelancer_city (city),
    INDEX idx_freelancer_rate (hourly_rate),
    INDEX idx_freelancer_skills (skills)
);

CREATE TABLE requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(180) NOT NULL,
    task_description TEXT NOT NULL,
    budget DECIMAL(10,2) NOT NULL,
    city VARCHAR(100) NOT NULL,
    contact_email VARCHAR(150) NOT NULL,
    contact_phone VARCHAR(30) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_request_city (city),
    INDEX idx_request_budget (budget)
);

INSERT INTO freelancers
(name, skills, city, hourly_rate, bio, email, phone, image)
VALUES
('Aarav Mehta','Web Design, UI/UX, Figma','Pune',650,
 'I create clean, modern websites and app interfaces for small businesses and student projects.',
 'aarav@example.com','+91 90000 10001','freelancer-tech.svg'),
('Diya Sharma','Photography, Photo Editing, Lightroom','Mumbai',900,
 'Lifestyle and event photographer helping local brands and people tell better stories through images.',
 'diya@example.com','+91 90000 10002','freelancer-photo.svg'),
('Kabir Singh','Video Editing, Reels, Motion Graphics','Delhi',750,
 'Short-form video editor focused on social media reels, promos and engaging visual content.',
 'kabir@example.com','+91 90000 10003','freelancer-video.svg'),
('Ananya Rao','Content Writing, SEO, Copywriting','Bengaluru',550,
 'I write clear, useful content for websites, blogs, product pages and local businesses.',
 'ananya@example.com','+91 90000 10004','freelancer-writing.svg');

INSERT INTO requests
(title,task_description,budget,city,contact_email,contact_phone)
VALUES
('Build a portfolio website',
 'Need a simple responsive portfolio website for a local architect. Looking for a clean design and mobile-friendly pages.',
 12000,'Pune','client1@example.com','+91 91111 20001'),
('Edit a batch of Instagram reels',
 'Need help editing 10 short food reels with captions, cuts, music timing and simple transitions.',
 8000,'Mumbai','client2@example.com','+91 91111 20002'),
('Write website content',
 'Looking for a writer to create homepage, about and service-page copy for a small consulting company.',
 6000,'Bengaluru','client3@example.com','+91 91111 20003');
