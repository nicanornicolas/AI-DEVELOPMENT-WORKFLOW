import pandas as pd
from sklearn.model_selection import RandomizedSearchCV, train_test_split
from sklearn.pipeline import Pipeline
import xgboost as xgb
from scipy.stats import uniform, randint


# Assume 'model_pipeline' and data (x, y) are defined from the previous step
# We will add the classifier step inside the tuning process

# Split data into training and a final test set.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define the hyperparameter space for Randomized Search
param_dist = {
    'classifier_n_estimators': randint(100, 500),
    'classifier_learning_rate': uniform(0.01, 0.3),
    'classifier_max_depth': randint(3, 7),
    'classifier_subsample': uniform(0.7, 0.3),
    'classifier_colsample_bytree': uniform(0.7, 0.3),
    'classifier_gamma': uniform(0, 0.5)
}

# Create a pipeline with the preprocessor and the XGBoost classifier
# We define the classifier here without parameters, as the search will set them
tuning_pipeline = Pipeline(steps=[
    ('preprocessor',preprocessor) # The pre-defined preprocessor
    ('classifier', xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss',random_state=42))
])

# Set up the RandomizedSearchCV with 5-fold cross-validation
random_search = RandomizedSearchCV(
    tuning_pipeline,
    param_distributions=param_dist,
    n_iter=50, # Number of parameter settings that are sampled
    cv=5, # 5-fold cross-validation
    scoring='recall', # Optimize for Recall, crucial in healthcare
    n_jobs=-1, # Use all available CPU cires
    random_state=42,
    verbose=1
)

# Fit the model to find the best hyperparameters
random_search.fit(X_train, y_train)

# View the best parameters and the best score
print("Best parameters found: ", random_search.best_params_)
print("Best cross-validation recall score: ",random_search.best_score_)

# The 'random_search' object now behaves like a fully trained model with the best parameters
# You can use it to make predictions on the test set
# y_pred = random_search.predict(X_test)