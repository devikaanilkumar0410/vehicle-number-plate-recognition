CREATE DATABASE IF NOT EXISTS vehicle_number;
USE vehicle_number;

CREATE TABLE vehicle_owner (
    id INT AUTO_INCREMENT PRIMARY KEY,
    registration_number VARCHAR(20) NOT NULL,
    owner_name VARCHAR(100),
    house_name VARCHAR(100),
    place VARCHAR(100),
    phone_number VARCHAR(15)
);

INSERT INTO vehicle_owner
(registration_number, owner_name, house_name, place, phone_number)
VALUES
('KL07AB1234', 'Arjun Kumar', 'Green Villa', 'Ernakulam', '9876543210'),
('KL01CD5678', 'Rahul Nair', 'Lake View', 'Kochi', '9876541111'),
('KL05EF9012', 'Anita Joseph', 'Rose Cottage', 'Aluva', '9876500000'),
('KL10GH3456', 'Suresh Pillai', 'Palm House', 'Thrissur', '9123456789'),
('TN99F2378', 'Meera Nair', 'Sunshine Villa', 'Kottayam', '9012345678'),
('21BH2345AA', 'Rahul Sharma', 'Sunrise Villa', 'Delhi', '9876543210');