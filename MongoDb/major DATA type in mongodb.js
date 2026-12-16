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


// Data Types

// ObjectId   "_id" : ObjectId("6804f4557b128a7487b8d5c0")
//String      "Bablu"
// Integer    30
// Double     float value (20.4)
// Boolean    ture/false
// Array (list[] in python.) ["Ramesh","Shyam","Radha"]
// Object/Embedded document. nested document type: address:{village: "Jale", post: "Jale", dist: "Darbhanga, pincode:84730}

//(Date) createdAt: ISODate("2025-04-20T18:58:10:00Z"),
//(null) middlenName:null,

// ts: timestamp(1638306018, 1)
// Decimal128: salary: Decimal128(12345.67")

show collections

db.cars.insertOne({date:new Date()})

db.cars.find()

db.cars.insertOne({TS:new Timestamp()})
db.cars.find()

