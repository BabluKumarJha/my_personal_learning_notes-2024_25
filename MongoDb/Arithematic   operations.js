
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
  
  {"maker":"Honda","model":"Amaze","fuel_type":"Diesel","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1498,"torque":"200 Nm"},"features":["Keyless Entry","Auto AC","Rear Parking Camera","Cruise Control"],"sunroof":false,"airbags":4,"price":1000000,"owners":[{"name":"Anil","purchase_date":"2020-11-25","location":"Kolkata"}],"service_history":[{"date":"2021-12-10","service_type":"Oil Change","cost":4500},{"date":"2022-08-15","service_type":"Tire Rotation","cost":2500}]},
  {"maker":"Tata","model":"Nexon EV","fuel_type":"Electric","transmission":"Automatic","engine":{"type":"Electric Motor","battery_capacity":"30.2 kWh","torque":"245 Nm"},"features":["Touchscreen Infotainment","Wireless Charging","Connected Car Tech","Sunroof"],"sunroof":true,"airbags":6,"price":1400000,"owners":[{"name":"Vikas","purchase_date":"2021-05-20","location":"Bangalore"}],"service_history":[{"date":"2022-06-10","service_type":"Battery Check","cost":0},{"date":"2023-03-15","service_type":"Tire Rotation","cost":3000}]},
  {"maker":"Hyundai","model":"Kona Electric","fuel_type":"Electric","transmission":"Automatic","engine":{"type":"Electric Motor","battery_capacity":"39.2 kWh","torque":"395 Nm"},"features":["Wireless Charging","Ventilated Seats","Sunroof","Auto AC"],"sunroof":true,"airbags":6,"price":2300000,"owners":[{"name":"Sneha","purchase_date":"2022-01-15","location":"Mumbai"}],"service_history":[{"date":"2022-09-10","service_type":"Battery Check","cost":0},{"date":"2023-06-05","service_type":"Brake Replacement","cost":8000}]},
  
  {"maker":"Maruti Suzuki","model":"WagonR","fuel_type":"CNG","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":998,"torque":"90 Nm"},"features":["Manual AC","ABS","Power Windows"],"sunroof":false,"airbags":2,"price":600000,"owners":[{"name":"Rahul","purchase_date":"2019-07-22","location":"Delhi"}],"service_history":[{"date":"2020-11-10","service_type":"CNG Kit Checkup","cost":2000},{"date":"2021-08-15","service_type":"Tire Rotation","cost":1500}]},
  
  {"maker":"Honda","model":"Amaze","fuel_type":"CNG","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1199,"torque":"110 Nm"},"features":["Keyless Entry","Auto AC","Rear Parking Camera","Cruise Control"],"sunroof":false,"airbags":4,"price":800000,"owners":[{"name":"Sanjay","purchase_date":"2021-03-18","location":"Pune"}],"service_history":[{"date":"2021-09-10","service_type":"CNG Kit Checkup","cost":2500},{"date":"2022-05-15","service_type":"Oil Change","cost":3500}]}]

)

show collections

//////////////////////////
// $add, $subract, $divide, $multiply, $round, $abs, $ceil
///////////////////////////////////


// $add
db.cars.aggregate([
  {$project:{
    sum:{$add:[1,2,3,4,5]}
    // we can use list and insert integer value for sum.
    // because it perform additon.
    // it will add an extra field sum and print sum of these number.
  }}
])


// print all the cars model and price with hike of 55000.
db.cars.aggregate([
  {$project:{
    _id:0,
    model:1,
    new_price:{$sum:["$price",55000]}
    // it will add 55000 in current price of all cars.
  }}
])


// $addFields or set.
// set comes in newer version. before it and currently also we use $addFields.
// add new fields.
// performs divison.

db.cars.aggregate([
  {$project:{
    _id:0,
    marker:1,
    model:1,
    price:1}},
    
    {
      $addFields:{
        price_in_lakh:{
          $divide:[
            "$price",100000
        // here i divide it from 1 lakh.
        ]
        
      }
    }
  }  
])

// lets devide price from 90000.
db.cars.aggregate([
  {$project:{
    _id:0,
    marker:1,
    model:1,
    price:1}},
    
    {
      $addFields:{
        price_in_lakh:{
          $divide:[
            "$price",90000
        // here i divide it from 90 thousands.
        ]
        
      }
    }
  }  
])


// $round :- round our value.

db.cars.aggregate([
  {$project:{
    _id:0,
    marker:1,
    model:1,
    price:1}},
    
    {
      $addFields:{
        price_in_lakh:{
          $round:{$divide:["$price",90000]}
        // here i divide it from 90 thousands.
        // and then round our value. but it return without decimal place.
      
      }
    }
  }  
])

// round with 2 decimal place
db.cars.aggregate([
  {$project:{
    _id:0,
    maker:1,
    model:1,
    price:1}
  },
  {$addFields:{price_in_lakh:{$round:[{$divide:["$price",90000]},2]
  
    // it returned 2 decimal place.
  }}}
])

// lets return 4 value after decimal point.
db.cars.aggregate([
  {$project:{
    _id:0,
    maker:1,
    model:1,
    price:1}
  },
  
  {$addFields:{
    new_price_in_lakh:{$round:[{$divide:["$price",90000]},3]
    }}
  }
])

db.cars.aggregate([
  {$project:{
    _id:0,
    maker:1,
    model:1,
    price:1}
  },
  
  {$addFields:{
    new_price_in_lakh:{$round:[{$divide:["$price",90000]},4]
    }}
  }
])



// Calcualte the total service cost of Hyundai cars.
db.cars.aggregate([
  {$match:{maker:"Hyundai"}},
  
  {$set:{
    total_service_cost:{
      $sum:"$service_history.cost"}
  }},
  
  {$project:{
    _id:0,
    maker:1,
    model:1,
    total_service_cost:1
  }}
])


