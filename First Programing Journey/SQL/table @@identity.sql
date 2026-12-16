use Database1
go

/*CREATE TABLE DemoTable5
(
	id		Int Identity(1,1),
	FName	varchar(100),
)

CREATE TABLE DemoTable3
(
	Id		INT identity(200,1),
	FName	varchar(100)
)

CREATE TABLE DemoTable4
(
	Id		int Identity(300,1),
	FName	varchar(100)
)*/

-- @@IDENTITY it return latest updated data from current session. In current session may be many table open or in working condition.
--But it return lattest update. Last time date update from whom table. So this function return that. So we can see with example.


/*Insert into DemoTable3 values('T3');
iNSert into DemoTable4 values('T4');
Insert into DemoTable5 values('T5');*/
--In above given case you can clearly see we are inserting data at list time in demotable5. So we get in result 1.
--Because demotable5 id start with 1.

/*Insert into DemoTable5 values('dT3');
iNSert into DemoTable4 values('dT4');
Insert into DemoTable4 values('dT5');*/
-- Here we can see, at the last time we update demotable4. And demotable4 start with 300. And 300 is already filled. So now filled in 
--302. So, we get last update in 302.

/*Insert into DemoTable5 values('dtT3');
iNSert into DemoTable4 values('dtT4');
Insert into DemoTable3 values('dt5');*/
--Here we last update demotable3. So we get 201. Because demotable3 start from 200.
select @@IDENTITY

select *from demotable3
select *from demotable4
select *from demotable5