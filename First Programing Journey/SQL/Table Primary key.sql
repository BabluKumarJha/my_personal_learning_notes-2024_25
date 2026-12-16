use Database1
go 

create table testprimary
(
	RollNo int primary key,
	MobileNo Int Unique,
	city varchar(100)
)

insert into testprimary (MobileNo,city) values (33998,'Mumbai');
-- When we use primary in that case we can not leave null value in primary key. As i felt data we will get error. Because i left roll no without any value.

insert into testprimary (Rollno,MobileNo,city) values (21,84683,'Darbhanga')
-- It will run properly because all data is filled here. And Primary and Unique both data should be unique which means we can not use one value again and again.

insert into testprimary (rollno, city) values (20,'Delhi')
--In unique we can use one null value, as we used, but it can be used only one time.

select *from testprimary