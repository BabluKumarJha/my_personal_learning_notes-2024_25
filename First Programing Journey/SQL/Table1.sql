use Database1
go



create table Data1
 (
	[Customer Id] varchar(100),
	[First Name] varchar(100),
	[Middle Name] varchar(100),
	[Last Name] varchar(100),
	[Date of Birth] datetime,
	[Mobile Number] int,
	City varchar(100),
	Gender varchar(1),
	[State] varchar(100),
	Country varchar(100),
	[Pin code] int
)

select *from Data1
