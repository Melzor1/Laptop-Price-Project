# Laptop Price Project

## Part 1 Model + FastAPI
- `laptop_price.csv`  the dataset
- `train.ipynb`  cleaning the data, training a Linear Regression model, accuracy and chart
- `model.pkl`  the saved model
- `test.ipynb`  manual test of the saved model on new laptops
- `server.py`  FastAPI server that returns a predicted price

## Part 2 Saving predictions in MySQL
Every request to the model is saved in the database with its parameters and the predicted price.

- `part2/laptops.sql` creates the `laptops` database and the `predictions` table
- `part2/predictionDataObject.py` class that saves and reads predictions (CRUD)
- `part2/test_db.py` checks that saving to the database works
- `part2/server.py` the server from part 1 + saving every request to the database

### How to run
1. Run `laptops.sql` in MySQL Workbench
2. Create a `.env` file in `part2` with `DB_USER` and `DB_PASSWORD`
3. `cd part2`
4. `uvicorn server:app --reload`
5. Open http://127.0.0.1:8000/docs

### Results
![insert laptop](part2/images/insert%20laptop.png)
![terminal](part2/images/terminal%20prediction%20saved.png)
![table](part2/images/table%20results.png)
![chart](images/chart.png)
![laptop price server](images/pic1_laptop_price_server.png)
![predict](images/pic2_predict.png)
