#!/usr/bin/python3
#
# Assignment4 Interface
#
import psycopg2
import os
import sys
# Donot close the connection inside this file i.e. do not perform openconnection.close()
def RangeQuery(ratingsTableName, ratingMinValue, ratingMaxValue, openconnection):
    r = []
    cursor = openconnection.cursor()
    SQLPartQuery = "SELECT partitionnum FROM rangeratingsmetadata WHERE maxrating>={0} AND minrating<={1};".format(ratingMinValue, ratingMaxValue)
    cursor.execute(SQLPartQuery)
    part = cursor.fetchall()
    part = [p[0] for p in part]
    rangeSelect = "SELECT * FROM rangeratingspart{0} WHERE rating>={1} and rating<={2};"

    for p in part:
        cursor.execute(rangeSelect.format(p, ratingMinValue, ratingMaxValue))
        SQLResult = cursor.fetchall()
        for sqlr in SQLResult:
            sqlr = list(sqlr)
            sqlr.insert(0,'RangeRatingsPart{}'.format(p))
            r.append(sqlr)

    roundCount = "SELECT partitionnum FROM roundrobinratingsmetadata;"
    cursor.execute(roundCount)
    rrpart = cursor.fetchall()[0][0]
    rrSelect = "SELECT * FROM roundrobinratingspart{0} WHERE rating>={1} and rating<={2};"

    for i in range(0,rrpart):
        cursor.execute(rrSelect.format(i, ratingMinValue, ratingMaxValue))
        SQLResult = cursor.fetchall()
        for sqlr in SQLResult:
            sqlr = list(sqlr)
            sqlr.insert(0, 'RoundRobinRatingsPart{}'.format(i))
            r.append(sqlr)
    writeToFile('RangeQueryOut.txt', r)

def PointQuery(ratingsTableName, ratingValue, openconnection):
    r = []
    cursor = openconnection.cursor()
    SQLPartQuery = "SELECT partitionnum FROM rangeratingsmetadata WHERE maxrating>={0} AND minrating<={0};".format(ratingValue)
    cursor.execute(SQLPartQuery)
    part = cursor.fetchall()
    part = [p[0] for p in part]
    rangeSelect = "SELECT * FROM rangeratingspart{0} WHERE rating={1};"

    for p in part:
        cursor.execute(rangeSelect.format(p, ratingValue))
        SQLResult = cursor.fetchall()
        for sqlr in SQLResult:
            sqlr = list(sqlr)
            sqlr.insert(0, 'RangeRatingsPart{}'.format(p))
            r.append(sqlr)

    roundCount = "SELECT partitionnum FROM roundrobinratingsmetadata;"
    cursor.execute(roundCount)
    rrpart = cursor.fetchall()[0][0]
    rrSelect = "SELECT * FROM roundrobinratingspart{0} WHERE rating={1};"

    for i in range(0, rrpart):
        cursor.execute(rrSelect.format(i, ratingValue))
        SQLResult = cursor.fetchall()
        for sqlr in SQLResult:
            sqlr = list(sqlr)
            sqlr.insert(0, 'RoundRobinRatingsPart{}'.format(i))
            r.append(sqlr)
    writeToFile('PointQueryOut.txt', r)

def writeToFile(filename, rows):
    f = open(filename, 'w')
    for line in rows:
        f.write(','.join(str(s) for s in line))
        f.write('\n')
    f.close()