-- Database Sistem Data Karyawan (MySQL / XAMPP)
-- Cara pakai: phpMyAdmin -> Impor -> pilih file ini -> Kirim

CREATE DATABASE IF NOT EXISTS db_karyawan;
USE db_karyawan;

CREATE TABLE IF NOT EXISTS karyawan (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    nip           VARCHAR(20)   NOT NULL UNIQUE,
    nama          VARCHAR(100)  NOT NULL,
    jabatan       VARCHAR(50)   NOT NULL,
    departemen    VARCHAR(50)   NOT NULL,
    gaji          DECIMAL(12,2) NOT NULL,
    tanggal_masuk DATE          NOT NULL
);

-- Data contoh (INSERT IGNORE: aman diimpor berulang kali)
INSERT IGNORE INTO karyawan (nip, nama, jabatan, departemen, gaji, tanggal_masuk) VALUES
('K001', 'Noel', 'Staff IT', 'Teknologi', 5000000, '2024-01-15'),
('K002', 'Kanesia', 'Manager', 'HRD', 9000000, '2023-03-01'),
('K003', 'Glady', 'Akuntan', 'Keuangan', 6500000, '2022-07-20');
