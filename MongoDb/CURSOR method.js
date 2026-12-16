// create databasee
use bank_db

// see all database
show dbs 

// create collection
db.createCollection("employee")

// show all collection we can create many collection under any database 
show collections 

// delete collections
db.employee.drop()

// lets see collections.
show collections


// lets drop database.
// it will delete current working database.
// when we will drop database we will lose all collections and data from that database. 
db.dropDatabase()

// it will show present database.
show dbs

//  CRUD (Create, Read, Update and Delete) operation. 

// lets create new database
use car_db

show dbs

// lets create new collection. 
db.createCollection("Cars")

show collections

// lets insert single data. 
// here we will use insert one. 
db.cars.insertOne({"maker": "Tata",
"model": "Nexon",
"fuel_type": "Petrol",
"transmission": "Automatic",
"engine": {
"type": "Turbocharged",
"cc": 1199,
"torque": "170 Nm"
},
"features": [
"Touchscreen",
"Reverse Camera",
"Bluetooth Connectivity"
],
"sunroof": false,
"airbags": 2
  
}
)

// now insert multiple data in current collection which name is cars
// we can also use any one either insert only or insertMany.
// when we insert many document or anything more than one in mongodb we have to use list and then use task.
// we can also use nesting. 
db.cars.insertMany(
[
  {
"maker": "Hyundai",
"model": "Creta",
"fuel_type": "Diesel",
"transmission": "Manual",
"engine": {
"type": "Naturally Aspirated",
"cc": 1493,
"torque": "250 Nm"
},
"features": [
"Sunroof",
"Leather Seats",
"Wireless Charging",
"Ventilated Seats",
"Bluetooth"
],
"sunroof": true,
"airbags": 6
},
{
"maker": "Maruti Suzuki",
"model": "Baleno",
"fuel_type": "Petrol",
"transmission": "Automatic",
"engine": {
"type": "Naturally Aspirated",
"cc": 1197,
"torque": "113 Nm"
},
"features": [
"Projector Headlamps",
"Apple CarPlay",
"ABS"
],
"sunroof": false,
"airbags": 2
},
{
"maker": "Mahindra",
"model": "XUV500",
"fuel_type": "Diesel",
"transmission": "Manual",
"engine": {
"type": "Turbocharged",
"cc": 2179,
"torque": "360 Nm"
},
"features": [
"All-Wheel Drive",
"Navigation System",
"Cruise Control"
],
"sunroof": true,
"airbags": 6
},
{
"maker": "Honda",
"model": "City",
"fuel_type": "Petrol",
"transmission": "Automatic",
"engine": {
"type": "Naturally Aspirated",
"cc": 1498,
"torque": "145 Nm"
},
"features": [
"Keyless Entry",
"Auto AC",
"Multi-angle Rearview Camera"
],
"sunroof": false,
"airbags": 4},
]
)


// Cursor Method in mongodb.
// count, sort, limit, skip

// lets check how many records we have.
db.cars.find().count()
db.cars.find({fuel_type:"Petrol"}).count()


db.cars.find({},{model:1, _id:0})

// lets apply filter.
db.cars.find({},{model:1,_id:0}).sort({model:1})
// when we apply sort filter they return value in increase order like a to z.
// but we directly apply find they return in insertin order. means which inserted first.



// lets check now on maker value.
db.cars.find({},{maker:1,_id:0})
db.cars.find({},{maker:1,_id:0}).sort({maker:1})

// we want only limited data. like top 3 top 10, etc
// we have to check top 3 company.
db.cars.find({},{maker:1,_id:0}).sort({maker:1}).limit(3)

db.cars.findOne()
// lets skip some thing which we want.
// lets skip 2 data from starting.
db.cars.find().skip(2)





