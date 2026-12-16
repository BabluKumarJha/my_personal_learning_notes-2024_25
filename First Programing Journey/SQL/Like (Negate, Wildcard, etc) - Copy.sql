use Database1
go
/*
	% Percent Wild Card
	any string of zero or more characters.
*/

select *from DemoTabelLevel
--Find Students details whose city name start with a character like M.
--Find Students details whose city name end with a character like A.
--Find Students details whose city name contains L.
--Find students details whose city name contains Ai.

Select *from DemoTabelLevel where City like 'M%'
--Q1) solved. Use percent symbol in ending.
Select *from DemoTabelLevel where city like '%A'
--Q2) solved. Use percent symbol in starting.
select *from DemoTabelLevel where city like '%L%'
--Q3) Solved. Use percent symbol in starting and ending both.
Select * from DemoTabelLevel where City like '%Ai%'
--Q4) Solved. Use percent symbol in starting and ending both.

/*
	_ Underscore
	Represent single character
*/

select *from DemoTabelLevel 
-- Single character ('_').
select *from DemoTabelLevel where City like '_'
--There is no any single character in city name.

--Double character('__').
Select *from DemoTabelLevel where City like '__'

--Triple character('___').
Select *from DemoTabelLevel where City like '___'

--Four Character('____').
Select * From DemoTabelLevel Where City like '____'

--Five Character('_____').
Select * from DemoTabelLevel where city like '_____'

--Six characters('______').
Select * from DemoTabelLevel where City like '______'

--Seven characters('_______')
Select * from DemoTabelLevel where city like '_______'

--Eight Characters('________')
Select * from DemoTabelLevel where City like '________'

--Nine Characters('_________')
Select * From DemoTabelLevel where City like '_________'


/* Multiple name find or multiple data find. */
Select * from DemoTabelLevel where city like '[D]%'
--By using it we get all data from starting character D. But currently i find only single character or data.

Select * from DemoTabelLevel where city like '[dm]%'
--Here we get multiple data starting from D and M.
-- Same we can find more data.

Select * from DemoTabelLevel where city like '[vdpm]%'
--Here we got multiple data starting with VDPM. Like this we can find various data.

Select * from DemoTabelLevel where City like '%[a]'
--Similarly we can find ending character.

Select * from DemoTabelLevel where City like '%[adi]'
--Here we got multiple data.

Select * from DemoTabelLevel where City like '%[demio]%'
--Similarly we can find multiple data which contains these anyone.

/* 
	^ negate Opereater
	The [List of Characters] Wildcard:
	Any single character within the specified set
*/
Select * From DemoTabelLevel 
Select * from DemoTabelLevel where City like '[^b]%'
-- By using it we can find character or data who does not searched.
-- By using it we can find out whose data. who does not started from The given character.

Select * From DemoTabelLevel where city like '[^abcd]%'
-- By using it we can find out apart from these given characters.

Select * From DemoTabelLevel where City like '%[^ia]'
--We are finding the data which does not end with IA.

--Provide range suppose we need data from A to B.
SElect * from DemoTabelLevel where City like '[a-d]%'
--here we got data from A to D. or Between A to D.

Select * from DemoTabelLevel where City like '[M-Z]%'
--You can give different criteria.

Select * from DemoTabelLevel where City like '%[M-Z]'
--Here we provide range end Between M to Z.

Select * From DemoTabelLevel where City like '%[d-t]%'
--Here we provide range (D-T), Who contain any one character between D to T.

