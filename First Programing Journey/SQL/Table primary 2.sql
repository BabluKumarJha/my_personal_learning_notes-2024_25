use Database1
go 

/*create table test2
(
	Id		int primary key,
	FName	varchar(100)
)*/

/*insert into test2 values(1,'John');*/
--Id value must be fill and unique. But name can be same.

/*insert into test2 values(1,'Johnny');*/
--here we get error because i filled same id. And we can not leave vacccent.

/*insert into test2 values(2,'John');*/
-- here Fname is same but id is different so we stored data without any error.

insert into test2 values(4,'Jagdish');
--It can be work eaisly. Without any issue. Because id is unique.
select *from test2