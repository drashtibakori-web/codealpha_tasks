# ==========================================
# Music Generation with AI
# Step 2 to Step 7 Complete Code
# ==========================================

import os
import random
import numpy as np

from music21 import converter, note, chord, stream, instrument

from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import LSTM, Dropout, Dense
from tensorflow.keras.utils import to_categorical


# ==========================================
# Step 2: Read MIDI Files & Extract Notes
# ==========================================

DATASET_PATH = "dataset"

notes = []

print("=" * 50)
print("Reading MIDI Files")
print("=" * 50)


midi_files = [
    file for file in os.listdir(DATASET_PATH)
    if file.endswith(".mid")
]


print(f"\nTotal MIDI Files: {len(midi_files)}\n")


for file in midi_files:

    print(f"Processing: {file}")

    midi = converter.parse(
        os.path.join(DATASET_PATH, file)
    )


    for element in midi.recurse():

        if isinstance(element, note.Note):

            notes.append(str(element.pitch))


        elif isinstance(element, chord.Chord):

            notes.append(
                ".".join(str(n) for n in element.normalOrder)
            )



print("\n" + "=" * 50)
print("Preprocessing Completed")
print("=" * 50)


print("Total Notes Extracted:", len(notes))


print("\nFirst 20 Notes:")

for n in notes[:20]:
    print(n)



# ==========================================
# Step 3: Prepare Training Data
# ==========================================

print("\n" + "=" * 50)
print("Preparing Training Data")
print("=" * 50)


pitchnames = sorted(set(notes))


note_to_int = {
    note: number
    for number, note in enumerate(pitchnames)
}

sequence_length = 50


network_input = []
network_output = []


for i in range(len(notes) - sequence_length):

    sequence_in = notes[i:i + sequence_length]

    sequence_out = notes[i + sequence_length]


    network_input.append(
        [
            note_to_int[n]
            for n in sequence_in
        ]
    )


    network_output.append(
        note_to_int[sequence_out]
    )


print("Unique Notes:", len(pitchnames))

print("Training Sequences:", len(network_input))


network_input = np.reshape(
    network_input,
    (
        len(network_input),
        sequence_length,
        1
    )
)


network_input = network_input / float(len(pitchnames))


network_output = to_categorical(
    network_output
)


print("\nTraining Data Prepared Successfully!")

print("Input Shape:", network_input.shape)

print("Output Shape:", network_output.shape)



# ==========================================
# Step 4: Build & Train LSTM Model
# ==========================================


print("\n" + "=" * 50)
print("Building LSTM Model")
print("=" * 50)


model_path = "model/music_model.keras"


os.makedirs(
    "model",
    exist_ok=True
)



if os.path.exists(model_path):

    print("Loading Existing Model...")

    model = load_model(model_path)



else:


    print("Creating New LSTM Model...")


    model = Sequential()


    model.add(
        LSTM(
            128,
            input_shape=(
                network_input.shape[1],
                network_input.shape[2]
            ),
            return_sequences=True
        )
    )


    model.add(Dropout(0.3))


    model.add(
        LSTM(128)
    )


    model.add(Dropout(0.3))


    model.add(
        Dense(
            len(pitchnames),
            activation="softmax"
        )
    )


    model.compile(
        loss="categorical_crossentropy",
        optimizer="adam",
        metrics=["accuracy"]
    )


    print("\nTraining Model...")


    model.fit(
        network_input,
        network_output,
        epochs=10,
        batch_size=16
    )


    model.save(model_path)


    print("\nModel Saved Successfully!")



model.summary()



# ==========================================
# Step 6: Generate Music
# ==========================================


print("\n" + "=" * 50)
print("Generating New Music")
print("=" * 50)



int_to_note = {
    number: note
    for number, note in enumerate(pitchnames)
}



start = random.randint(
    0,
    len(network_input)-1
)



pattern = network_input[start]


prediction_output = []



for _ in range(200):


    prediction_input = np.reshape(
        pattern,
        (1, sequence_length, 1)
    )


    prediction = model.predict(
        prediction_input,
        verbose=0
    )


    index = np.argmax(prediction)


    result = int_to_note[index]


    prediction_output.append(result)


    pattern = np.append(
        pattern,
        index / float(len(pitchnames))
    )


    pattern = pattern[1:]



print("Music generation completed!")


print("\n" + "="*50)
print("Music Generation AI Project")
print("Created by: Drashti Patel")
print("="*50)

# ==========================================
# Step 7: Save Generated Music
# ==========================================


print("\nSaving MIDI File...")


offset = 0

output_notes = []



for pattern in prediction_output:


    if "." in pattern:


        notes_in_chord = pattern.split(".")


        chord_notes = []


        for current_note in notes_in_chord:

            new_note = note.Note(
                int(current_note)
            )

            new_note.storedInstrument = instrument.Piano()

            chord_notes.append(new_note)



        new_chord = chord.Chord(
            chord_notes
        )


        new_chord.offset = offset

        output_notes.append(new_chord)



    else:


        new_note = note.Note(pattern)

        new_note.offset = offset

        new_note.storedInstrument = instrument.Piano()

        output_notes.append(new_note)



    offset += 0.5




midi_stream = stream.Stream(
    output_notes
)


os.makedirs(
    "output",
    exist_ok=True
)


midi_stream.write(
    "midi",
    fp="output/generated_music.mid"
)



print("\n==========================================")
print("Music Generated Successfully!")
print("Saved as: output/generated_music.mid")
print("==========================================")