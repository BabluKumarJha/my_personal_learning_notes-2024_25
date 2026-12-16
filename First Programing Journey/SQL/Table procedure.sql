/*CREATE proc p1 
AS 
Begin
Insert into demotable3 values('T9');
end*/
--If we use a variable in p1, after ones use we can not use in any other procedure.
/*CREATE proc p3
as
Begin
Insert into demotable3 values('T11');
end*/
-- By using this we can insert data. if we insert data in one procedure scope. Then we can not use same data in another procedure.
/*exec p;
exec p1;
exec p2;
exec p3 */
--by using this function we exit from this function
select @@IDENTITY

