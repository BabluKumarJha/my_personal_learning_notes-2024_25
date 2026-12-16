use Customers
go

/*
	ASCII: Return the ASCII code value of a character.
	Lower Case 97-122
	Upper Case 65-90
*/

Select ASCII ('B')
--Upper case value of B = 66. Because upper case start from 65 so 65 is asigned for a and 90 is assigned for z. 
select ASCII ('b')
--Lower case value of B = 98. Because lower case start from 97 so 97 is asigned for A and 122 is assigned for Z.
Select ASCII ('k')
--here the value of k(lower case) is 107.
Select ASCII ('K')
--here the value of K(lower case) is 75.

/*
	CHAR: Just opposite to ASCII.
	It convert number to string.
*/

Select char (104)
--here 104 is assigned for lower Case h.
Select char (120)
--here 120 assigned for x (lower case).

Select char (69)
--Upper case E.
Select char (83)
--Upper case S.

/*
	CHARINDEX: Search for a substring inside a string starting form a specified location and return the position.
	Syntex: charindex(expressionToFind,expressionToSearch)
*/

select CHARINDEX ('Ma','lotusamaze')
--here is 7 character.
/*
	CONCAT: Join two or more strings into one string.
	Syntax: CONCAT(string_value1,string_value2[,string_valueN])
*/
select CONCAT ('lotusamaze','solution')
--concatenated sucessfully but without space.
select CONCAT('Lotusamaze', 'IT', 'Solution')
--Without space.

select CONCAT ('Lotusamaze',' ', 'IT', ' ','Solution')
--Here you can see space. Because i used space between word as a string.
select CONCAT ('Lotusamaze','_', 'IT', '_','Solution')
--here you can see underscore between words. Because i used underscore.
/*
	Data extracton. If we have to find out data form left side then we have to use LEFT. as same with right.
*/
select left('Lotusamaze',4)
--Here you will get form left side. So you will get Lotu.

Select RIGHT ('Lotusamaze',4)
--Here you will get form right side. So you will get maze.

select Left (' Bablu Kumar Jha', 12)
select right (' Bablu Kumar Jha', 8)
/*
	LEN: Return number of characters of a character string
	LOWER: Convert a stirng to lowercase.
	UPPER: Convert a string to uppercase.
*/
select LEN ('Bablu Kumar Jha')
-- Here return my name length is 15.
select upper ('Bablu Kumar Jha')
select lower ('Bablu Kumar Jha')

select CONCAT ('Bablu		','		Kumar		','		 Jha')
-- We will remove unwanted space.

/*
	LTRIM: Return a new string form a specified string after removing all leading blanks.
	RTRIM: Return a new string form a specified string after removing all leading blanks.
*/
SELECT CONCAT('LOTUSAMZE	','		SOLUTIONS')
SELECT CONCAT(RTRIM('LOTUSAMZE	'),LTRIM('		SOLUTIONS'))
--BY using it left and right space

/*
	PATINDEX: Returns the starting position of the first occurance of a patter in a string.
	Syntex: PATINDEX ('%pattern%', expression)
*/
select PATINDEX ('%ama%','Lotusamaze')
--it is searching pattern start from which index.

select PATINDEX ('%Jha%', 'Bablu Kumar Jha')
--Here Jha start from 13 index. Here pattern is Jha.
select PATINDEX ('%Jha%', ' Kumar Bablu Kumar Jha')
select PATINDEX ('%abl%', ' Bablu Kumar Jha')

/*
	REPLACE: Replace all occurances of a substring, within a string, with another substring.
	Syntex: REPLACE (string_expression, string_pattern, string_replacement)
*/
select REPLACE ('Bablu 123', '123','Kumar Jha')
--In this case 123 is replaced by Kumar Jha.
select REPLACE ('Bablu', 'u','Kumar Jha')
--In this case u is replaced by Kumar Jha.

/*
	Stuff: Delete a part of a string and then insert another substring into the string.
	Syntex: STUFF (character_expression, start, length, replacewith_expression)
*/
select stuff ('Bablu123',4,1,'Kumar Jha')
-- By using it we can replace character position. First delete then replace.
select stuff ('Bablu123',1,3,'Kumar Jha')
select stuff ('Bablu123',1,1,'Kumar Jha')
select stuff ('Bablu123',2,1,'Kumar Jha')
select stuff ('Bablu',2,1,'Kumar Jha')