import pandas as pd
import numpy as np
import os

def generate_data(num_samples=1000, seed=42):
    np.random.seed(seed)
    
    # Generate features
    cgpa = np.random.uniform(5.5, 10.0, num_samples)
    communication_skills = np.random.uniform(4.0, 10.0, num_samples)
    resume_rating = np.random.uniform(4.0, 10.0, num_samples)
    coding_score = np.random.uniform(3.0, 10.0, num_samples)
    placement_attendance = np.random.uniform(60.0, 100.0, num_samples)
    
    # Normalize features for decision boundary formula (0 to 1 scale)
    cgpa_norm = (cgpa - 5.5) / (10.0 - 5.5)
    comm_norm = (communication_skills - 4.0) / (10.0 - 4.0)
    resume_norm = (resume_rating - 4.0) / (10.0 - 4.0)
    coding_norm = (coding_score - 3.0) / (10.0 - 3.0)
    attendance_norm = (placement_attendance - 60.0) / (100.0 - 60.0)
    
    # Calculate placement score (weighted sum)
    # CGPA and Coding score are the most critical, followed by attendance, communication and resume
    placement_score = (
        0.35 * cgpa_norm +
        0.25 * coding_norm +
        0.18 * attendance_norm +
        0.14 * comm_norm +
        0.08 * resume_norm
    )
    
    # Convert score to probability using sigmoid function
    # Center around 0.53 so that roughly half of students are placed
    x = 12 * (placement_score - 0.53)
    prob = 1 / (1 + np.exp(-x))
    
    # Generate binary target Placed (0 or 1) based on probability
    placed = np.random.binomial(1, prob)
    
    # Create DataFrame
    df = pd.DataFrame({
        'CGPA': np.round(cgpa, 2),
        'CommunicationSkills': np.round(communication_skills, 1),
        'ResumeRating': np.round(resume_rating, 1),
        'CodingScore': np.round(coding_score, 1),
        'PlacementAttendance': np.round(placement_attendance, 1),
        'Placed': placed
    })
    
    # Save to CSV
    output_path = 'placement_data.csv'
    df.to_csv(output_path, index=False)
    print(f"Dataset generated successfully with {num_samples} samples.")
    print(f"Placed ratio: {df['Placed'].mean():.2f}")
    print(df.head())

if __name__ == '__main__':
    generate_data()
