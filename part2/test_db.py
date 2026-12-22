# Check to see that saving to the database works without the server
from predictionDataObject import PredictionDataObject
predictionDataObj = PredictionDataObject()

# saving a prediction to the database
predictionDataObj.create(16, 1.8, 15.6, 512, 0, 1500)

print("\nALL PREDICTIONS:")
predictions = predictionDataObj.get_all()
for prediction in predictions:
    print(prediction)

# Close connection
predictionDataObj.close()