from src.data.preprocess import preprocess_data

X_train, X_test, y_train, y_test, encoders = preprocess_data()

print(X_train.shape)
print(X_test.shape)