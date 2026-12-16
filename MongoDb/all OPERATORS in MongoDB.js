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

///////////////////////////////////
// Comparision operator.
//$ep, $lt, $gt, $lte, $gte, $ne
// equa to, less than, greater than, less than equal to, greater then equal to, not equal to.

// example {salary:{$eq:14000}}

db.cars.findOne()

// lets use Comparision operator.
db.cars.find({"engine.cc":{$gt:1400}})

db.cars.find({"engine.cc":{$gt:1850},_id:0})


// for multiple values.
// $in, $nin
// in, not in.

db.cars.find({"engine.cc":{$in:[1400, 2179]}})

db.cars.find({"engine.cc":{$nin:[1400, 2179]}})




// Logical operator.
// $or, $and, $nor

// $and both condition should be true.
db.cars.findOne()
db.cars.find({
  $and:[
    {"fuel_type":"Diesel"},
    {"engine.type":"Turbocharged"},
    {"sunroof":true}
    ]
  }
)

// $or anyone condintion should be true.
db.cars.find({
  $or:[
    {"fuel_type":"Diesel"},
    {"engine.type":"Turbocharged"}
    ]
  }
)


// $non not work line $nin. both codintion should be false. just opposite to $and.
db.cars.find({
  $nor:[
    {"fuel_type":"Diesel"},
    {"engine.type":"Turbocharged"}
    ]
  }
)

// Element operator
// $esists, $type

// lets find out fuel_type field present or not. if present then print otherwise leave.
db.cars.find({fuel_type:{$exists:true}})
// but in current case in all collections fuel_type present.


db.cars.updateOne(
  {model:"Nexon"},
  {$set:{color:"Red"}}
)

db.cars.findOne({model:"Nexon"})
db.cars.find({color:{$exists:true}})
db.cars.findOne()

// on the basis of datatype.
// $type
// some times check null value.
// lets check any model contain integer data.
db.cars.find(
  {model:{$type:"int"}}
)
// no any model contain integer datatype.

// lets check how many model contain string data type.
db.cars.find({model:{$type:"string"}})
// all model name contain string data type.


/////////////////////////////////////////
// Array operator
// $size
// $all

// lets print all the cars which contain or which have 4 features.
db.cars.find({features:{$size:4}})
// so, currently we have no cars who contain 4 features.

// lets print all the cars which contain or which have 3 features.
db.cars.find({features:{$size:3}})


// in all we can use single or multiple values.
// lets check how contain Bluetooth.
db.cars.find({features:{$all:['Bluetooth']}})

// lets check how contain Bluetooth. and given features.
db.cars.find({features:{$all:['Bluetooth','sunroof','ABS']}})







