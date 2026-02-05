CREATE DATABASE hospital_dashboard;
USE hospital_dashboard;

CREATE TABLE patients (
    patient_id INT PRIMARY KEY,
    age INT,
    gender VARCHAR(10),
    insurance_type VARCHAR(20)
);

CREATE TABLE admissions (
    admission_id INT PRIMARY KEY,
    patient_id INT,
    department VARCHAR(50),
    admission_date DATE,
    discharge_date DATE,
    admission_type VARCHAR(20),
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
);

CREATE TABLE doctors (
    doctor_id INT PRIMARY KEY,
    department VARCHAR(50),
    available_hours INT,
    booked_hours INT
);

CREATE TABLE beds (
    bed_id INT PRIMARY KEY,
    department VARCHAR(50),
    is_occupied BOOLEAN,
    record_date DATE
);


CREATE TABLE outcomes (
    patient_id INT,
    outcome VARCHAR(20),
    readmitted_30_days BOOLEAN,
    FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
);

LOAD DATA INFILE
'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/admissions.csv'
INTO TABLE admissions
FIELDS TERMINATED BY ','
IGNORE 1 ROWS;


SELECT 
AVG(DATEDIFF(discharge_date, admission_date)) AS ALOS
FROM admissions;

SELECT 
( SUM(is_occupied) / COUNT(*) ) * 100 AS occupancy_rate
FROM beds;

SELECT 
( SUM(readmitted_30_days) / COUNT(*) ) * 100 AS readmission_rate
FROM outcomes;

SELECT 
doctor_id,
(booked_hours / available_hours) * 100 AS utilization_percent
FROM doctors;

SELECT admission_type, COUNT(*) 
FROM admissions
GROUP BY admission_type;











