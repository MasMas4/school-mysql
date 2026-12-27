-- Создание базы данных и таблиц информационной системы школы (MySQL)
CREATE DATABASE IF NOT EXISTS school CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE school;

DROP TABLE IF EXISTS Journal;
DROP TABLE IF EXISTS Teaching_Load;
DROP TABLE IF EXISTS Student_Parent;
DROP TABLE IF EXISTS Parent;
DROP TABLE IF EXISTS Student;
DROP TABLE IF EXISTS Class;
DROP TABLE IF EXISTS Teacher_Subject;
DROP TABLE IF EXISTS Subject;
DROP TABLE IF EXISTS Teacher;

-- Учителя
CREATE TABLE Teacher (
    id_teacher INT PRIMARY KEY AUTO_INCREMENT,
    last_name VARCHAR(50),
    first_name VARCHAR(50),
    middle_name VARCHAR(50),
    passport_data VARCHAR(100),
    start_date DATE,
    school_join_date DATE,
    birth_date DATE
);

CREATE TABLE Subject (
    id_subject INT PRIMARY KEY AUTO_INCREMENT,
    subject_name VARCHAR(50) UNIQUE
);

CREATE TABLE Teacher_Subject (
    id_teacher INT,
    id_subject INT,
    PRIMARY KEY (id_teacher,id_subject)
);

CREATE TABLE Class (
    id_class INT PRIMARY KEY AUTO_INCREMENT,
    grade INT,
    letter VARCHAR(1),
    id_teacher INT UNIQUE
);

CREATE TABLE Student (
    id_student INT PRIMARY KEY AUTO_INCREMENT,
    last_name VARCHAR(50),
    first_name VARCHAR(50),
    middle_name VARCHAR(50),
    birth_date DATE,
    address VARCHAR(200),
    enrollment_date DATE,
    phone VARCHAR(20),
    id_class INT,
    gender CHAR(1)
);

-- DATA INSERT
-- gender: 'M' = male, 'F' = female
-- enrollment_date = 2026 - class_year
CREATE TABLE Parent (
    id_parent INT PRIMARY KEY AUTO_INCREMENT,
    last_name VARCHAR(50),
    first_name VARCHAR(50),
    middle_name VARCHAR(50),
    phone VARCHAR(20),
    email VARCHAR(100),
    workplace VARCHAR(100),
    address VARCHAR(200)
);

-- (сильно расширено — 30+ родителей)
CREATE TABLE Student_Parent (
    id_student INT,
    id_parent INT,
    relationship_type VARCHAR(30),
    PRIMARY KEY (id_student,id_parent)
);

-- (логично распределено)
CREATE TABLE Teaching_Load (
    id_load INT PRIMARY KEY AUTO_INCREMENT,
    id_teacher INT,
    id_class INT,
    id_subject INT,
    hours_per_week INT,
    academic_year VARCHAR(20)
);

CREATE TABLE Journal (
    id_journal INT PRIMARY KEY AUTO_INCREMENT,
    id_student INT,
    id_teacher INT,
    id_subject INT,
    grade INT,
    grade_date DATE
);
