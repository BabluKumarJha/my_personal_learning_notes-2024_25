create proc p4
as
begin
insert into demotable3 values('Rahul')
end

create proc p5
as
begin
insert into demotable4 values('Gajraj')
end

create proc p6
as
begin
insert into demotable5 values('Ankit')
end
--in past file i commented out all program. due to lack of my knowledge. But now i know, Which we have to execute. Select and execute.
insert into demotable3 values('C')
insert into demotable4 values('C#')
insert into demotable5 values('C++')
insert into demotable3 values('Java')
--All above data in default identity. 
--This data is known as default.
exec p4
exec p5
exec p6


-- Data insert two time, One by default and other by exec function. exec means execute.
select SCOPE_IDENTITY();
--this identity scope show, last update. Which was done by default.
--last generated value by default.

select *from demotable3
select *from demotable4
select *from demotable5

select @@Identity
-- @@identity show last update by any method. Whatever method doesn't matter.
--Any last updated value.