# this is a simple youtube video manager using python and sqlite3 database
import sqlite3

con = sqlite3.connect('youtube_video.db')

cursor =con.cursor()

cursor.execute(''' 
      CREATE TABLE IF NOT EXISTS videos (
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               time TEXT NOT NULL
               )
''')

con.commit()

def all_video():
    cursor.execute("SELECT * FROM videos")
    for row in cursor.fetchall():
        print(row)


def add_video(name , time):
    cursor.execute("INSERT INTO videos (name ,time ) VALUES (?,?)",(name ,time))
    con.commit()

def update_video(id,new_name,new_time):
    cursor.execute("UPDATE videos SET name=? , time=? WHERE id = ?",(new_name,new_time,id))
    con.commit()
    
def delete_video(id):
    cursor.execute("DELETE FROM videos WHERE id=? ",(id,))
    con.commit()

def main():
    while True:
        print("\n welcome youtube video manager")
        print( "1 All video list")
        print( "2 Add video ")
        print( "3 Update video ")
        print( "4 Delete video ")
        print( "5 EXITE")
        choice =input("\n Enter Your Choice -: ")

        if choice == '1':
            all_video()
        elif choice == '2':
            name = input("Enter Video Name :- ")
            time =input("Enter Video Duratuion :- ")
            add_video(name , time)
        elif choice == '3':
            index =input("Enetr Video ID TO Update:- ")
            new_name = input("Enter Video Name :- ")
            new_time =input("Enter Video Duratuion :- ")
            update_video(index ,new_name , new_time)
        elif choice == '4':
            index =input("Enetr Video ID To Delete :- ")
            delete_video(index)
        elif choice == '5':
            break
        else:
            print("Invalide Choices TRY again")

    con.close()

if __name__ ==  '__main__' :
    main()
        
            