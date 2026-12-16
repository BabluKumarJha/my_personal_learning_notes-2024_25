use Database1
GO
select *from DemoTabelLevel

select *from DemoTabelLevel where rollno=1
-- We apply condition if roll number is equal to 1 then show data.

select *from DemoTabelLevel where City='Mumbai'
--In my case i search mumbai. then we get all mumbai record. Remember when we use string or character then put under single clause('')
-- like this "mumbai'/'Delhi' etc.

select *from DemoTabelLevel where MobileNo=322
-- By using this we can extract data.

Select *from DemoTabelLevel where Rollno >5
-- Here we searched rollno greater than 5, and we got all result greater than 5.

Select *from DemoTabelLevel where Rollno <5
select *from DemoTabelLevel where rollno <= 5
-- Here we searched rollno less than or equal to 5, and we got all result less than or equal 5.

select *from DemoTabelLevel where rollno >=10
select *from DemoTabelLevel where Rollno <> 14
--By using it we get all data apart from given data. In my case given data is 14.
-- Because i searched greater than or less than 14. And not equal to 14. That is why we got result apart from 14.

select *from DemoTabelLevel where city ='Delhi'
--It will show only delhi data.

select *from DemoTabelLevel where city >'Delhi'
--It show data in greater than date or ascending data like A,B,C,D,E,F,G,H,I etc. B is greater than A. Show this function is woriking like this.
select *from DemoTabelLevel where city <'Delhi'
--it will show data From D. like D,C,B,A.

select *from DemoTabelLevel where city <>'Delhi'
select *from DemoTabelLevel where city <'Delhi'
select *from DemoTabelLevel where city >='Delhi'
select *from DemoTabelLevel where city <='Delhi'
--this is easy we can not write every thing. but when we execute then it will work. we will not get error.