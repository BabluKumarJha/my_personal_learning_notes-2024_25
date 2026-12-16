/*CREATE DATABASE DemoDatabase*/
/*by using this syntx we can create new database*/



/* In SQL for comenting or comment we are using [(/* and */) start commenting with this /* and close comment with */] */

/*for rename or change database name we are using this function mention below.*/
/*DROP DATABASE DemoDatabase*/


/*ALTER DATABASE DemoDatabase MODIFY NAME=New_DemoDatabase*/
/*EXEC sp_renamedb New_DemoDatabase,DemoDatabase_2*/

/*DROP DATABASE DemoDatabase - by using this command we can drop data or table or file or database. */

/*ALTER DATABASE DemoDatabase_2 MODIFY NAME=New_DemoDatabase
EXEC sp_renamedb New_DemoDatabase, DemoDatabase*/

/* By using this we can change name*/

/*EXEC sp_renamedb DemoDatabase,DemoDatabase_2*/
EXEC sp_renamedb DemoDatabase_2,DemoDatabase

