import sqlite3

class DB_Manager:
    def __init__(self, database):
        self.database = database
        
    def create_tables(self):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS courses
                            (course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                             course_name TEXT NOT NULL)''')
            
            conn.execute('''CREATE TABLE IF NOT EXISTS raspisanie
                            (group_id INTEGER PRIMARY KEY AUTOINCREMENT,
                             course_id INTEGER,
                             group_name TEXT NOT NULL,
                             time TEXT NOT NULL,
                             day TEXT NOT NULL,
                             FOREIGN KEY(course_id) REFERENCES courses(course_id))''')

    def add_course(self, course_name):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('''INSERT INTO courses (course_name) 
                            VALUES (?)''', (course_name,))
    
    def add_raspisanie(self, course_id, group_name, time, day):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('''INSERT INTO raspisanie (course_id, group_name, time, day) 
                            VALUES (?, ?, ?, ?)''', (course_id, group_name, time, day))
        conn.close()

    def get_schedule(self, course_name):
        conn = sqlite3.connect(self.database)
        cursor = conn.cursor()
        cursor.execute('''SELECT group_name, time, day FROM raspisanie
                            JOIN courses ON raspisanie.course_id = courses.course_id
                            WHERE courses.course_name = ?''', (course_name,))
        schedule = cursor.fetchall()
        conn.close()
        return schedule
    
    def get_all_school_schedule(self):
        conn = sqlite3.connect(self.database)
        cursor = conn.cursor()
        cursor.execute('''SELECT courses.course_name, raspisanie.group_name, raspisanie.time, raspisanie.day 
                          FROM raspisanie
                          JOIN courses ON raspisanie.course_id = courses.course_id''')
        all_schedule = cursor.fetchall()
        conn.close()
        return all_schedule
    
    def get_today_schedule(self, day):
        conn = sqlite3.connect(self.database)
        cursor = conn.cursor()
        cursor.execute('''SELECT courses.course_name, raspisanie.group_name, raspisanie.time 
                          FROM raspisanie
                          JOIN courses ON raspisanie.course_id = courses.course_id
                          WHERE raspisanie.day = ?''', (day,))
        today_schedule = cursor.fetchall()
        conn.close()
        return today_schedule

manager = DB_Manager('raspisanie.db')
manager.create_tables()