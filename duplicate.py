def count_duplicates(text):
 count={}
 for letter in text:
  if letter in count:
   count[letter]=count[letter]+1
  else:
   count[letter]=1
 duplicates={}
 for key in count:
  if count[key]>1:
   duplicates[key]=count[key]
 return duplicates
print(count_duplicates("banana"))