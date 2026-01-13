#!/usr/bin/env python3
import random
import math
import csv
import sys
from math import radians, cos, sin, asin, sqrt

"""
BEGINING OF FUNCTION DEFINITIONS
"""

#swap function used in rand_partition
def swap(A, p, i):
  temp = A[p]
  A[p] = A[i]
  A[i] = temp

#defining random partition that takes in 
#an array, first index, last index of subproblem
#c is the current distance column to consider
def rand_partition(A, p, q, c):

  #randomly selecting an element within the subproblem
  #to minimize the chances of getting worse case
  rand_index = random.randint(p,q)
  x = A[rand_index]
    
  #swapping the ramdomly selected pivot with first element
  temp = A[p]
  A[p] = x
  A[rand_index] = temp

  #x = A[p]
  i = p
  for j in range(p + 1, q + 1):
    if A[j][c] <= x[c]:
      i += 1
      swap(A, j, i)
  #swapping A[p] with A[i]
  swap(A, p, i)
  return i

#c is the current distance column to consider
def rand_select(A, l, r, i, c):
  if (l == r):
    return A[l]
  z = rand_partition(A, l, r, c)
  k = z - (l - 1)
  if (i == k):
    return A[z]
  elif (i < k):
    return rand_select(A, l, z - 1, i, c)
  else: 
    return rand_select(A, z + 1, r, i-k, c)

def computeDistance(latitude, longitude, otherLat, otherLong):
  #Haversine Formula
  radiusOfEarthInMiles = 3958.8

  #First we convert the latitudes and longitutdes to radians
  lat1 = math.radians(latitude)
  lat2 = math.radians(otherLat)
  long1 = math.radians(longitude)
  long2 = math.radians(otherLong)

  #Applying Haversine formula
  a = pow(math.sin((lat2-lat1)/2), 2) + math.cos(lat1)*math.cos(lat2)*pow(math.sin((long2-long1)/2), 2)
  c = 2*math.atan2(math.sqrt(a), math.sqrt(1-a))
  distance = radiusOfEarthInMiles * c
  return distance

#c is the column we're sorting by
#sorting up until desired index
def insertionSort(arr, desired, c):

  #Starting at 2 because index 0 is header and 1 is already sorted
  #by itself 
  for i in range(2, desired):  #maybe should consider desired - 1? 
    key = arr[i]
    #Move elements that are greater than key to
    #one position ahead of their current position
    j = i - 1
    while j >= 1 and key[c] < arr[j][c]:
      arr[j + 1] = arr[j]
      j -= 1
    arr[j + 1] = key

"""
BEGINNING OF MAIN FUNCTION
"""
  
#Reading in CSV file
file = open(sys.argv[1])
rows = [] 
for row in csv.reader(file, quotechar = '"', delimiter = ',', quoting=csv.QUOTE_ALL, skipinitialspace=True):
  rows.append(row)
file.close()

#converting data strings to floats for lat and long columns
for i in range(1, len(rows)):
  rows[i][5] = float(rows[i][5])  #latitude
  rows[i][6] = float(rows[i][6])  #longitude

#Reading in query CSV
qFile = open("Queries.csv")
qRows = []
for row in csv.reader(qFile):
  qRows.append(row)
qFile.close()

#converting query strings to floats for lat and long columns
#converting queary string to int for "store desired"
for i in range(1, len(qRows)):
  qRows[i][0] = float(qRows[i][0])  #latitude
  qRows[i][1] = float(qRows[i][1])  #longitude
  qRows[i][2] = int(qRows[i][2])

#calculating distance for each row
for j in range (1, len(qRows)):
  for i in range (1, len(rows)):
    distance = computeDistance(rows[i][5], rows[i][6], qRows[j][0], qRows[j][1])
    rows[i].append(distance)

#Finding the rank
for i in range(1, len(qRows)):
  c = 6 + i
  desired = rand_select(rows, 1, len(rows) - 1, qRows[i][2] + 1, c) 

  #sorting through the left of the rank
  insertionSort(rows, qRows[i][2] + 1, c)

  #printing out store info
  print("\nThe " + str(qRows[i][2]) + " closest stores to (" +
         str(qRows[i][0]) + ", " + str(qRows[i][1]) + "):")
  for j in range(1, qRows[i][2] + 1):
    print(str(j) + ": " + "Store #" + str(rows[j][0]) + ". " + str(rows[j][1]) + ", " + str(rows[j][2]) + ", " + str(rows[j][3]) + ", " + str(rows[j][4]) + ". - " + "{:.2f}".format(rows[j][c]) + " miles.")