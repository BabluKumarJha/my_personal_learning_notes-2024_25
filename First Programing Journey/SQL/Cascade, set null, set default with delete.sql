use Customers
go

create table custpk1
(
	Cust_Id		INt Primary key,
	Cust_Name	Varchar(100)
)
Insert into custpk1 (Cust_Id, Cust_Name) values
(1,'Gautam'),(2,'Raju'),(3,'Ramu'),(4,'Shayamu'),(5,'Shyam'),(6,'Rakesh'),(7,'Yuvraj'),(8,'Dinesh'),(9,'Vikash'),(10,'Vidyut'),(11,'Roshan'),
(12,'Rhitik'),(13,'Roshan'),(14,'Rahul'),(15,'Rishikesh'),(16,'Akhilesh'),(17,'Bittu'),(18,'Babu'),(19,'Balbir'),(20,'Mohit')

Create Table orders1
(
Order_Id		Int Identity(1000,1),
Cust_Id			Int,
Item			Varchar(100)
FOREIGN KEY (Cust_Id) REFERENCES Custpk1(cust_id)
)
Insert into Orders1 (Cust_Id,Item) values
(1,'Pen'),(2,'Pen'),(3,'Mouse'),(4,'Keyboard'),(5,'CPU'),(6,'Mouse'),(7,'Pad'),(8,'CPU'),(9,'Keyboard'),(10,'Laptop'),
(11,'Monitor'),(12,'Book'),(13,'Printer'),(14,'Printer'),(15,'Laptop'),(16,'Mouse'),(17,'Keyboard'),
(18,'Pad'),(19,'UPC'),(20,'Mobile')

Select * from custpk1
select * from orders1

Delete from custpk1 where Cust_Id=1
--We got error. Because custpk1(Cust_Id) is connected to child table.


/* When we will use 
	ON DELETE CASCADE
	Then we will able to delete data from Primary key or Master data or Parent key.
*/
--First we have to drop table for in my case but you can apply before create.

drop table custpk1
drop table orders1

Select *from custpk1
Select * from orders1

create table CustPk1
(
	Cust_Id		INt Primary key,
	Cust_Name	Varchar(100)
)

Insert into custpk1 (Cust_Id, Cust_Name) values
(1,'Gautam'),(2,'Raju'),(3,'Ramu'),(4,'Shayamu'),(5,'Shyam'),(6,'Rakesh'),(7,'Yuvraj'),(8,'Dinesh'),(9,'Vikash'),(10,'Vidyut'),(11,'Roshan'),
(12,'Rhitik'),(13,'Roshan'),(14,'Rahul'),(15,'Rishikesh'),(16,'Akhilesh'),(17,'Bittu'),(18,'Babu'),(19,'Balbir'),(20,'Mohit')

Create Table Orders1
(
Order_Id		Int Identity(1000,1),
Cust_Id			Int,
Item			Varchar(100)
FOREIGN KEY (Cust_Id) REFERENCES Custpk1(cust_id)
ON DELETE CASCADE
)
Insert into Orders1 (Cust_Id,Item) values
(1,'Pen'),(2,'Pen'),(3,'Mouse'),(4,'Keyboard'),(5,'CPU'),(6,'Mouse'),(7,'Pad'),(8,'CPU'),(9,'Keyboard'),(10,'Laptop'),
(11,'Monitor'),(12,'Book'),(13,'Printer'),(14,'Printer'),(15,'Laptop'),(16,'Mouse'),(17,'Keyboard'),
(18,'Pad'),(19,'UPC'),(20,'Mobile')

dELETE FROM custpk1 where Cust_Id=1
--Now we can able to delete.
--After apply cascade we are eligible to delete data from parent table.

drop table CustPk1
drop table Orders1
/* SET NULL
We want to delete from parent table and in child table show null.

*/

create table CustPk1
(
	Cust_Id		INt Primary key,
	Cust_Name	Varchar(100)
)

Create Table Orders1
(
Order_Id		Int Identity(1000,1),
Cust_Id			Int,
Item			Varchar(100)
FOREIGN KEY (Cust_Id) REFERENCES Custpk1(cust_id)
ON DELETE SET NULL
)

select * from CustPk1
select * from Orders1

delete from CustPk1 where Cust_Id=1
--Here data is deleted from parent table and showing null in child table.
--Cust_id replaced by null.

delete from CustPk1 where Cust_Id = 3

drop table CustPk1
drop table Orders1

/*
	SET DEFAULT
	which means when we delete data from parent table, then child table automatic fill by default value.

*/
create table CustPk1
(
	Cust_Id		INt Primary key,
	Cust_Name	Varchar(100)
)

Create Table Orders1
(
Order_Id		Int Identity(1000,1),
Cust_Id			Int NOT NULL DEFAULT 1,
Item			Varchar(100)
FOREIGN KEY (Cust_Id) REFERENCES Custpk1(cust_id)
ON DELETE SET DEFAULT
)

select *from CustPk1
select * from Orders1

DELETE from CustPk1 where Cust_Id = 3
--Here cust id deleted from parent table and replaced by default value in child table.

DELETE from custpk1 where Cust_Id = 4

drop table CustPk1
drop table Orders1

/*
	ON UPDATE
	Update data in child table.

*/
create table CustPk1
(
	Cust_Id		INt Primary key,
	Cust_Name	Varchar(100)
)

Create Table Orders1
(
Order_Id		Int Identity(1000,1),
Cust_Id			Int NOT NULL DEFAULT 1,
Item			Varchar(100)
FOREIGN KEY (Cust_Id) REFERENCES Custpk1(cust_id)
ON UPDATE CASCADE
)

select *from CustPk1
select * from Orders1

DELETE FROM CustPk1 where Cust_Id = 2
UPDATE custpk1 SET Cust_Id = 25 Where Cust_Id = 2
--Here parent table data deleted but child table data was updated by 25.