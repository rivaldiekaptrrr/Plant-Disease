import tensorflow as tf

DATA_PATH = "data/raw/New Plant Diseases Dataset(Augmented)/New Plant Diseases Dataset(Augmented)/train"

IMAGE_SIZE = (224,224)
BATCH_SIZE = 32

def load_dataset():

    train_dataset = tf.keras.preprocessing.image_dataset_from_directory(
        DATA_PATH,
        validation_split=0.2,
        subset="training",
        seed=123,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE
    )

    val_dataset = tf.keras.preprocessing.image_dataset_from_directory(
        DATA_PATH,
        validation_split=0.2,
        subset="validation",
        seed=123,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE
    )

    return train_dataset, val_dataset


if __name__ == "__main__":

    train, val = load_dataset()

    print("Train batches:", len(train))
    print("Validation batches:", len(val))