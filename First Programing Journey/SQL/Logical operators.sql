use Database1
go

/*
	Logical Operator
	AND 
	OR 
	IN
	BETWEEN
	EXISTS
	LIKE
	NOT
	IS NULL
*/

Select *from DemoTabelLevel 
Select *from DemoTabelLevel WHERE Rollno >12 AND City = 'Delhi'
--We using it for applying condition in two table.

Select *from DemoTabelLevel WHERE Rollno >12 OR City = 'Delhi'

Select *from DemoTabelLevel where rollno < 13 or MobileNo = 323
Select *from DemoTabelLevel where rollno < 13 or MobileNo > 323
Select *from DemoTabelLevel where rollno < 13 or MobileNo >= 323
Select *from DemoTabelLevel where rollno <= 13 or MobileNo >= 323
Select *from DemoTabelLevel where rollno < 13 and MobileNo >= 323
--You can apply like this you can apply more condition.

Select *from DemoTabelLevel where rollno BETWEEN 5 AND 18
-- We get data between given range.

IF EXISTS (Select * from DemoTabelLevel WHERE Rollno =12)
PRINT 'YES'
ELSE
PRINT 'NO'
--THIS IS IF or else statement.
IF EXISTS (Select * from DemoTabelLevel WHERE Rollno >=112)
PRINT 'YES'
ELSE
PRINT 'NO'

IF EXISTS (Select * from DemoTabelLevel WHERE Rollno >=112)
PRINT 'YES'
ELSE
PRINT 'NO'

IF EXISTS (Select * from DemoTabelLevel WHERE Rollno =112)
PRINT 'YES'
ELSE
PRINT 'NO'

IF EXISTS (Select * from DemoTabelLevel WHERE Rollno <=112)
PRINT 'YES'
ELSE
PRINT 'NO'

select * from DemoTabelLevel where city  is null
--By using it we can find null value. If null value will exist then it will show that value.

select * from DemoTabelLevel where City like 'm%'
--It will show data. Which start from M.
--For this we will use single percentage symbol after character.

select * from DemoTabelLevel where City like '%m%'
-- It show all data those data using M. it does not matter their position.
--For this we will use single percentage symbol before and after character.
