from l3.Runtime import _l_
df['column'] = None #This works. This will create a new column with None type
_l_(2073) #This works. This will create a new column with None type
df.column = None #This will work only when the column is already present in the dataframe 
_l_(2074) #This will work only when the column is already present in the dataframe 

