import pickle

data=['a','b',1,2,3,4,5]

f=open('datafile.pkl','wb')
pickle.dump(data,f)
f.close

print("Saved in file")