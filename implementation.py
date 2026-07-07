import numpy as np
import torch
from torch.utils.data import DataLoader, Dataset

class CosmicHIDataset(Dataset):
    def __init__(self, num_samples=1000):
        np.random.seed(42)
        self.data = np.random.rand(num_samples, 2)  # Random features: redshift (z) and stellar mass
        self.labels = self._generate_labels(self.data)

    def _generate_labels(self, data):
        # Simulate Ω_HI values based on redshift and stellar mass
        redshift = data[:, 0]
        stellar_mass = data[:, 1]
        omega_hi = 0.01 * (1 - 0.1 * redshift) * (1 + 0.05 * stellar_mass)
        return omega_hi

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return torch.tensor(self.data[idx], dtype=torch.float32), torch.tensor(self.labels[idx], dtype=torch.float32)

class SimpleHINet(torch.nn.Module):
    def __init__(self):
        super(SimpleHINet, self).__init__()
        self.fc1 = torch.nn.Linear(2, 16)
        self.fc2 = torch.nn.Linear(16, 16)
        self.fc3 = torch.nn.Linear(16, 1)
        self.relu = torch.nn.ReLU()

    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x)
        return x

def train_model(model, dataloader, criterion, optimizer, epochs=50):
    for epoch in range(epochs):
        total_loss = 0.0
        for features, labels in dataloader:
            optimizer.zero_grad()
            outputs = model(features)
            loss = criterion(outputs.squeeze(), labels)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        print(f"Epoch {epoch+1}/{epochs}, Loss: {total_loss/len(dataloader):.4f}")

def evaluate_model(model, dataloader):
    model.eval()
    with torch.no_grad():
        predictions = []
        ground_truth = []
        for features, labels in dataloader:
            outputs = model(features)
            predictions.append(outputs.squeeze().numpy())
            ground_truth.append(labels.numpy())
        predictions = np.concatenate(predictions)
        ground_truth = np.concatenate(ground_truth)
        mse = np.mean((predictions - ground_truth) ** 2)
        print(f"Mean Squared Error on Evaluation Data: {mse:.4f}")

if __name__ == '__main__':
    # Generate synthetic dataset
    dataset = CosmicHIDataset(num_samples=1000)
    train_size = int(0.8 * len(dataset))
    test_size = len(dataset) - train_size
    train_dataset, test_dataset = torch.utils.data.random_split(dataset, [train_size, test_size])

    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)

    # Initialize model, loss function, and optimizer
    model = SimpleHINet()
    criterion = torch.nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    # Train the model
    train_model(model, train_loader, criterion, optimizer, epochs=50)

    # Evaluate the model
    evaluate_model(model, test_loader)