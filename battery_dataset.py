import torch
from torch.utils.data import Dataset

class BatterySequenceDataset(Dataset):
    def __init__(self, df, sequence_length=30):
        self.sequence_length = sequence_length
        self.sequences = []

        grouped = df.groupby(["battery_id", "cycle_index"])
        for _, group in grouped:
            group = group.sort_values("time_sec")

            # Select only rows with non-null temperature (or fill missing if preferred)
            if group["temperature"].isnull().all():
                continue  # skip if entire group is missing temperature

            group["temperature"] = group["temperature"].fillna(method='ffill').fillna(method='bfill')

            features = group[["voltage", "current", "temperature", "time_sec"]].values
            features = torch.tensor(features, dtype=torch.float32)

            target = torch.tensor(group["capacity"].values[0], dtype=torch.float32)

            for i in range(len(features) - sequence_length + 1):
                seq = features[i:i + sequence_length]
                self.sequences.append((seq, target))

    def __len__(self):
        return len(self.sequences)

    def __getitem__(self, idx):
        return self.sequences[idx]
