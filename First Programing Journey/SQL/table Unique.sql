use Database1
go

/*create table test1 (
	RollNo INT, 
	[Name] varchar(100),
	Class varchar(100)
)

insert into test1 ([Name],Class) values('Rakesh','11');

select *from test1
delete from test1;
-- By using this we can delete data.

alter table test1 alter column RollNo INT Not null; */
-- By using this we can change column.

/*create table testunique
(
	RollNo INT unique, 
	[Name] varchar(100),
	Class varchar(100)
)*/


insert into testunique([RollNo],[Name],Class) values(5,'Rakesh','11');

insert into testunique([RollNo],[Name],Class) values(1,'Ramesh','11');
select *from testunique

alter table testunique add constraint UniqueRollNo Unique(RollNo)