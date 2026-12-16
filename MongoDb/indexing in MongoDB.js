// Index 
// Type of indexes:
// 1) single field index
// 2) Compound index :- involves mulitipule field.
// 3) unique index :- no dupilcation in indexing filed
// 4) ttl index :- Automatically removed index after a cerain  time period.
// ttl :- time to live


use car_db

show dbs


// index///
// when we are working with large amount of data the use it.(when we have bilion of data then we use index )

db.cars.insertMany(
  [{"maker":"Hyundai","model":"Creta","fuel_type":"Diesel","transmission":"Manual","engine":{"type":"Naturally Aspirated","cc":1493,"torque":"250 Nm"},"features":["Sunroof","Leather Seats","Wireless Charging","Ventilated Seats","Bluetooth"],"sunroof":true,"airbags":6,"price":1500000,"owners":[{"name":"Raju","purchase_date":"2021-03-15","location":"Mumbai"},{"name":"Shyam","purchase_date":"2023-01-10","location":"Delhi"}],"service_history":[{"date":"2022-04-10","service_type":"Oil Change","cost":5000},{"date":"2023-07-18","service_type":"Brake Replacement","cost":12000}]},
  
  {"maker":"Maruti Suzuki","model":"Baleno","fuel_type":"Petrol","transmission":"Automatic","engine":{"type":"Naturally Aspirated","cc":1197,"torque":"113 Nm"},"features":["Projector Headlamps","Apple CarPlay","ABS"],"sunroof":false,"airbags":2,"price":800000,"owners":[{"name":"Baburao","purchase_date":"2020-08-22","location":"Pune"}],"service_history":[{"date":"2021-05-12","service_type":"Tire Rotation","cost":2000},{"date":"2022-11-05","service_type":"Battery Replacement","cost":7000}]},

  {"maker":"Mahindra","model":"XUV500","fuel_type":"Diesel","transmission":"Manual","engine":{"type":"Turbocharged","cc":2179,"torque":"360 Nm"},"features":["All-Wheel Drive","Navigation System","Cruise Control"],"sunroof":true,"airbags":6,"price":1800000,"owners":[{"name":"Raju","purchase_date":"2019-11-30","location":"Bangalore"},
  {"name":"Shyam","purchase_date":"2022-02-15","location":"Hyderabad"}],"service_history":[{"date":"2021-02-25","service_type":"Transmission Repair","cost":35000},{"date":"2023-03-10","service_type":"Tire Replacement","cost":15000}]},
  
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


// just this is sorting data like a dictionary.
// Apple, cat, dog, banana.
// in dictionary Apple, banana, cat, Dog etc.

// where have to create index or  in which field have to create index.
// we apply on that field we have to create index on that particular that field.

//let create.
db.cars.createIndex(
  {
    maker:1 // create index on which field
    // we can also apply on multiple filed.
    
  }
  )
  
  db.cars.createIndex({
    model:1, // during drop we will use model_1
    maker:1 // in index it will change into maker_1.
  })
  
  
  // lets check index is in which filed.
  db.cars.getIndexes()
  // it is returning indexing.
  
  
  // lets delete or drop index.
  db.cars.dropIndex("model_1")
  db.cars.dropIndex("maker_1")
  // like this we can drop index.
  
  
  
  db.cars.find()
  db.cars.find({maker:"Tata"})
  db.cars.find({maker:"Hyundai"}).explain("executionStats") 
  // explain:- it will return how much time take to excecution.
  
  
  db.cars.createIndex({maker:1})
  db.cars.dropIndex("maker_1")
  
  
  db.cars.createIndex({maker:1})
  db.cars.find({model:"Creta"}).explain("executionStats")
  // we have less Number of data so we very likey find out difference. but when we will  work with large dataset. we will get real difference.
  
  
  