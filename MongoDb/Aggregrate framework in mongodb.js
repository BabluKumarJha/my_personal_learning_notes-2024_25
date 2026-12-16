
// lets create new database
use car_db

show dbs

// lets create new collection. 
db.createCollection("cars")

show collections



//////////////////////////////////////////////\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
// Aggregate Framework\\\\\\\\\\\\\\\\\\\\\\\//////////////////////////////////////////////////////////
///////////////////////////////////////////////////////////////////////////////////////////////////////
// Aggregationn is a powerful Framework for complex operation\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
// like filtering, gruping, sorting, reshaping and summarizing data in a flexible way via pipeline.////
///////////////////////////////////////////////////////////////////////////////////////////////////////
// it work in mulitple stages.
// most commonly used stages in mongodb Aggregation.
// $match
// $group
// $project
// $sort
// $limit
// $unwind
// $lookup
// $addFields
// $count
// $skip


// lets insert more data for using Aggregate fundtions.

db.cars.insertMany(
  [{"maker":"Hyundai","model":"Creta","fuel_type":"Diesel","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1493,"torque":"250 Nm"},"features":["Sunroof","Leather Seats","Wireless Charging","Ventilated Seats","Bluetooth"],"sunroof":true,"airbags":6,"price":1500000,"owners":[{"name":"Raju","purchase_date":"2021-03-15","location":"Mumbai"},{"name":"Shyam","purchase_date":"2023-01-10","location":"Delhi"}],"service_history":[{"date":"2022-04-10","service_type":"Oil Change","cost":5000},{"date":"2023-07-18","service_type":"Brake Replacement","cost":12000}]},
  
  {"maker":"Maruti Suzuki","model":"Baleno","fuel_type":"Petrol","transmission":"Automatic","engine":{"type":"Naturally Aspirated","cc":1197,"torque":"113 Nm"},"features":["Projector Headlamps","Apple CarPlay","ABS"],"sunroof":false,"airbags":2,"price":800000,"owners":[{"name":"Baburao","purchase_date":"2020-08-22","location":"Pune"}],"service_history":[{"date":"2021-05-12","service_type":"Tire Rotation","cost":2000},{"date":"2022-11-05","service_type":"Battery Replacement","cost":7000}]},

  {"maker":"Mahindra","model":"XUV500","fuel_type":"Diesel","transmission":"Manual","engine":{"type":"Turbocharged","cc":2179,"torque":"360 Nm"},"features":["All-Wheel Drive","Navigation System","Cruise Control"],"sunroof":true,"airbags":6,"price":1800000,"owners":[{"name":"Raju","purchase_date":"2019-11-30","location":"Bangalore"},{"name":"Shyam","purchase_date":"2022-02-15","location":"Hyderabad"}],"service_history":[{"date":"2021-02-25","service_type":"Transmission Repair","cost":35000},{"date":"2023-03-10","service_type":"Tire Replacement","cost":15000}]},
  
  {"maker":"Honda","model":"City","fuel_type":"Petrol","transmission":"Automatic","engine":{"type":"Naturally Aspirated","cc":1498,"torque":"145 Nm"},"features":["Keyless Entry","Auto AC","Multi-angle Rearview Camera"],"sunroof":false,"airbags":4,"price":1200000,"owners":[{"name":"Baburao","purchase_date":"2020-05-20","location":"Chennai"}],"service_history":[{"date":"2021-08-10","service_type":"Oil Change","cost":5000},{"date":"2022-10-25","service_type":"Brake Replacement","cost":10000}]},
  
  {"maker":"Tata","model":"Nexon","fuel_type":"Petrol","transmission":"Automatic","engine":{"type":"Turbocharged","cc":1199,"torque":"170 Nm"},"features":["Touchscreen","Reverse Camera","Bluetooth Connectivity"],"sunroof":false,"airbags":2,"price":1100000,"owners":[{"name":"Raju","purchase_date":"2021-12-05","location":"Kolkata"}],"service_history":[{"date":"2022-12-01","service_type":"Oil Change","cost":6000},{"date":"2023-06-15","service_type":"Tire Rotation","cost":3000}]},
  
  {"maker":"Hyundai","model":"Venue","fuel_type":"Petrol","transmission":"Automatic","engine":{"type":"Turbocharged","cc":998,"torque":"172 Nm"},"features":["Sunroof","Touchscreen Infotainment","Keyless Entry","Rear Camera","Cruise Control"],"sunroof":true,"airbags":4,"price":1200000,"owners":[{"name":"Amit","purchase_date":"2020-05-20","location":"Bangalore"},{"name":"Priya","purchase_date":"2022-11-05","location":"Chennai"}],"service_history":[{"date":"2021-07-15","service_type":"Oil Change","cost":4000},{"date":"2023-03-22","service_type":"Tire Replacement","cost":8000}]},
  
  {"maker":"Hyundai","model":"i20","fuel_type":"Petrol","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1197,"torque":"114 Nm"},"features":["Apple CarPlay","ABS","Projector Headlamps","Wireless Charging"],"sunroof":false,"airbags":2,"price":900000,"owners":[{"name":"Rohit","purchase_date":"2021-06-15","location":"Delhi"}],"service_history":[{"date":"2022-09-10","service_type":"Battery Replacement","cost":7000},{"date":"2023-05-25","service_type":"Tire Rotation","cost":2500}]},

  {"maker":"Maruti Suzuki","model":"Swift","fuel_type":"Petrol","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1198,"torque":"113 Nm"},"features":["Touchscreen Infotainment","ABS","Keyless Entry","Rear Parking Sensors"],"sunroof":false,"airbags":2,"price":750000,"owners":[{"name":"Vijay","purchase_date":"2019-03-20","location":"Hyderabad"}],"service_history":[{"date":"2020-05-18","service_type":"Oil Change","cost":3000},{"date":"2022-08-10","service_type":"Brake Replacement","cost":5000}]},
  
  {"maker":"Tata","model":"Harrier","fuel_type":"Diesel","transmission":"Automatic","engine":{"type":"Turbocharged","cc":1956,"torque":"350 Nm"},"features":["Panoramic Sunroof","Leather Upholstery","Terrain Response System","Auto-Dimming IRVM"],"sunroof":true,"airbags":6,"price":2000000,"owners":[{"name":"Deepak","purchase_date":"2022-01-10","location":"Mumbai"}],"service_history": [{"date":"2022-10-15","service_type":"Transmission Repair","cost":45000},{"date":"2023-04-20","service_type":"Brake Replacement","cost":15000}]},
  
  {"maker":"Honda","model":"Amaze","fuel_type":"Diesel","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1498,"torque":"200 Nm"},"features":["Keyless Entry","Auto AC","Rear Parking Camera","Cruise Control"],"sunroof":false,"airbags":4,"price":1000000,"owners":[{"name":"Anil","purchase_date":"2020-11-25","location":"Kolkata"}],"service_history":[{"date":"2021-12-10","service_type":"Oil Change","cost":4500},{"date":"2022-08-15","service_type":"Tire Rotation","cost":2500}]},{"maker":"Tata","model":"Nexon EV","fuel_type":"Electric","transmission":"Automatic","engine":{"type":"Electric Motor","battery_capacity":"30.2 kWh","torque":"245 Nm"},"features":["Touchscreen Infotainment","Wireless Charging","Connected Car Tech","Sunroof"],"sunroof":true,"airbags":6,"price":1400000,"owners":
  
  [{"name":"Vikas","purchase_date":"2021-05-20","location":"Bangalore"}],"service_history":[{"date":"2022-06-10","service_type":"Battery Check","cost":0},{"date":"2023-03-15","service_type":"Tire Rotation","cost":3000}]},{"maker":"Hyundai","model":"Kona Electric","fuel_type":"Electric","transmission":"Automatic","engine":{"type":"Electric Motor","battery_capacity":"39.2 kWh","torque":"395 Nm"},"features":["Wireless Charging","Ventilated Seats","Sunroof","Auto AC"],"sunroof":true,"airbags":6,"price":2300000,"owners":[{"name":"Sneha","purchase_date":"2022-01-15","location":"Mumbai"}],"service_history":[{"date":"2022-09-10","service_type":"Battery Check","cost":0},{"date":"2023-06-05","service_type":"Brake Replacement","cost":8000}]},
  
  {"maker":"Maruti Suzuki","model":"WagonR","fuel_type":"CNG","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":998,"torque":"90 Nm"},"features":["Manual AC","ABS","Power Windows"],"sunroof":false,"airbags":2,"price":600000,"owners":[{"name":"Rahul","purchase_date":"2019-07-22","location":"Delhi"}],"service_history":[{"date":"2020-11-10","service_type":"CNG Kit Checkup","cost":2000},{"date":"2021-08-15","service_type":"Tire Rotation","cost":1500}]},
  
  {"maker":"Honda","model":"Amaze","fuel_type":"CNG","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1199,"torque":"110 Nm"},"features":["Keyless Entry","Auto AC","Rear Parking Camera","Cruise Control"],"sunroof":false,"airbags":4,"price":800000,"owners":[{"name":"Sanjay","purchase_date":"2021-03-18","location":"Pune"}],"service_history":[{"date":"2021-09-10","service_type":"CNG Kit Checkup","cost":2500},{"date":"2022-05-15","service_type":"Oil Change","cost":3500}]}]

)
// this is not proper readable format data we will format it latter.
// Grouping// $group/////////////////////////

// print the all car brand or maker name.
db.cars.aggregate([
  {$group:{_id:"$maker"}}
  ]
)

// we can also perform multiple function.
// lets count total car of all brand.
// we give a field name total_cars.
// it count all brand how much time repeat or simple we use in excel count function.
// $sum:1 means document 1. it will count each document brand name.
db.cars.aggregate({
  $group:{_id:"$maker",
  Total_Cars:{$sum:1}}
})

// lets find out averge price
db.cars.aggregate(
  {$group:{
    _id:"$maker",
    Average_price: {$avg:"$price"}
  }
    
  }
  
)

// find how much petrol and diesel cars.
db.cars.aggregate(
  {$group:{
    _id:"$fuel_type",
  Total_cars:{$sum:1}}
  }
)  
  
db.cars.aggregate(
  {$group:{
    _id:"$model"}
  }
  
)

// lets count car model and average price.
db.cars.aggregate(
  {$group:{
    _id:"$model",
    Total_car_per_model:{$sum:1},
    
    average_car_price:{$avg:"$price"}
  }}
)
  
// match function.
// lets find out all tata cars.
db.cars.aggregate(
  {$match:{
    maker:"tata",
    "engine.cc":{$gt:1200}
  }
  }
)

// find out Hyundai cars more than 1200 cc engine.
db.cars.aggregate(
  {$match:{
    maker:"Hyundai",
    "engine.cc":{$gt:1200}
  }}
) 


// print total number of Hyundai cars.
db.cars.aggregate(
  {$match:{
    maker:"Hyundai"
  }},
  {$count:"Total_cars"
  }  
  
)

// find out Hyundai car fuel_type.
db.cars.aggregate([
  {$match:{
    maker:"Hyundai"}},
    {$group:{
      _id:"$fuel_type"
    }
      
  }
])  
  
//  lets check Hyundai cars and group on the basis of fuel type.
db.cars.aggregate([
  {$match:{
    maker:"Hyundai"
  }},
  {$group:{
    _id:"$fuel_type",
    Total_cars: {$sum:1}}
  }
  
// lets match Hyundai cars and find group on the basis of fuel and check average price
])
db.cars.aggregate([
  {$match:{
    maker:"Hyundai"
  }},
  {$group:{
    _id:"$fuel_type",
    Total_cars: {$sum:1},
avg_car_price:{$avg:"$price"}

  }}
  
])


// we have to see Hyundai car with specific detail.


db.cars.aggregate([
  {$match:{
    maker:"Hyundai"
  }},
  {$project:{
    _id:0,
    // _id:0 means we don't want to see id.
    maker:1,
    model:1,
    fuel_type:1}},
    {$sort:{model:1}
  }
])

// reverse order.
db.cars.aggregate([
  {$match:{
    maker:"Hyundai"
  }},
  {$project:{
    _id:0,
    // _id:0 means we don't want to see id.
    maker:1,
    model:1,
    fuel_type:1}},
    {$sort:{model:-1}
  }
])


// lets perform sum  on the basis of maker.
// $sortByCount
db.cars.aggregate(
  {$sortByCount:"$maker"
  }  
)


db.cars.findOne()


// if we have multiple owners or car seperate it. and make each single document on the basis of owner.
//$unwind
// work with seperate owner.
db.cars.aggregate([
  {$unwind:"$owners" } 
])



