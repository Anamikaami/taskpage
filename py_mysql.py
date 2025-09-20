# mysql-connector
import mysql.connector 
conn=mysql.connector.connect(host="localhost",user="root",password="",database="demo1")
print(conn)
print("connection created")
cur=conn.cursor()

conn.close()
# cur.execute("show databases")
# for i in cur:
#     print(i)

# print(cur.fetchall())
# print(cur.fetchone())
# print(cur.fetchmany(3))

# cur.execute("create database demo1")

# cur.execute("create table students(id int,name varchar(20),place varchar(20))")
# # print("table created")

# cur.execute("show tables")
# print(cur.fetchall())

# cur.execute("insert into students values(1,'abc','calicut'),(2,'xyz','kochi')")
# conn.commit()
# print("data inserted")

# cur.execute("select * from students")
# print(cur.fetchall())

# values=(3,'qwerty','kochi')
# cur.execute("insert into student values(%s,%s,%s)",values)
# conn.commit()
# print("data inserted")

# values=[(4,'qwerty','kochi'),(5,"asd","calicut")]
# cur.executemany("insert into student values(%s,%s,%s)",values)
# conn.commit()
# print("data inserted")

# cur.execute("update students set name='anu' where id=4")
# conn.commit()
# print("data updated")


# cur.execute("delete from students where id=4")
# conn.commit()
# print("data deleted")

#key-primary key,foreign key,super key,candidate key,alternate key

# normalization
# 1nf