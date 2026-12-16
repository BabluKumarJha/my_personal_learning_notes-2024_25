use Database1
go

/*create table test(
	[Roll Number] int Not null,
	Name varchar(100),
	Class varchar(10)
	
)*/
-- if we insert below this we will get error. Becasue we already defined roll no. as not null.
/*insert into test (Name,Class) Values ('Ranjeet','12');*/

--So we will enter like this.
--insert into test(Roll number, Name,Class) Values (1,'Ranjeet','12');

/*drop table test*/

/*create table test(
	[Roll] int Not null,
	[Name] varchar(100),
	Class varchar(10)
	
)*/
--So by using this we can insert data into column.
/*insert into test(Roll, [Name],Class) Values (1,'Ranjeet','12');
-- We can see here we can not leave vaccant column Roll, we must have to enter data in column Roll because we defined as not null.

insert into test(Roll,Class) Values (2,'12');
--we can leave vaccant null column. like here name is defined as null. So i left it vaccent but there is no any error.

insert into test (roll, [name]) values (3,'Rahul');*/
select *from test