import pickle

f=open('datafile.pkl','rb')
data=pickle.load(f)

f.close

print("Data from pkl file",data)
