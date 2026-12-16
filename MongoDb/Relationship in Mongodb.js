use user_db

db.createCollection("users")
//show dbs 
show collections

db.users.insertOne({"Name":"Bablu","Add":"Mumbai, India", "Pin Code":400005, "Mobile":"+91620XXX622"})
db.users.find()

db.createCollection("orders")
show collections

db.orders.insertOne({"_id":"order1","user_id":"Bablu","Order":"Laptop","Price":"64000","Order_Date":"2025-04-24"})
// we refered by name.
db.orders.find()

db.users.insertOne({"Name":"Dhananjay","Add":"Bihar, India", "Pin Code":853202, "Mobile":"+917070XXX227"})
db.orders.insertOne({"_id":"Order2","user_id":"Dhananjay","Order":"Mobile","Price":"40000","Order_Date":"2024-04-24"})
// connected by name.

///////////////////////////////////////////////////////////////////////////////////
// Relationship in Mongodb.
// Embedded document or list of document.
// Mongodb store maximum 16 Mb data or 
// maximium nesting level 100 deep only.
// referene 3 type of referene
// 1) one to one
// 2) one to many
// 3) many to many.

db.users.findOne()


// Join with $lookup
// by using $lookup method we can see referene data.
// common field required for Relationship or referene
db.users.aggregate([
  {
    $lookup:{
      from:"orders",          // which collections have to join.
      localField:"Name",      // which field have to join or common have to join.
      foreignField:"user_id", // in foreign document which field is common.
      as:"orders"             // enter new field name.
    }
  }
  
  ])
// now successsfully we can see referene document.

db.users.aggregate([
  {
    $lookup:{
      from:"orders",
      localField:"Name",
      foreignField:"user_id",
      as:"order details"
    }
  }
  ])



