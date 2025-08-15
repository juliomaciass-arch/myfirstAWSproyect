# Project: Deploying a Dynamic Web Application on AWS
This project demonstrates the ability to set up a basic, functional application architecture on the Amazon Web Services (AWS) cloud. The application consists of a web server that connects to a database to retrieve and display data dynamically.

# Architecture and AWS Services
The application's architecture is composed of two main AWS services:

Amazon EC2 (Elastic Compute Cloud): A virtual machine instance used as the web server.

Amazon RDS (Relational Database Service): A managed MySQL database used to store the application's data.

Communication between the EC2 server and the RDS database is managed through Security Groups, which act as virtual firewalls to control network traffic and ensure secure access.

Key Learnings and Commands
This section outlines the main commands and lessons learned while deploying the application.

For the EC2 Instance (Web Server):

Bash

sudo apt install -y python3 python3-pip
sudo apt install -y python3-pymysql
python3 test_db.py
Lesson Learned: Installing Python libraries with apt rather than pip to avoid conflicts in a system-managed environment.

For the MySQL Database (on RDS):

Bash

mysql -h YOUR_RDS_ENDPOINT -u YOUR_RDS_USER -p
CREATE DATABASE my_project;
USE my_project;
CREATE TABLE users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100));
Lesson Learned: Understanding SQL syntax and the importance of a semicolon (;) to terminate commands, as well as distinguishing between the database endpoint and the database name.

This project showcases hands-on experience in cloud infrastructure setup, a fundamental skill for any cloud or DevOps role.
