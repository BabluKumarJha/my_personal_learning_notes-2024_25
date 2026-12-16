use Database1
go

select * from DemoTabelLevel where exists(Select 0);
select * from DemoTabelLevel where exists(Select 1);
select * from DemoTabelLevel where exists(Select null);

create table #Temp
(	
	Id		Int
)
--Insert into #Temp values(1);
select * from DemoTabelLevel where exists(Select id From #Temp);
drop table #Temp

select * from DemoTabelLevel where EXISTS(Select MobileNo from DemoTabelLevel where Rollno > 75);
--You did not get any data from database, When you search greater data. which is not exist. Or the data will be equal to max data.

/*
	Exists in IF CONDITION
*/
IF EXISTS(Select * From DemoTabelLevel where Rollno =9)
Begin
Select *From DemoTabelLevel where Rollno=8
End
Else
BEGIN
Select * from DemoTabelLevel where Rollno=6
END
--By using it we can get data condition wise data.

IF EXISTS(Select * From DemoTabelLevel where Rollno =75)
Begin
Select *From DemoTabelLevel where Rollno=8
End
Else
BEGIN
Select * from DemoTabelLevel where Rollno=12
END

/*
	EXISTS Correlated Subquery
*/

select * from DemoTabelLevel mob where EXISTS(SELECT *From DemoTabelLevel
where
mobileno=mob.mobileno and Rollno < 7)
--You can also used EXISTS. 
--This will be important method to  work with correlated.
select * from DemoTabelLevel mob where EXISTS(SELECT *From DemoTabelLevel
where
mobileno=mob.mobileno and Rollno > 7)

select * from DemoTabelLevel mob where EXISTS(SELECT *From DemoTabelLevel
where
mobileno=mob.mobileno and Rollno < 17)

