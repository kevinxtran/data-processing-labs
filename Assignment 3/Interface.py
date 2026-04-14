#!/usr/bin/python3
#
# Interface for the assignement
#

import psycopg2

def getOpenConnection(user='postgres', password='1234', dbname='postgres'):
    return psycopg2.connect("dbname='" + dbname + "' user='" + user + "' host='localhost' password='" + password + "'")


def loadRatings(ratingstablename, ratingsfilepath, openconnection):
    SQLDrop = "DROP TABLE IF EXISTS {}".format(ratingstablename)
    SQLCreate = ''' CREATE TABLE {} (
        userid INT NOT NULL,
        movieid INT NOT NULL,
        rating NUMERIC(2,1),
        PRIMARY KEY(userid, movieid, rating))'''.format(ratingstablename)
    
    cursor = openconnection.cursor()
    cursor.execute(SQLDrop)
    cursor.execute(SQLCreate)

    ratingFile = open(ratingsfilepath, "r")
    i = 0
    line = ratingFile.readlines()
    for l in line:
        sec = l.split("::")
        if (i == 20):
            break
        SQLInsert = "INSERT INTO " + ratingstablename + "(userid, movieid, rating) VALUES ({}, {}, {})".format(str(sec[0]), str(sec[1]), str(sec[2]))
        cursor.execute(SQLInsert)
        i += 1
    ratingFile.close()
    cursor.close()


def rangePartition(ratingstablename, numberofpartitions, openconnection):
    rstep = float(5.0 / numberofpartitions)
    cursor = openconnection.cursor()

    for i in range(0, numberofpartitions):
        x = float(i)
        if i == 0:
            SQLCreate = "CREATE TABLE range_part{} AS SELECT * FROM {} WHERE Rating >= {} AND Rating <= {} ;".format(str(i), ratingstablename, str(x*rstep), str((x+1)*rstep))
            cursor.execute(SQLCreate)
        else:
            SQLCreate = "CREATE TABLE range_part{} AS SELECT * FROM {} WHERE Rating > {} AND Rating <= {} ;".format(str(i), ratingstablename, str(x*rstep), str((x+1)*rstep))
            cursor.execute(SQLCreate)
    
    cursor.close()

def roundRobinPartition(ratingstablename, numberofpartitions, openconnection):
    SQLCreateRR = '''
    CREATE TABLE rrobin_part{0} AS 
    SELECT userid,movieid,rating 
    FROM (SELECT userid, movieid, rating, row_number() OVER() as rowid FROM {1}) AS temp
    WHERE mod(temp.rowid-1,{2}) = {3}
    '''

    cursor = openconnection.cursor()
    for i in range(0, numberofpartitions):
        cursor.execute(SQLCreateRR.format(i, ratingstablename, numberofpartitions, i))
    cursor.close()

def roundrobininsert(ratingstablename, userid, itemid, rating, openconnection):
    if rating > 5.0 or rating < 0.0:
        return

    cursor = openconnection.cursor()
    cursor.execute('''INSERT INTO {0} VALUES ({1},{2},{3})'''.format(ratingstablename, userid, itemid, rating))
    
    cursor.execute('''SELECT * FROM {0} '''.format(ratingstablename))
    length = len(cursor.fetchall())
    
    cursor.execute('''SELECT * FROM information_schema.tables WHERE table_name LIKE 'rrobin_part%' ''')
    numofpart = len(cursor.fetchall())

    tableid = (length-1)%numofpart
    cursor.execute('''INSERT INTO rrobin_part{0} VALUES ({1},{2},{3})'''.format(tableid, userid, itemid, rating))
    cursor.close()

def rangeinsert(ratingstablename, userid, itemid, rating, openconnection):
    low = l = 0
    high = 1.0
    cursor = openconnection.cursor()
    while low < 5.0:
        if low == 0.0:
            if rating >= low and rating <= high:
                break
        else: 
            if rating > low and rating <= high:
                break

        l += 1
        low += 1.0
        high += 1.0
        
    SQLInsert = "INSERT INTO range_part{} (userid, movieid, rating) VALUES ({}, {}, {})".format(l, userid, itemid, rating)
    cursor.execute(SQLInsert)
    cursor.close()

def createDB(dbname='dds_assignment'):
    """
    We create a DB by connecting to the default user and database of Postgres
    The function first checks if an existing database exists for a given name, else creates it.
    :return:None
    """
    # Connect to the default database
    con = getOpenConnection(dbname='postgres')
    con.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_AUTOCOMMIT)
    cur = con.cursor()

    # Check if an existing database with the same name exists
    cur.execute('SELECT COUNT(*) FROM pg_catalog.pg_database WHERE datname=\'%s\'' % (dbname,))
    count = cur.fetchone()[0]
    if count == 0:
        cur.execute('CREATE DATABASE %s' % (dbname,))  # Create the database
    else:
        print('A database named {0} already exists'.format(dbname))

    # Clean up
    cur.close()
    con.close()

def deletepartitionsandexit(openconnection):
    cur = openconnection.cursor()
    cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'")
    l = []
    for row in cur:
        l.append(row[0])
    for tablename in l:
        cur.execute("drop table if exists {0} CASCADE".format(tablename))

    cur.close()

def deleteTables(ratingstablename, openconnection):
    try:
        cursor = openconnection.cursor()
        if ratingstablename.upper() == 'ALL':
            cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'")
            tables = cursor.fetchall()
            for table_name in tables:
                cursor.execute('DROP TABLE %s CASCADE' % (table_name[0]))
        else:
            cursor.execute('DROP TABLE %s CASCADE' % (ratingstablename))
        openconnection.commit()
    except psycopg2.DatabaseError as e:
        if openconnection:
            openconnection.rollback()
        print('Error %s' % e)
    except IOError as e:
        if openconnection:
            openconnection.rollback()
        print('Error %s' % e)
    finally:
        if cursor:
            cursor.close()