#!/usr/bin/env python
# coding: utf-8

# In[70]:


from unqlite import UnQLite

#added math (simplifies conversion/declare equation later)
from math import radians,sin,cos,atan2,sqrt,pow

db = UnQLite('sample.db')
data = db.collection('data')


# In[82]:


# Graded Cell, PartID: o1flK

# additional getDistance function we had to write
def getDistance(lat2, lon2, lat1, lon1):
    r=3959
    phiLat1 = radians(lat1)
    phiLat2 = radians(lat2)
    latDel = radians(lat2 - lat1)
    lonDel = radians(lon2 - lon1)
    a = pow(sin(latDel/2),2) + (cos(phiLat1) * cos(phiLat2) * pow(sin(lonDel/2),2))
    c = atan2(sqrt(a),sqrt(1-a)) * 2
    d = r * c
    return d

def FindBusinessBasedOnCity(cityToSearch, saveLocation1, collection):
    with open(saveLocation1, 'w') as file:
        #file1 = collection.filter(lambda b: b['city'].lower() == cityToSearch.lower())
        file1 = [b for b in collection.all() if b['city'].lower() == cityToSearch.lower()]
        for business in file1:
            name = business['name']
            address = business['full_address']
            city = business['city']
            state = business['state']
            line = f"{name}${address}${city}${state}\n"
            file.write(line)
            
def FindBusinessBasedOnLocation(categoriesToSearch, myLocation, maxDistance, saveLocation2, collection):
    with open(saveLocation2, 'w') as file:
        myLat, myLon = myLocation
        #instead of the filter command like before, because we aren't filtering
        #we use all since we are pulling back all data
        file2 = collection.all()
        for business in file2:
            lat, lon = business['latitude'], business['longitude']
            distance = getDistance(myLat, myLon, lat, lon)
            if distance <= maxDistance and any(category in business['categories'] for category in categoriesToSearch):
                name = business['name']
                file.write(name + '\n')


# In[83]:


true_results = ["VinciTorio's Restaurant$1835 E Elliot Rd, Ste C109, Tempe, AZ 85284$Tempe$AZ", "P.croissants$7520 S Rural Rd, Tempe, AZ 85283$Tempe$AZ", "Salt Creek Home$1725 W Ruby Dr, Tempe, AZ 85284$Tempe$AZ"]

try:
    FindBusinessBasedOnCity('Tempe', 'output_city.txt', data)
except NameError as e:
    print ('The FindBusinessBasedOnCity function is not defined! You must run the cell containing the function before running this evaluation cell.')
except TypeError as e:
    print ("The FindBusinessBasedOnCity function is supposed to accept three arguments. Yours does not!")
    
try:
    opf = open('output_city.txt', 'r')
except FileNotFoundError as e:
    print ("The FindBusinessBasedOnCity function does not write data to the correct location.")
    
lines = opf.readlines()
if len(lines) != 3:
    print ("The FindBusinessBasedOnCity function does not find the correct number of results, should be 3.")
    
lines = [line.strip() for line in lines]
if sorted(lines) == sorted(true_results):
    print ("Correct! You FindBusinessByCity function passes these test cases. This does not cover all possible test edge cases, however, so make sure that your function covers them before submitting!")


# In[77]:


true_results = ["VinciTorio's Restaurant"]

try:
    FindBusinessBasedOnLocation(['Buffets'], [33.3482589, -111.9088346], 10, 'output_loc.txt', data)
except NameError as e: 
    print ('The FindBusinessBasedOnLocation function is not defined! You must run the cell containing the function before running this evaluation cell.')
except TypeError as e:
    print ("The FindBusinessBasedOnLocation function is supposed to accept five arguments. Yours does not!")
    
try:
    opf = open('output_loc.txt','r')
except FileNotFoundError as e:
    print ("The FindBusinessBasedOnLocation function does not write data to the correct location.")

lines = opf.readlines()
if len(lines) != 1:
    print ("The FindBusinessBasedOnLocation function does not find the correct number of results, should be only 1.")

if lines[0].strip() == true_results[0]:
    print ("Correct! Your FindBusinessBasedOnLocation function passes these test cases. This does not cover all possible edge cases, so make sure your function does before submitting.")


# In[55]:


#ADDITIONAL TEST CASES BasedOnCity


# In[56]:


#Test Case 1:
true_results =['3 Palms$7707 E McDowell Rd, Scottsdale, AZ 85257$Scottsdale$AZ', "Bob's Bike Shop$1608 N Miller Rd, Scottsdale, AZ 85257$Scottsdale$AZ", 'Ronan & Tagart, PLC$8980 E Raintree Dr, Ste 120, Scottsdale, AZ 85260$Scottsdale$AZ', "Sangria's$7700 E McCormick Pkwy, Scottsdale, AZ 85258$Scottsdale$AZ", 'Turf Direct$8350 E Evans Rd, Scottsdale, AZ 85260$Scottsdale$AZ']

try: 
    FindBusinessBasedOnCity('Scottsdale', 'output_city.txt', data) 
except NameError as e: 
    print ('The FindBusinessBasedOnCity function is not defined! You must run the cell containing the function before running this evaluation cell.') 
except TypeError as e: 
    print(e) 
    print ("The FindBusinessBasedOnCity function is supposed to accept three arguments. Yours does not!") 

try: 
    opf = open('output_city.txt', 'r') 
except FileNotFoundError as e: 
    print ("The FindBusinessBasedOnCity function does not write data to the correct location.") 

lines = opf.readlines()
if len(lines) != 5:
    print ("The FindBusinessBasedOnCity function does not find the correct number of results, should be 5.") 
lines = [line.strip() for line in lines]
if sorted(lines) == sorted(true_results):
    print ("Correct! You FindBusinessByCity function passes these test cases. This does not cover all possible test edge cases, however, so make sure that your function covers them before submitting!")


# In[57]:


#Test Case 2:
true_results =['Arizona Exterminating Co.$521 E Broadway Rd, Mesa, AZ 85204$Mesa$AZ', 'Bikram Yoga$1940 W 8th St, Ste 111, Mesa, AZ 85202$Mesa$AZ', "Denny's Restaurant$1330 S Power Rd, Mesa, AZ 85206$Mesa$AZ", 'Diamondback Gymnastics$7211 E Southern Avenue, Mesa, AZ 85209$Mesa$AZ', 'Southeast Valley Medical Group$1950 S Country Club Dr, Mesa, AZ 85210$Mesa$AZ', 'Spa Pima$2150 S Power Rd, Mesa, AZ 85209$Mesa$AZ', 'The Seafood Market$1910 S Gilbert Rd, Mesa, AZ 85204$Mesa$AZ']

try:
    FindBusinessBasedOnCity('Mesa', 'output_city.txt', data) 
except NameError as e: 
    print ('The FindBusinessBasedOnCity function is not defined! You must run the cell containing the function before running this evaluation cell.') 
except TypeError as e: 
    print(e) 
    print ("The FindBusinessBasedOnCity function is supposed to accept three arguments. Yours does not!") 

try: 
    opf = open('output_city.txt', 'r') 
except FileNotFoundError as e: 
    print ("The FindBusinessBasedOnCity function does not write data to the correct location.") 

lines = opf.readlines()
if len(lines) != 7:
    print ("The FindBusinessBasedOnCity function does not find the correct number of results, should be 7.") 
lines = [line.strip() for line in lines]
if sorted(lines) == sorted(true_results):
    print ("Correct! You FindBusinessByCity function passes these test cases. This does not cover all possible test edge cases, however, so make sure that your function covers them before submitting!") 


# In[58]:


#ADDITIONAL TEST CASES BasedOnLocation


# In[59]:


#Test Case 1:
true_results =['Turf Direct']

try: 
    FindBusinessBasedOnLocation(['Gardeners'], [33.3482589, -111.9088346], 20, 'output_loc.txt', data)
except NameError as e: 
    print ('The FindBusinessBasedOnLocation function is not defined! You must run the cell containing the function before running this evaluation cell.') 
except TypeError as e: 
    print ("The FindBusinessBasedOnLocation function is supposed to accept five arguments. Yours does not!") 

try:
    opf = open('output_loc.txt','r') 
except FileNotFoundError as e: 
    print ("The FindBusinessBasedOnLocation function does not write data to the correct location.") 

lines = opf.readlines()
if len(lines) != 1:
    print ("The FindBusinessBasedOnLocation function does not find the correct number of results, should be only 1.") 
lines = [line.strip() for line in lines]
if sorted(lines) == sorted(true_results):
    print ("Correct! Your FindBusinessBasedOnLocation function passes these test cases. This does not cover all possible edge cases, so make sure your function does before submitting.")


# In[60]:


#Test Case 2:
true_results = ['Nothing Bundt Cakes', 'P.croissants'] 

try: 
    FindBusinessBasedOnLocation(['Bakeries'], [33.3482589, -111.9088346], 15, 'output_loc.txt', data)
except NameError as e: 
    print ('The FindBusinessBasedOnLocation function is not defined! You must run the cell containing the function before running this evaluation cell.') 
except TypeError as e: 
    print ("The FindBusinessBasedOnLocation function is supposed to accept five arguments. Yours does not!")

try: 
    opf = open('output_loc.txt','r') 
except FileNotFoundError as e: 
    print ("The FindBusinessBasedOnLocation function does not write data to the correct location.")

lines = opf.readlines()
if len(lines) != 2: 
    print ("The FindBusinessBasedOnLocation function does not find the correct number of results, should be only 2.")
lines = [line.strip() for line in lines]
if sorted(lines) == sorted(true_results): 
    print ("Correct! Your FindBusinessBasedOnLocation function passes these test cases. This does not cover all possible edge cases, so make sure your function does before submitting.")


# In[61]:


#Test Case 3:
true_results = ['Nothing Bundt Cakes', 'Olive Creations', 'P.croissants', 'The Seafood Market']

try: 
    FindBusinessBasedOnLocation(['Food', 'Specialty Food'], [33.3482589, -111.9088346], 30, 'output_loc.txt', data) 
except NameError as e: 
    print ('The FindBusinessBasedOnLocation function is not defined! You must run the cell containing the function before running this evaluation cell.') 
except TypeError as e: 
    print ("The FindBusinessBasedOnLocation function is supposed to accept five arguments. Yours does not!")

try: 
    opf = open('output_loc.txt','r') 
except FileNotFoundError as e: 
    print ("The FindBusinessBasedOnLocation function does not write data to the correct location.")

lines = opf.readlines()
if len(lines) != 4: 
    print ("The FindBusinessBasedOnLocation function does not find the correct number of results, should be only 4.")
lines = [line.strip() for line in lines]
if sorted(lines) == sorted(true_results): 
    print ("Correct! Your FindBusinessBasedOnLocation function passes these test cases. This does not cover all possible edge cases, so make sure your function does before submitting.")


# In[ ]:




