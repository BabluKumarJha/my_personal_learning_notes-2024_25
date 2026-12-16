use Demodatabase2
go

select *from studentsmarkpk
select *from studentsmarkfk

select *INTO #localTemp From studentsmarkpk;
-- By using we can create Local tem. These Table can be call locally only.
Select *from #localTemp

delete from #localTemp WhERE RollNo=1
--By using we can delete data from local temporary. But data does not delete from original table.
-- There is no impact on Original table.

Select *INTO #glocalTemp FROM studentsmarkfk;
--By using we can create Gobal Temp. And we can call globally.

select *from #glocalTemp
DELETE FROM #glocalTemp WHERE RollNo = 2
--Local Temporary table creadet by single #. Where Global table created by double ##. Here #GlocalTemp is also a local temporary table.

select *from studentsmarkpk
select *from studentsmarkfk

--Drop table #localTemp
--By using drop function we can drop table.
Create table #Temp1
(
	Class		Int,
	[Name]		varchar(100) not null,
	City		Varchar(100) Not NULL
)
--We can create temporary table two ways.
-- By using it we can drop local temporary table. 

--Now i will create Global Temporary table.

Create Table ##GTable
(
	Roll		Int primary key,
	Class		int,
	City		varchar(100)
)

Select *into ##GTable1 From studentsmarkfk
-- These are the two ways we can create Global or local Temporary table.

insert into ##GTable (Roll,City) values(1,'Mumbai');
insert into ##GTable (Roll,City) values(2,'Delhi');
insert into ##GTable (Roll,City) values(3,'Malbourn');
insert into ##GTable (Roll,City) values(4,'Sidney');

SELECT *From ##GTable
SELECT *From ##GTable1
--Global Temporary Table can be accessed by any where. Either your table your are working same connection.
-- Global connection Automatic drop or Close, when we close all connection.

--But Local connection will drop when we close that particular database or connection.