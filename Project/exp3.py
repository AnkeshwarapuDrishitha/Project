##integrating pandas and numpy##  (exp1 and exp2)
import pandas as pd #=>decalring dataset and converting into dataframe 
from sklearn.linear_model import LinearRegression #
from sklearn.model_selection import train_test_split #
import matplotlib.pyplot as plt #
data={'hours_studied':[1,2,3,4,5,6,7,8,9,10,11,12],'mark_scored':[20,34,56,74,67,89,79,89,95,57,78,89]}
df=pd.DataFrame(data)
#2.prepare data for mdel
x=df[['hours_studied']]  #input convert into 2D
y=df['mark_scored']
#3.split data 
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
#4.train linearregression model
model=LinearRegression().fit(x_train,y_train)
#test and predict
new_data=pd.DataFrame([[7.5]],columns=['hours_studied'])
predict=model.predict(new_data)
print(f"Predicted score is {predict[0]:.2f}")
#visualize
plt.scatter(x,y,color='blue',label="Actual data")
plt.plot(x,model.predict(x),color="red",label="Regression")
plt.xlabel="hours studied"
plt.ylabel="marks scored"
plt.legend()
plt.grid(False)
plt.show()