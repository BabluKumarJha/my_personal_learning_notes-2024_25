use user_db


// Schema Validation
// it use json Schema.
// like we are defining data type in pathon or sql.

// lets create
db.createCollection("user",{
  validator:{
    $jsonSchema:{     //we are using json schema.
      bsonType:"object",
      required: ["name","phone"], // these value are required.
      properties:{ // under properties we have to use which field we want. and also can define their data type.
        name:{
          bsonType: "string",
          description:"Name should be string"
        }, // we can also define many more field.
        phone:{
          bsonType:"int",
          description: "phone number should in integer data type."
        }
      }
    }
  }
})

// now lets check.
// we field wrong data so this will through error.
// because we have to check error.
//db.user.insertOne({name:123, phone:"Bablu"})//

// wow!, i got error that i was expecting.


// now let's enter right data type.
db.user.insert({name:"Bablu",phone:1234})
db.user.find()
// now succufully inserted with right data type.



////////////////////////////////////////
// strict and moderate
// strict: - strictly follow schema Validation. if required data type and field is not filled it will not insert document in collection.
// moderate:- it works on new document and modified in existing document.


// error: - it through error without inserting.
// warn:- it will insert with warning.
// lets create

db.createCollection("user1",{
  validator:{
    $jsonSchema:{     //we are using json schema.
      bsonType:"object",
      required: ["name","phone"], // these value are required.
      properties:{ // under properties we have to use which field we want. and also can define their data type.
        name:{
          bsonType: "string",
          description:"Name should be string"
        }, // we can also define many more field.
        phone:{
          bsonType:"int",
          description: "phone number should in integer data type."
        }
      }
    }
  },
  validationLevel: "moderate",
  validationAction: "warn"
})



/// lets suppose we have already creaeted collection then how can we add validation.
db.createCollection("user2")

// lets see.
db.runCommand({
  collMod:"user2", // after this all same.
  // collMOd :- collection Mode.
  validator:{
    $jsonSchema:{     //we are using json schema.
      bsonType:"object",
      required: ["name","phone"], // these value are required.
      properties:{ // under properties we have to use which field we want. and also can define their data type.
        name:{
          bsonType: "string",
          description:"Name should be string"
        }, // we can also define many more field.
        phone:{
          bsonType:"int",
          description: "phone number should in integer data type."
        }
      }
    }
  },
  validationLevel: "moderate",
  validationAction: "warn"
})