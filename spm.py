from sklearn.linear_model import LogisticRegression

#Training data of hours studied
x_train=[[1], [2], [3], [4],[5], [6]]
#Corresponding label(1=pass 0=fail)
y_train=[0, 0, 0, 1, 1, 1]

#Create a logistic regression model
model = LogisticRegression()
#Train the model
model.fit(x_train, y_train)

#Ask student how many hours they studied
hours=float(input("How many hours did you study?"))

# scikit-learn models expect data in a 2D array format
prediction = model.predict([[hours]])

# Evaluate the model's prediction output
if prediction[0] == 1:
    print("You are likely to pass.")
else:
    print("You are likely to fail.")


