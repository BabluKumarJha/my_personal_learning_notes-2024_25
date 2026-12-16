//////////////////// Transaction//////////////////////////////

// Transaction is a set of operations that are excuted as a single, atomic unit.

// like bank Transaction if Transaction failed then deducted amount will return in to the same account.
// and if Transaction will complete then everything good.

// roll back if operations in all cases not complete. 

// Transaction are designed as ACID property.
// A:- Atomicity
// C:- Consistency

// I:- Isolation :- Transaction will independently. Not affect other Transaction.
// suppose we withdraw cash from ATM and at the same we send money to friend. 
// money is coming from atm and we are sending from net binking both will work independently.


// D:- Durability:- Gurantees that once a Transaction is committed. it will store permanently into hard disk.


use bank_db
db.createCollection("cust")

db.cust.insertMany([{_id:1, name:"Raju", bal:500},{_id:2, name:"Niraj", bal:0}])
db.cust.find()

db.cust.aggregate({$project:{_id:0,name:1}})

db.cust.insertOne({_id:0, name:"Rahul", bal:200})
db.cust.find()


db.cust.aggregate({$project:{_id:0,name:1, totalamount:{$sum:"$bal"}}})

db.cust.createIndex("name")
db.cust.getIndexes()



db.cust.updateOne({_id:1},{$inc:{bal:-100}})
db.cust.find()
// here we are using increment operator. this is fine this will update this selected one.
// there is no issue, but it does not add in other user account.
// We can not roll back it, if server will close.
// this is independent operation this is not connected to others. if payment failed still not issues on others.

db.cust.updateOne({_id:1},{$inc:{bal:100}})
db.cust.find()


// lets start session, this session will remember all Transaction during this session.
const session = db.getMongo().startSession()
session.startTransaction()
var custCollection = session.getDatabase("bank_db").cust

custCollection.updateOne({_id:1},{$inc:{bal:-100})
session.abortTransaction()
// abortTransaction means failed Transaction due to server off or others.
// it will roll back money into same account.
session.endSession()

db.cust.find()




// lets start new session
session.startTransaction()
var custCollection = session.getDatabase("bank_db").cust;
custCollection.updateOne({_id:1},{$inc:{bal:-100}})
// and send this 100 rupees into _id 2.
custCollection.updateOne({_id:2},{$inc:{bal:100}})
session.commitTransaction()
session.endSession()
