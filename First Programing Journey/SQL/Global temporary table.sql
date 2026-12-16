USE DemoDatabase2
go

Create table #TempStudent
(
	RollNO		Int primary key,
	City		Varchar(100)
)
insert into #TempStudent (RollNO,City) values(1,'Mumbai');
insert into #TempStudent (RollNO,City) values(2,'Delhi');
insert into #TempStudent (RollNO,City) values(3,'Malbourn');
insert into #TempStudent (RollNO,City) values(4,'Sidney');
--drop table #TempStudent
select *from #TempStudent

create table ##GlobalTemp
(
	RollNo		Int Unique,
	City		varchar(100)

)

insert into ##GlobalTemp (RollNo,City)values(1,'Darbhanga');
Insert into ##GlobalTemp(RollNo,City)values (2,'Paris');
insert into ##GlobalTemp (RollNo,City) values(3,'Delhi'),(4,'Navi Mumbai'),(5,'Bangalore')
-- We can also store data like this.
select *from ##GlobalTemp

--Global Temporary Table can be accessed by any where. Either your table your are working same connection.
-- Global connection Automatic drop or Close, when we close all connection.

--But Local connection will drop when we close that particular database or connection.