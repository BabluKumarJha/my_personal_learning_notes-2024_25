Create database Customers
use Customers
go
create table Customer
(
	Custid		Int unique not null,
	Cust_Name	Varchar(100),
	Order_id	Int unique,
	City		varchar(100),
	Tot_Amount	int
)

insert into Customer values
(1,'Ramu Sharma', 1001,'Debrugarh',5000),(2,'Rahul Gupta',1002,'Mumbai',10000),(3,'Rohit Kataria',1003,'Bangalore',7000),
(4,'Rakesh Kapar',1004,'Darbhanga',60000),(5,'Mohit Jha',1005,'Darbhanga',200000),(6,'Shiv Shankar',1006,'Samastipur',4000),
(7,'Raja Kumar',1007,'Sitamarhi',1000),(8,'Priyaranjan',1008,'Madhubani',2024),(9,'Rishikesh Mandal',1009,'Darbhanga',3003),
(10,'Roshan Jha',1010,'Sitamarhi',4003),(11,'Govind Sahu',1011,'Patna',3308),(12,'Shudhanshu Gupta',1012,'Arariya',203),
(13,'Kalyani Tiwari',1013,'Pune',2900),(14,'Dhanjay D Suja', 1014,'Nashik',5700),(15,'Lokesh Kumar',1015,'Dahisar',4000)

Create table Employee
(
	EmpId		Int unique not null,
	Emp_Name	Varchar(100),
	City		varchar(100),
	Salary		int
)

insert into Employee values
(1,'Ramu Sharma', 'Debrugarh',75000),(2,'Rahul Gupta','Mumbai',10000),(3,'Rohit Kataria','Bangalore',27000),
(4,'Rakesh Kapar','Darbhanga',60000),(5,'Mohit Jha','Darbhanga',200000),(6,'Shiv Shankar','Samastipur',42000),
(7,'Raja Kumar','Sitamarhi',10000),(8,'Priyaranjan','Madhubani',2024),(9,'Rishikesh Mandal','Darbhanga',31003),
(10,'Roshan Jha','Sitamarhi',54003),(11,'Govind Sahu','Patna',3308),(12,'Shudhanshu Gupta','Arariya',20300),
(13,'Kalyani Tiwari','Pune',21900),(14,'Dhanjay D Suja','Nashik',5700),(15,'Lokesh Kumar','Dahisar',14000)