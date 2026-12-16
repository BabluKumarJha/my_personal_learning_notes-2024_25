USE Database1 
GO
Select *FROM Demotabellevel
--We are using SELECT for selecting the data or watching the data. 
--After Select we are using *. * is a expression.
--Then we are using FROM. FROM, is used to provide the range, where you want to find.
--WHERE is optional. Some time when we need to change in any specific coloumn or data then we are using WHERE function.
--ASC or DSC is this is also optional. ASC means Ascending and DSC means Descending.

Select *From DemoTabelLevel where Rollno=1
--Here we used all apart from ASC/DSC. SELECT,*,FROM and WHERE

Select *from DemoTabelLevel
Select MobileNo from DemoTabelLevel
--By using this we can filter the data. I want to see only Mobile Number. So i selected MObileNo. 
--When we used column name then we remove star symbol(*), and using column name. We get only those data which column name we use.

Select MobileNo,RollNo from DemoTabelLevel
--Here we get only two column which is mentioned above (MobileNo, RollNo). We have less number of data. But same we have to 
-- Work on large number of data.
--They  did not affect data. Just can change only order.

Select TOP 5 *from DemoTabelLevel
-- By using it we can see top data. Currently we have mobile no so i applied on MobileNo. But we can take Salary rank etc.
Select top 4 *From DemoTabelLevel
select top 2 *from demotabellevel
Select top 1 *from demotabellevel 
--Like this you can filter data eaisly.

-- I will remove duplicate. By using DISTINCT Function
Select Distinct City from DemoTabelLevel
--By using it we can remove duplicate.

Select distinct rollno from demotabellevel
--Here i also removed duplicate roll number.

Select distinct MobileNo from demotabellevel
select distinct city,MobileNo from DemoTabelLevel
--Here you will confused. Becauase here is some duplicate data. But when you will see carefully. Then you will get.
--City name is same but mobile number is different and when mobile number is same then city name is different.
--This is also known as combination filter.

select distinct rollno, city from DemoTabelLevel
select distinct city, Mobileno,rollno from demotabellevel

Select distinct rollno, rollno from demotabellevel
--we can use also in that way. But this is not useful.

select *from Database1.dbo.DemoTabelLevel
--We can also use like this and see all data.

select rollno from Database1.dbo.DemoTabelLevel
select distinct rollno from Database1.dbo.DemoTabelLevel
-- We can also use like this.