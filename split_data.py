import os
import shutil
import random

base = 'kagglecatsanddogs_3367a/PetImages'
train_dir = 'train'
test_dir = 'test'

for category in ['Cat', 'Dog']:
    os.makedirs(f'{train_dir}/{category.lower()}s', exist_ok=True)
    os.makedirs(f'{test_dir}/{category.lower()}s', exist_ok=True)
    
    files = os.listdir(f'{base}/{category}')
    files = [f for f in files if f.endswith('.jpg')]
    random.shuffle(files)
    
    # Use only 1000 images per category for faster training
    files = files[:1000]
    split_point = int(len(files) * 0.8)
    
    train_files = files[:split_point]
    test_files = files[split_point:]
    
    for f in train_files:
        shutil.copy(f'{base}/{category}/{f}', 
f'{train_dir}/{category.lower()}s/{f}')
    for f in test_files:
        shutil.copy(f'{base}/{category}/{f}', 
f'{test_dir}/{category.lower()}s/{f}')
    
    print(f'{category}: {len(train_files)} train, {len(test_files)} test')

print("Done!")
