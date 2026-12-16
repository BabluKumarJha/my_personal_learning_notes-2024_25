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


// lets find or check data.
// if you have to see one value you can use findONe.
// we can also use limit for see  limited data.

db.cars.find()

// we can also see specific data.
// like model wise etc.

db.cars.find({model:1})
// we can also use this.
db.cars.find({},{model:1})

// lets see we don't need id.
// it that case use underscore(_id:0).
// if any data we no need we will use:0.
db.cars.find({},{model:1, _id:0})
// here we skipped id.

//lets find model with brand (maker)
db.cars.find({model:1},{_id:0},{fuel_type:"Petrol"}
db.cars.find({_id:0, fuel_type:"Petrol"})



// lets access list value.
db.cars.find({"engine.type":"Turbocharged"})

// Update
//update one (updateOne)
db.cars.updateOne(
  {model:"Nexon"},
  {$set:{color:"Red"}}
)
db.cars.findOne({model:"Nexon"})

// lets insert new value in list of document or in document
// means $push new value.
db.cars.updateOne(
  {model:"Nexon"},
  {$push:{features:"Heated Seats"}}
  )

// added Heated Seats in features
db.cars.findOne({model:"Nexon"})



// remove any value or field.
// use pull ($pull)
db.cars.updateOne(
  {model:"Nexon"},
  {$pull:{features:"Heated Seats"}}
  )

// now lets check that document.
db.cars.findOne({model:"Nexon"})
// its removed successfully.



/////////////////////////////////
// lets use updateMany


db.cars.updateMany(
 {fuel_type:"Diesel"}
 {$set:{alloys:"yes"}
  )

db.cars.findMany({fuel_type:"Diesel"})

db.cars.updateOne(
 {model:"Creta"},
 {$set:{"engine.torque":'270nm'}
)
  
// torque updated 250 nm to 270nm.
// lets check
db.cars.findOne({model:"Creta"})


// lets add mulitple features.
db.cars.updateOne(
  {model:"Nexon"},
 {$push:{features:{$each:["Wireless Charging","Voice control"]}}
  
})

db.cars.findOne({model:"Nexon"})

//////////////////////////////
// lets remove field from document.
db.cars.updateOne(
  {model:"Nexon"},
  {$unset:{color:""}}
  )

db.cars.findOne({model:"Nexon"})
// successfully removed color field from document.

// lets update in all documents.
// without any filter.
db.cars.updateMany({},
{$set:{color:"Blue"}}
)

db.cars.find()
// all updated.


//////////////////////////////////////////
//upsert :- if criteria not match it insert new document.
// if exist update and not exist then insert.
db.cars.updateMany(
  {model:"venue",
  {$set:{Maker:"Hyundai"}},
  {uspert:true}
  )

db.cars.find()



////////////////////////////////////
// delete using fileter

db.cars.deleteOne({fuel_type:"Petrol"})

db.cars.find()

// lets use deleteMany
db.cars.deleteMany({fuel_type:"Petrol"})

db.cars.find()
// we have only Diesel cars. Petrol deleted.

// delete all Diesel cars.
db.cars.deleteMany(
  {fuel_type:"Diesel"}
  )
  
db.cars.find()



