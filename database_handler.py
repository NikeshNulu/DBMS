import mysql.connector

class DatabaseHandler:
    def __init__(self):
        self.con = mysql.connector.connect(
            host="localhost",
            user="root",          
            password="123456",    
            database="student_db"
        )
        self.cur = self.con.cursor()

    def view_students(self):
        self.cur.execute("SELECT * FROM students")
        return self.cur.fetchall()

    def add_student(self, roll_no, name, dept, age, percentage):
        sql = "INSERT INTO students (roll_no, student_name, department, age, percentage) VALUES (%s, %s, %s, %s, %s)"
        values = (roll_no, name, dept, age, percentage)
        self.cur.execute(sql, values)
        self.con.commit()
        print("Student added successfully!")

    def search_student(self, roll_no):
        sql = "SELECT * FROM students WHERE roll_no=%s"
        self.cur.execute(sql, (roll_no,))
        return self.cur.fetchone()

    def update_student(self, roll_no, name, dept, age, percentage):
        sql = "UPDATE students SET student_name=%s, department=%s, age=%s, percentage=%s WHERE roll_no=%s"
        values = (name, dept, age, percentage, roll_no)
        self.cur.execute(sql, values)
        self.con.commit()
        print("Student updated successfully!")

    def delete_student(self, roll_no):
        sql = "DELETE FROM students WHERE roll_no=%s"
        self.cur.execute(sql, (roll_no,))
        self.con.commit()
        print("Student deleted successfully!")
