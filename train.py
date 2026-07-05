import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

def train_model():
    dataset_path = 'placement_data.csv'
    
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}. Generating dataset first...")
        from generate_dataset import generate_data
        generate_data()
        
    # Load dataset
    df = pd.read_csv(dataset_path)
    print("Dataset loaded successfully.")
    
    # Define features and target
    features = ['CGPA', 'CommunicationSkills', 'ResumeRating', 'CodingScore', 'PlacementAttendance']
    target = 'Placed'
    
    X = df[features]
    y = df[target]
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Test set size: {X_test.shape[0]}")
    
    # Initialize and train Random Forest Classifier
    # Tuning hyperparameters slightly for optimal generalization
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=6,
        min_samples_split=5,
        random_state=42
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print("\n--- Model Evaluation ---")
    print(f"Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    # Feature importances
    print("\nFeature Importances:")
    for feature, importance in zip(features, model.feature_importances_):
        print(f"{feature}: {importance:.4f}")
        
    # Save the trained model
    model_path = 'model.pkl'
    joblib.dump(model, model_path)
    print(f"\nTrained model successfully saved to '{model_path}'")

if __name__ == '__main__':
    train_model()
