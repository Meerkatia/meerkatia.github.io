"""A synthetic users.csv and a SQLite shop.sqlite, in the current folder."""
import csv, sqlite3
names = ['Mina', 'Joon', 'Sora', 'Alex', 'Hana', 'Theo', 'Yuri', 'Noah']
plans = ['pro', 'free', 'team']
with open('users.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'name', 'email', 'plan'])
    for i in range(1, 41):
        name = names[i % 8]
        w.writerow([i, name, f'{name.lower()}{i}@example.com', plans[i % 3]])
db = sqlite3.connect('shop.sqlite')
db.execute('create table orders (id integer primary key, user_id integer, amount real)')
db.executemany('insert into orders values (?,?,?)',
               [(i, i * 7 % 40 + 1, round(9 + i * 37 % 190 * 0.5, 2)) for i in range(1, 201)])
db.commit()
