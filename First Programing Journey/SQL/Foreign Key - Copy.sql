use Customers
go

create table custpk
(
	Cust_Id		INt Primary key,
	Cust_Name	Varchar(100)
)
Insert into custpk (Cust_Id, Cust_Name) values
(1,'Gautam'),(2,'Raju'),(3,'Ramu'),(4,'Shayamu'),(5,'Shyam'),(6,'Rakesh'),(7,'Yuvraj'),(8,'Dinesh'),(9,'Vikash'),(10,'Vidyut'),(11,'Roshan'),
(12,'Rhitik'),(13,'Roshan'),(14,'Rahul'),(15,'Rishikesh'),(16,'Akhilesh'),(17,'Bittu'),(18,'Babu'),(19,'Balbir'),(20,'Mohit')

Create Table orders
(
Order_Id		Int Identity(1000,1),
Cust_Id			Int,
Item			Varchar(100)
FOREIGN KEY (Cust_Id) REFERENCES Custpk(cust_id)
)
Insert into Orders (Cust_Id,Item) values
(1,'Pen'),(2,'Pen'),(3,'Mouse'),(4,'Keyboard'),(5,'CPU'),(6,'Mouse'),(7,'Pad'),(8,'CPU'),(9,'Keyboard'),(10,'Laptop'),
(11,'Monitor'),(12,'Book'),(13,'Printer'),(14,'Printer'),(15,'Laptop'),(16,'Mouse'),(17,'Keyboard'),
(18,'Pad'),(19,'UPC'),(20,'Mobile')

Select * from custpk
select * from orders

Delete from custpk where Cust_Id=1
--The DELETE statement conflicted with the REFERENCE constraint "FK__orders__Item__619B8048". The conflict occurred in database "Customers", table "dbo.orders", column 'Cust_Id'
--We got this error. Because custpk(Cust_Id) is connected to child table.
--If we have to delete then first delete from Foreign key or child table.

--We have to option either delete first Child data (Foreign key) or Drop table or Alter table.