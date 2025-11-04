# %%
<h1 style="text-align:center"> Assignment [He Yinghang] </h1>

# %% [markdown]
# - This is the code assignment for the module QHE4101.
# - It is due on December 16 at 11:59pm China Standard Time (UTC+8).
# - It will count for 20% of your grade for this module (QHE4101: Introduction to Digital Audio).
# - In this assignment, you are asked to create a small dataset of spoken vowel sounds, analyse them using techniques you learned in the labs, and discuss the results.
# - The assignment involves (1) creating data (in Audacity), (2) writing code (in Python) and (3) discussing and explaining your process (in English).
#     1) For the data: all of the data you submit should be your own audio recordings of a human voice. The voice does not need to be your own, but you should not use the same voice clips as another student.
#     2) For the code: you may copy, reuse and adapt code from the earlier lab notebooks. You may also work with classmates to develop the code together.
#     3) For the discussion: all writing must be your own original writing. You must not copy, reuse or adapt the writing of your classmates or anyone else. You should not use generative AI tools to generate your writing.
# 
# 
# <div style="padding: 10px; border: 2px solid green;background-color: rgba(200,200,200,0.2);">
# This Assignment will be evaluated based on:
# 
# * (1) Correctness of code for the given task (i.e., if your code is performing the task correctly)
# * (2) Explanation of the logical flow of your code and the results you produced for the task, including Docstring of the functions.
# 
# </div>
# 
# <br>
# 
# <div style="padding: 10px; border: 2px solid black;">
# Update your name and QMUL student ID on the top heading, by double clicking it.
# </div>
# 

# %% [markdown]
# # Code assignment overview
# 
# ## Main steps
# 
# Lab 3 demonstrated a study of fricative sounds (including "f", "sh", "v", "j", and others) spoken at different volumes. That lab introduced a dataset of audio files, showed how to compute features for each file, and briefly discussed the results.
# 
# In this code assignment, you will conduct a similar study, on spoken vowel sounds. You will:
# 
# 1. **create and document** a dataset of spoken sounds;
# 1. **compute audio features** for all the audio files in your dataset;
# 1. **describe** the results and **discuss** the usefulness of these features for classifying the sounds.

# %% [markdown]
# ## Detailed instructions
# 
# ### 1. Create and document a dataset.
# 
# You need to create a dataset of 4 vowel sounds, each spoken in 4 different conditions, with at least 2 examples of each sound. This means a total of 32 short sound files.
# 
# #### 1.1. Choose 4 vowel sounds.
# 
# All languages have vowel sounds. **Pick four vowel sounds, define them with examples, and choose a symbol for each one.** For example, you might choose:
# 
# - /ɪ/ as in **i**t, s**i**t, k**i**ck, m**y**th and b**i**tter
# - /æ/ as in **a**t, **a**pple, f**a**t, and m**a**tter
# - /u/ as in c**oo**l, t**u**ne, s**ou**p, and kung f**u**
# - /ʌ/ as in b**u**s, bl**oo**d, c**o**me, and **u**p
# 
# For each vowel sound (assigned a symbol in brackets like /u/), a few examples are given with the relevant letter(s) in bold. The examples are from the Wikipedia page for "vowel", which is included as a reference doc with this homework.
# 
# You do not have to pick English vowels! But whatever vowels you choose, you must explain them in English.
# 
# #### 1.2. Choose a parameter with 4 levels.
# 
# In Lab 3, a small dataset was introduced with 8 fricative sounds, each spoken at 3 different loudness levels. In other words, I chose a parameter ("loudness") and then chose 3 levels for the parameter ("quiet", "normal", and "loud").
# 
# For this assignment, you must **choose a parameter to vary, and define 4 settings for that parameter.** The choice is up to you! Some examples:
# 
# | Parameter | Four levels |
# | --- | --- |
# | Recording environment | in a quiet room; on a noisy street; in a big room with lots of echoes; on the beach |
# | Emotion of person speaking | spoken in a neutral way; in a happy way; in a sad way; in an angry way |
# | Loudness level | whispered; quietly; loudly; shouted |
# | Identity of person speaking | spoken by person 1; by person 2; by person 3; by person 4 |
# | Tone | 1st tone (e.g., mā); 2nd tone (má); 3rd tone (mǎ); 4th tone (mà) |
# 
# There are many, many possible choices of parameter. You can choose any of the above, or any other one you can think of. Whichever you choose, you will need to **explain briefly why you think it is an interesting parameter to study.**
# 
# #### 1.3. Create your dataset
# 
# - Record the sounds in the conditions you proposed.
# - Record each vowel twice.
# - Save each sound as a separate file with consistent filenames. The format should be: `{vowel}-{level}-{index}.wav`.
#     - For example, if you chose to study emotion, you might have the files `U-happy-1.wav` and `U-happy-2.wav`, representing the two recordings of "U" in a happy way.
# - Cut out the silent parts from the beginning and end of each recording.
# 
# #### 1.4 Document your dataset
# 
# A dataset is only useful if the origin and meaning of the data are recorded. Thus, you need to **document your dataset.** That means explaining:
# 
# - where and how the sounds were recorded;
# - what equipment was used;
# - who is the speaker for each recording.

# %% [markdown]
# ### 2. Analyse the dataset.
# 
# #### 2.1. Compute the features
# 
# For each sound, **compute 6 features** introduced in the lab:
# 
# 1. peak amplitude;
# 2. RMS;
# 3. crest factor;
# 4. zero-crossing rate;
# 5. spectral centroid;
# 6. spectral spread.
# 
# #### 2.2. Explore the feature data
# 
# **Create a variety of 2-D plots** to explore the feature data.
# 
# - Like in Lab 3, your plots should be scatter-plots (matplotlib.pyplot.scatter) and the points should be coloured according to vowel and/or level.
# 
# - To make the exploration easier, you can create a function `plot_data(feat1, feat2, vowels, levels)` that accepts two lists of feature values as input, generates a scatter plot of `feat1` vs `feat2`, and assigns them colours based on the `vowel` value (or the `level` value). Run this function for various choices of `feat1` and `feat2` until you find an interesting plot.
# 
# 
# #### 2.3. Final plots
# 
# After exploring the data, **create 2 final plots**:
# 
# 1. The 2-D plot that you believe shows the best separation of vowel categories
#    - e.g., the plot that makes the difference between the /u/, /e/, /i/ and /a/ points clearest
# 3. The 2-D plot that you believe shows the best separation of parameter levels.
# 
# Give each figure a title, and make sure the axes are labelled.

# %% [markdown]
# ### 3. Discuss the data
# 
# You have generated a dataset of audio files and calculated many features for each. You have explored the relationship between the features for different vowel sounds and parameter levels.
# 
# Now, reflect on your exploration of the data by **answering and discussing the following questions**. (They are all yes/no questions, but you should discuss each answer with a couple sentences. For example, you may justify your answer by describing properties of the 2-D plots, or you may discuss whether a result was surprising or not.)
# 
# 1. Are the different vowel sounds well separated by the features? (This means: in a plot of two features, could you draw lines to separate the points for the different vowels?)
# 
# 2. Are the different parameter levels well separated by the features? (Could you draw lines to separate the points for the different parameter levels?)
# 
# 3. For each vowel-parameter setting, you recorded two samples (e.g., `U-happy-1.wav` and `U-happy-2.wav`). We hope that these repeated samples will lead to similar feature values. Did you find this to be the case?
# 
# 4. Which feature is best at separating the vowel sounds? Does this make sense?
# 
# 5. Which feature is best at separating the parameter levels? Does this make sense?

# %% [markdown]
# # Code assignment template
# 
# Insert your explanations and code below. The number of marks that each section is worth is indicated.

# %% [markdown]
# ## Section 1: 30 marks

# %% [markdown]
# ### 1.1 - Definition of 4 vowel sounds
# 
# Which 4 sounds did you choose? Define them with examples.
# 
# (4 marks)
# /a/ - Examples: "cat", "apple". Represents an open front unrounded vowel.
# /e/ - Examples: "bet", "net". Represents a close-mid front unrounded vowel.
# /i/ - Examples: "beat","machine". Represents a close front unrounded vowel.
# /u/ - Examples: "boot", "blue". Represents a close back rounded vowel.

# %% [markdown]
# ### 1.2 - Definition of 4 conditions
# 
# What 4 conditions did you choose? Define them, and explain in what way they vary from one another.
# 
# (4 marks)
# Happy:
# Happy speech is often characterised by a higher pitch, a faster speech rate, and more variation in pitch (intonation). There is typically a positive emotional affect, which can be seen in the increased energy and brightness of the voice. This emotional tone might show higher values in spectral centroid and crest factor due to the clearer and sharper frequency distribution of the vowels, along with higher peak amplitude and zero-crossing rate due to the dynamic nature of happy speech.
# Neutral:
# The neutral tone represents normal, unemotional speech. It serves as a baseline for comparison with the other emotional tones. In neutral speech, the pitch and speech rate are generally stable, and the tone lacks noticeable fluctuations in intensity. Features such as RMS (Root Mean Square) and spectral centroid should reflect this baseline, with minimal variation.
# Sad:
# Sad speech tends to have a lower pitch, slower tempo, and softer volume. The emotional weight of sadness often brings a more monotone or subdued quality to speech, with less variation in pitch and a reduced RMS value. Spectral spread may also be narrower, indicating less energy in the higher frequency ranges. This tone could present more overlap with neutral speech in terms of spectral features, but the lower energy levels and slower pace will differentiate it.
# Angry:
# Angry speech is often marked by a loud and forceful tone, with higher intensity, rapid speech rate, and sharp variations in pitch. This emotional tone will likely exhibit higher values in peak amplitude and crest factor due to the increased vocal intensity. Additionally, zero-crossing rate may be higher, as rapid, forceful speech often involves abrupt changes in the waveform. The spectral features may also show more pronounced higher frequencies, as anger tends to amplify high-frequency energy, making it easier to distinguish from neutral and other emotional tones.

# %% [markdown]
# ### 1.3 - Justification
# 
# Why do you think this choice of vowels and conditions is interesting? Briefly justify your choice.
# 
# (2 marks)
# Wide Emotional Spectrum: These tones cover a broad range of emotions, from calm to intense, which allows for a diverse study of how emotions affect speech features like pitch, intensity, and tempo.
# 
# Common Emotional Categories: These are universally recognised emotions, commonly studied in speech research, making it easier to compare results with existing studies and ensuring relevance across different contexts.
# 
# Distinct Acoustic Features: Each emotion affects speech differently. For example, happy speech tends to have higher pitch and energy, while sad speech is lower and more monotonal. This variation provides rich data for feature extraction.
# 
# Real-World Applications: Emotional speech recognition is important for applications like voice assistants and customer service, where recognising emotional tones can improve user interaction and response quality.
# 
# Manageable Complexity: The four tones provide a balanced level of complexity, offering enough variety for meaningful analysis without being overwhelming.
# 
# 
# 
# 
# 
# 
# 

# %% [markdown]
# ### 1.4 - Recording conditions
# 
# How were the sounds recorded?
# 
# - Make a note of the environment (the room or location, what other sounds may have been in the environment)
# - Make a note of the equipment / tools used to record the sound
# - Make a note of the speakers
#     - You do not have to provide names, but you should indicate if all of the speech examples are from the same speaker, or from different speakers.
# 
# (4 marks)Environment:
# Quiet room: Minimal noise, no background interference.
# Equipment:
# Mobile microphone
# Speakers:
# all of the speech examples are from the same speaker,myself.

# %% [markdown]
# ### 1.5 - Dataset
# 
# - Provide the filenames of all files in the dataset.
# - Indicate how the filenames relate to the vowel and parameter settings.
# 
# (12 marks for the data existing; 4 marks for good filenames with explanation)
# a-neutral-1.wav a-neutral-2.wav a-happy-1.wav a-happy-2.wav a-sad-1.wav a-sad-2.wav a-angry-1.wav a-angry-2.wav
# e-neutral-1.wav e-neutral-2.wav e-happy-1.wav e-happy-2.wav e-sad-1.wav e-sad-2.wav e-angry-1.wav e-angry-2.wav
# i-neutral-1.wav i-neutral-2.wav i-happy-1.wav i-happy-2.wav i-sad-1.wav i-sad-2.wav i-angry-1.wav i-angry-2.wav
# u-neutral-1.wav u-neutral-2.wav u-happy-1.wav u-happy-2.wav u-sad-1.wav u-sad-2.wav u-angry-1.wav u-angry-2.wav

# %% [markdown]
# ## Section 2: 25 marks

# %%
import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="librosa")


import librosa
import numpy as np
import os

def load_audio(file_path):
    """
    Load an audio file.
    
    Parameters:
    - file_path (str): Path to the audio file.
    
    Returns:
    - y (ndarray): Audio time-series data.
    - sr (int): Sampling rate of the audio file.
    """
    try:
        y, sr = librosa.load(file_path, sr=None, )

    except Exception as e:
        print(f"Error loading file {file_path}: {e}")
        return None, None
    return y, sr

def compute_features(y, sr):
    """
    Compute six audio features for a given audio signal.
    
    Parameters:
    - y (ndarray): Audio signal.
    - sr (int): Sampling rate of the audio.
    
    Returns:
    - features (dict): Dictionary containing six computed features.
    """
    features = {
        "peak_amplitude": np.max(np.abs(y)),
        "rms": np.sqrt(np.mean(y**2)),
        "crest_factor": np.max(np.abs(y)) / np.sqrt(np.mean(y**2)),
        "zero_crossing_rate": librosa.feature.zero_crossing_rate(y)[0].mean(),
        "spectral_centroid": librosa.feature.spectral_centroid(y=y, sr=sr)[0].mean(),
        "spectral_spread": librosa.feature.spectral_bandwidth(y=y, sr=sr)[0].mean(),
    }
    return features

# Dataset directory
dataset_dir = r"C:\Users\Administrator\Desktop\coding" 
features_list = []

# Process each file in the dataset
for file_name in os.listdir(dataset_dir):
    if file_name.endswith(".wav"):
        file_path = os.path.join(dataset_dir, file_name)
        y, sr = load_audio(file_path)

        if y is None or sr is None:
            continue
        
        features = compute_features(y, sr)
        features["file_name"] = file_name
        features_list.append(features)

# Print features
for feature in features_list:
    print(feature)



# %%
import warnings
import librosa
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

warnings.filterwarnings("ignore", category=UserWarning, module="librosa")

def load_audio(file_path):
    try:
        y, sr = librosa.load(file_path, sr=None)
    except Exception as e:
        print(f"Error loading file {file_path}: {e}")
        return None, None
    return y, sr

# Computational feature
def compute_features(y, sr):
    features = {
        "peak_amplitude": np.max(np.abs(y)),
        "rms": np.sqrt(np.mean(y**2)),
        "crest_factor": np.max(np.abs(y)) / np.sqrt(np.mean(y**2)),
        "zero_crossing_rate": librosa.feature.zero_crossing_rate(y)[0].mean(),
        "spectral_centroid": librosa.feature.spectral_centroid(y=y, sr=sr)[0].mean(),
        "spectral_spread": librosa.feature.spectral_bandwidth(y=y, sr=sr)[0].mean(),
    }
    return features

# Data set path
dataset_dir = r"C:\Users\Administrator\Desktop\coding"  
features_list = []

# Iterate over all audio files in the data set and calculate the features
for file_name in os.listdir(dataset_dir):
    if file_name.endswith(".wav"):
        file_path = os.path.join(dataset_dir, file_name)
        y, sr = load_audio(file_path)
        
        if y is None or sr is None:
            continue
        
        features = compute_features(y, sr)
        features["file_name"] = file_name
        features_list.append(features)

# Convert the feature list to a DataFrame
df = pd.DataFrame(features_list)

# Select the feature pair to draw
feature_pairs = [
    ("peak_amplitude", "rms"),
    ("peak_amplitude", "crest_factor"),
    ("peak_amplitude", "zero_crossing_rate"),
    ("peak_amplitude", "spectral_centroid"),
    ("peak_amplitude", "spectral_spread"),
    ("rms", "crest_factor"),
    ("rms", "zero_crossing_rate"),
    ("rms", "spectral_centroid"),
    ("rms", "spectral_spread"),
    ("crest_factor", "zero_crossing_rate"),
    ("crest_factor", "spectral_centroid"),
    ("crest_factor", "spectral_spread"),
    ("zero_crossing_rate", "spectral_centroid"),
    ("zero_crossing_rate", "spectral_spread"),
    ("spectral_centroid", "spectral_spread")
]

# Set drawing style
sns.set(style="whitegrid")

# Traverse each pair of features and plot a scatter plot
for feature1, feature2 in feature_pairs:
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x=df[feature1], y=df[feature2], hue=df["file_name"], palette="tab20", s=100)
    
    # Add titles and labels
    plt.title(f"Scatter Plot: {feature1} vs {feature2}")
    plt.xlabel(feature1)
    plt.ylabel(feature2)
    
    # Display legend
    plt.legend(title="File Names", bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.show()


# %%
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Suppose df is a DataFrame that contains audio characteristics

df = pd.DataFrame(features_list)

# 1. Create a scatter plot colored by vowel category
plt.figure(figsize=(8, 6))
sns.scatterplot(x=df["spectral_centroid"], y=df["spectral_spread"], hue=df["file_name"].str.split("-").str[0], palette="Set2", s=100)

# Set the title and axis labels
plt.title("Vowel Categories: Spectral Centroid vs Spectral Spread")
plt.xlabel("Spectral Centroid")
plt.ylabel("Spectral Spread")

# Display legend
plt.legend(title="Vowel Categories", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


df = pd.DataFrame(features_list)

df['emotion'] = df['file_name'].str.split("-").str[1]

plt.figure(figsize=(8, 6))
sns.scatterplot(x=df["spectral_centroid"], y=df["spectral_spread"], hue=df["emotion"], palette="Set1", s=100)

plt.title("Emotional Tones: Spectral Centroid vs Spectral Spread")
plt.xlabel("Spectral Centroid")
plt.ylabel("Spectral Spread")

plt.legend(title="Emotional Tones", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()



# %% [markdown]
# ## Section 3: 15 marks
# 
# (Marks: 3 points each question)

# %%
### 3.1 - Differences between vowels

#Are the different vowel sounds well separated by the features? (This means: in a plot of two features, could you draw lines to separate the points for the different vowels?)Select two features: for example, select spectral_centroid and spectral_spread as features,and check the distribution of different vowels on these two features.Draw a scatter plot: Color the points according to the vowel category to see if there is a significant separation.Judge the degree of separation: If clear separation boundaries can be found in the figure or the points of different vowels can be separated by simple linear classification (such as a straight line), it means that these features can distinguish vowels well.

# %%


import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.DataFrame(features_list)


df['vowel'] = df['file_name'].str.split("-").str[0]


plt.figure(figsize=(8, 6))
sns.scatterplot(x=df["spectral_centroid"], y=df["spectral_spread"], hue=df["vowel"], palette="Set1", s=100)


plt.title("Vowel Separation: Spectral Centroid vs Spectral Spread")
plt.xlabel("Spectral Centroid")
plt.ylabel("Spectral Spread")

plt.legend(title="Vowel", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()



# %%
#The point distribution of vowels is chaotic and cannot be separated by a simple linear ]boundary, indicating that the difference between these features is not enough to distinguish vowels, and it is necessary to consider using more features or other methods (such as more complex classification methods such as support vector machines).

# %%

#3.2 - Differences between parameter levels¶
#Are the different parameter levels well separated by the features? (Could you draw lines toseparate the points for the different parameter levels?)Select two features: Select two features that reflect the level difference of the parameters,such as peak_amplitude and crest_factor.Plot a scatter plot: Color according to the parameter levels to see if there is a significant separation.Judging the degree of separation: If points with different parameter levels can be separated by a straight line or other classification boundary, it indicates that the feature can distinguish different parameter levels well.

# %%
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


df = pd.DataFrame(features_list)


df['emotion'] = df['file_name'].str.split("-").str[1]


plt.figure(figsize=(8, 6))
sns.scatterplot(x=df["peak_amplitude"], y=df["crest_factor"], hue=df["emotion"], palette="Set2", s=100)


plt.title("Parameter Level Separation: Peak Amplitude vs Crest Factor")
plt.xlabel("Peak Amplitude")
plt.ylabel("Crest Factor")


plt.legend(title="Emotion", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()


# %%
#There is a clear separation of points between different parameter levels (such as emotion) in the scatter plot, and a simple boundary (such as a straight line) can be used to separatedifferent categories, indicating that these two features can effectively distinguish different parameter levels.

# %%
#3.3 - Differences between repeated samples
#For each vowel-parameter setting, you recorded two samples (e.g., U-happy-1.wav and U-happy-2.wav). We hope that these repeated samples will lead to similar feature values.  Did you find this to be the case?Extract Duplicate samples: Select two samples per vowel - parameter setting.Calculate differences: For each pair of duplicate samples, compare their eigenvalue differences.Analysis difference: If the feature difference of most repeated samples is small, it indicates that the consistency between these repeated samples is good; If the difference is large, there may be variation and the duplicate sample is not stable enough.

# %%
import pandas as pd
import numpy as np


df = pd.DataFrame(features_list)


df['vowel_param'] = df['file_name'].str.extract(r'([a-zA-Z]+-[a-z]+)')


differences = []


for group, group_df in df.groupby('vowel_param'):
    if len(group_df) == 2:  
        diff = np.abs(group_df.iloc[0][['peak_amplitude', 'rms', 'crest_factor', 'zero_crossing_rate', 'spectral_centroid', 'spectral_spread']].values - 
                      group_df.iloc[1][['peak_amplitude', 'rms', 'crest_factor', 'zero_crossing_rate', 'spectral_centroid', 'spectral_spread']].values)
        differences.append(diff)


differences_df = pd.DataFrame(differences, columns=['peak_amplitude', 'rms', 'crest_factor', 'zero_crossing_rate', 'spectral_centroid', 'spectral_spread'])
print(differences_df)


average_differences = differences_df.mean()
print("Average differences between repeated samples:")
print(average_differences)


# %%
#Small differences in most of the features (for example, the average difference is close to 0)indicate good agreement between the repeated samples, suggesting that different recordings with the same vowel-parameter setting produce very similar features.


# %% [markdown]
# ### 3.4 - Best feature for separating vowels
# 
# Which feature is best at separating the vowel sounds? Does this make sense?

# %%
import seaborn as sns
import matplotlib.pyplot as plt


plt.figure(figsize=(10, 6))
sns.boxplot(x='vowel_param', y='spectral_centroid', data=df)
plt.title('Spectral Centroid for Different Vowels')
plt.xlabel('Vowel-Parameter')
plt.ylabel('Spectral Centroid')
plt.xticks(rotation=45)
plt.show()


# %%
plt.figure(figsize=(10, 6))
sns.boxplot(x='vowel_param', y='peak_amplitude', data=df)
plt.title('Peak Amplitude for Different Vowels')
plt.xlabel('Vowel-Parameter')
plt.ylabel('Peak Amplitude')
plt.xticks(rotation=45)
plt.show()


# %%
plt.figure(figsize=(10, 6))
sns.boxplot(x='vowel_param', y='rms', data=df)
plt.title('RMS for Different Vowels')
plt.xlabel('Vowel-Parameter')
plt.ylabel('RMS')
plt.xticks(rotation=45)
plt.show()


# %%
plt.figure(figsize=(10, 6))
sns.boxplot(x='vowel_param', y='crest_factor', data=df)
plt.title('Crest Factor for Different Vowels')
plt.xlabel('Vowel-Parameter')
plt.ylabel('Crest Factor')
plt.xticks(rotation=45)
plt.show()


# %%
plt.figure(figsize=(10, 6))
sns.boxplot(x='vowel_param', y='zero_crossing_rate', data=df)
plt.title('Zero Crossing Rate for Different Vowels')
plt.xlabel('Vowel-Parameter')
plt.ylabel('Zero Crossing Rate')
plt.xticks(rotation=45)
plt.show()


# %%
plt.figure(figsize=(10, 6))
sns.boxplot(x='vowel_param', y='spectral_spread', data=df)
plt.title('Spectral Spread for Different Vowels')
plt.xlabel('Vowel-Parameter')
plt.ylabel('Spectral Spread')
plt.xticks(rotation=45)
plt.show()


# %%
#From the above analysis, the most suitable feature to distinguish vowels is usually Spectral Centroid  and Spectral Spread . These two characteristics can better reflect the difference of different vowels in the spectrum, especially in the difference of sound quality, timbre and clarity. Therefore, if we want to choose the feature that is most suitable for distinguishing vowels, Spectral Centroid and Spectral Spread are the most suitable.

# %% [markdown]
# ### 3.5 - Best feature for separating levels
# 
# Which feature is best at separating the parameter levels? Does this make sense?

# %% [markdown]
# RMS It can clearly reflect the loudness and intensity of the audio, so it is very effective in distinguishing between emotional intensity changes (such as anger, happiness, sadness, etc.).
# Spectral Centroid The ability to reflect the "brightness" or high frequency distribution of audio is suitable for distinguishing between different emotions and timbre, especially in relation to the intensity of emotional states.

# %% [markdown]
# 
# <div style="padding: 10px; border: 2px solid black;">
#     
# **Academic honesty declaration**
# * [ Y] I declare that I have completed this assignment on my own.
#       
# \- Your Name He Yinghang
# </div>
# 
# 
# <div style="padding: 10px; border: 2px solid blue;">
#     
# Before uploading your submission to QMplus, make sure that (checklist):
# 
# * [ Y] Your name and QMUL ID are added at the top of this document.
# * [ Y] You have completed the "Academic honesty declaration" above, and inserted your name into it.
# * [ Y] All the figures and code are saved.
# * [ Y] Your audio files are all in the same folder as this notebook.
# * [ Y] You have compressed all files (this notebook and the 32 files in your audio dataset) into a Zip file and renamed it as [Your_Name]-[QMUL_ID]-Assignment.zip.
#     * For example, if I submitted a file it might be named `jordan_smith-1234567-Assignment.zip`
# 
# When these steps are all completed, you should upload your zip file to the module QMPlus page, in the Assessment tab.
# * **Deadline** to submit your assignment is **Wednesday, December 18th, 2024 (2024-12-18), at 23:59 Chinese Standard Time (UTC+8).**.
# 
# </div>
# 
# 

# %%
import os
audio_path = "./instrument_sounds"
filenames = ["Castanets.wav", "Celesta.wav", "ClarinetBb.wav",\
             "FluteNoVibe.wav", "FrenchHorn.wav", "Piano.wav",\
             "SaxTenorGrowls.wav", "VibraphoneHardMallet.wav", "ViolinNoVibe.wav"]

sounds = [soundfile.read(os.path.join(audio_path, filename)) for filename in filenames]

signals, sample_rates = zip(*sounds)

# Check that all the sample rates are equal, and define a global variable based on it.
sr = sample_rates[0]
print(sr)
assert np.all(sr == np.array(sample_rates))


# %%
# Digression:

# 'sounds' is a list, where every item is a tuple of (signal, sample_rate).
# It would be convenient to have separate lists of 'signals' and 'sample_rates'.

# The 'zip' function and the "*" operator are designed for this.
# This use of "*" is different from multiplication and exponentiation.
# It is for 'unpacking' lists and other iterable object.

# Here's a simple example that illustrates its use:

numbers = [1, 7, 4]
more_numbers = [*numbers, 9, 2]
print(more_numbers)

cities = ["Singapore", "Tokyo", "London"]
populations = [6, 13.9, 8.8]
countries = ["Singapore", "Japan", "UK"]
data_points = list(zip(cities, populations, countries))
print(data_points[1])

data_points = [*data_points, ("Toronto", 3, "Canada")]
_, new_populations, _ = zip(*data_points)
print(new_populations)

# %% [markdown]
# First, listen to all 9 sounds.

# %%
for i in range(9):
    print(f"{filenames[i][:-4]}:")
    display(Audio(signals[i], rate=sr))

# %% [markdown]
# <div style="background-color: pink;">
# 
# #### Group exercise
# 
# 1. Listen to the sounds.
# 
# 2. For each one, think of 2 or 3 words to describe it.
# 
# 3. After labelling each sound, decide on a way to group them into 3 similar clusters.
# 
# 4. After deciding on a grouping, discuss your grouping with your neighbour(s). Did you have the same groupings? Do you have the same justification for your groupings?
# 
# </div>

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# MY answers:
# 
# **Note**:
# 
# - What I hope you learned in the exercise is that there are many different words that can be used to describe sounds, and that how to group different sounds is subjective.
# - Accordingly, what's written below is not the "correct" answer, but only my personal response!
# 
# 
# | Sound | Two or three words | Group name |
# | --- | --- | --- |
# | Castanets | Percussive, hollow, flat  | A |
# | Celesta | Pure, percussive, resonant   | A   |
# | ClarinetBb | Bright, nasal, sharp   |  C  |
# | FluteNoVibe | Soft, breathy,   | B   |
# | FrenchHorn | Brassy, bright, muted   |  C  |
# | Piano | Percussive, bright, clean   | A   |
# | SaxTenorGrowls | Rough, buzzy   |  B  |
# | VibraphoneHardMallet | Pure, soft, percussive   |  A  |
# | ViolinNoVibe | Twangy, rough   |  B  |
# 
# </div>

# %% [markdown]
# If we plot the entire waveform of the sounds, some of their properties become clear.
# 
# If we plot the waveforms and zoom in on a narrow portion so we can see the shape of the steady-state wave, *other* properties of the sound are clear.
# 
# Finally, plotting the spectrum of each sound will reveal other properties.

# %%
# 1. Plot waveform of each wave

plt.figure(figsize=(10,6))
for i in range(9):
    plt.subplot(3,3,i+1)
    plt.plot(signals[i])
    plt.title(filenames[i][:-4])
    plt.ylim(-.4,.4)
plt.tight_layout()

# %%
#### EXERCISE
solution_block()

# 2. Plot all the waveforms, but zoom in on the x-axis of the plots to show 3 cycles of the waveform.

# You may have noticed that all the audio files have the same fundamental frequency.
# So, the size of the window you zoom to should be the same for each sound.

# YOUR WORK HERE

# - Plot waveform of each wave

plt.figure(figsize=(10,6))
for i in range(9):
    plt.subplot(3,3,i+1)
    plt.plot(signals[i])
    plt.title(filenames[i][:-4])
    x_min, x_max = 20000, 20422    # Find good values through trial and error
                                   # --- or by looking at spectrum (see below)
    plt.xlim(x_min, x_max)
    plt.ylim(-.3, .3)

plt.tight_layout()

# The resulting graph is legible for all the waveforms, except the Castanets.
# It's a noisy instrument and the waveform may not be harmonic,
# but we still want to see what it looks like clearly.

plt.subplot(3,3,1)
plt.ylim(-0.01,0.01)

# %%
solution_block()

# How to find the number of samples that is exactly 1 cycle of the wave?
# There's no problem doing it by trial and error — just narrow the range until it looks right.
# But if you want the exact answer, we need to find the fundamental frequency.
# To do that, we want to look at the spectrum.
# The 'Celesta' sound looks like a pure sinusoid, so it may be the easiest to look at.

sig_ind = 1
signal = signals[sig_ind]
filename = filenames[sig_ind]

# Get the complex magnitude spectrum, which gives the strength of each frequency component.
complex_magnitude = np.fft.rfft(signal)
magnitude = np.abs(complex_magnitude)
# Where is the maximum value in this spectrum?
max_bin = np.argmax(magnitude)
# What is the meaning of this bin? Use rfftfreq to get the bin centre frequencies:
bin_frequencies = np.fft.rfftfreq(len(signal), 1/sr)

plt.plot(bin_frequencies,magnitude)
plt.scatter(bin_frequencies[max_bin], magnitude[max_bin],c='r')

fundamental_frequency = bin_frequencies[max_bin]

print(f"Estimated fundamental frequency for {filename} is {fundamental_frequency} Hz")

period = 1/fundamental_frequency # unit: seconds
duration = int(period * sr * 3) # unit: samples

print(f"Therefore, to view 3 cycles of the waveform, you should view {duration} samples.")


# %% [markdown]
# <div style="background-color: pink;">
# 
# #### Exercise
# 
# 1. Based on the two views of the waveforms above (zoomed out and zoomed in), come up with other words to describe each sound, and decide on a way to group them.
# 
# 2. Discuss again with your neighbour(s). Did you notice the same waveform properties? Did you decide on the same groupings?
# 
# </div>

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# MY answers:
# 
# - Once again, the responses to this are purely subjective. I added an extra column to make it clear which view of the waveform I was responding to.
# - I hope that you recognised there are many different aspects to a sound that are worth describing, including:
#     
#     - Sudden or gradual onset
#     - Sharp (decaying immediately) or resonant (decaying gradually)
#     - Steady (sustained and stable) or wavering (sustained but unstable)
#     - Bright (lots of high-frequency content) or dark (more low-frequency content)
#     - Pure, smooth, rough or noisy (a pure tone is close to sinusoidal; the other words might indicate increasing amounts of noise or complexity)
# 
# | Sound | Zoomed-out descriptor | Zoomed-in descriptor | Group name |
# | --- | --- | --- | --- |
# | Castanets | sudden, sharp | noisy | A |
# | Celesta | resonant | pure     | D   |
# | ClarinetBb | steady | complex     | C   |
# | FluteNoVibe | wavering | smooth     | B   |
# | FrenchHorn | steady | smooth     |  C  |
# | Piano | resonant | rough     |  B  |
# | SaxTenorGrowls | steady | noisy     | C   |
# | VibraphoneHardMallet | resonant | pure     |  D  |
# | ViolinNoVibe | wavering | complex     |  B  |
# 
# </div>

# %% [markdown]
# When listening to individual sounds or looking at individual waveforms, we want to be able to describe the features of the sound in clear terms, and be sure that others understand what we mean, even if we are using qualitative words like "loud" and "soft".
# 
# In order to process large collections of sounds automatically, we also want to be able to describe characteristics of sounds with quantitative measurements. We call these measurements "features".
# 
# ### 1.2. Waveform features
# 
# Here are some important features of waveforms:
# 
# - **peak amplitude**
#     - the maximum value of the signal
# - **peak-to-peak amplitude**
#     - the maximum span of the signal (from maximum value to minimum value)
# - **RMS amplitude**
#     - RMS stands for "root mean square"
#     - it is calculated as the square root of the mean of the squares
#     - formula: $RMS = \sqrt{\frac{1}{N}(x[1]^2 + x[2]^2 + x[3]^2 + \dots + x[N]^2)}$
#     - approximates the mean absolute value of the signal
# - **crest factor**
#     - the ratio between the peak amplitude and the RMS amplitude
#     - indicates the "dynamic range" of the signal, since it measures how much the peak value resembles the average value
# - **peak-to-average power ratio (PAPR)**
#     - this is just the crest factor expressed in decibels!
#     - since the crest factor expresses a ratio between two values, we can express it instead in dB.
#     - when we compute dB for amplitude values (i.e., the 'raw' $y$ value), we use the formula $dB = 20 \log_{10} (\frac{A}{A_{ref}})$.
# - **zero-crossing rate (ZCR)**
#     - average rate at which the signal switches between positive and negative values

# %%
# PEAK AMPLITUDE

exercise_block()

# Question: which of these is the correct equation for peak amplitude?
# Comment out the incorrect ones so we can use the correct one later.

def peak_amplitude(signal):
    return max([np.max(signal), np.min(signal)])

def peak_amplitude(signal):
    return np.abs(np.max(signal))

def peak_amplitude(signal):
    return np.max(signal)

def peak_amplitude(signal):
    return np.max(np.abs(signal))

# %%
solution_block()

# The correct one is the last one:

def peak_amplitude(signal):
    return np.max(np.abs(signal))

# All of the other versions return the maximum positive value. What we need is the most EXTREME value
# (the most distant from 0), converted if necessary to a POSTIVE number.

# The celesta sound is an example:
signal = signals[0]
peak_amplitude_estimates = [
    max([np.max(signal), np.min(signal)]),
    np.abs(np.max(signal)),
    np.max(signal),
    np.max(np.abs(signal))
]
plt.plot(peak_amplitude_estimates)

# %%
# PEAK TO PEAK AMPLITUDE

def peak_to_peak_amplitude(signal):
    return np.max(signal) - np.min(signal)

# We rarely are interested in peak-to-peak amplitude, but it is used by some.

# %%
# RMS amplitude

exercise_block()

# Rearrange and indent the lines of code below to write the RMS function.

# assert type(signal) is np.ndarray
# def rms(signal):
# energy = np.sum(power)
# mean_square_error = energy / len(power)
# power = signal ** 2
# return rms
# rms = np.sqrt(mean_square_error)

# %%
solution_block()

def rms(signal):
    power = signal ** 2
    energy = np.sum(power)
    mean_square_error = energy / len(power)
    rms = np.sqrt(mean_square_error)
    return rms
    assert type(signal) is np.ndarray


# %%
# RMS test case

sr = 44100
test_signal = np.sin(2*np.pi*400*np.linspace(0,1,sr))
assert np.isclose(rms(test_signal), np.sin(np.pi/4))

exercise_block()
# This assertion will fail. Why?
# What can you change to make it pass?

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# *Question: This assertion will fail. Why?*
# 
# - RMS is an **approximation** of the true power, which for a sine wave will be sin(pi/4).
# - The approximation gets better as the sample rate increases and we sample more values.
# 
# *Question: What can you change to make it pass?*
# 
# - If we set the sample rate much higher, we will get a better approximation.
# - Setting SR = 4410000 works.
# </div>

# %%
# RMS test case
solution_block()

sr = 4410000
test_signal = np.sin(2*np.pi*400*np.linspace(0,1,sr))
assert np.isclose(rms(test_signal), np.sin(np.pi/4))

#   Alternatively, you could reduce the sensitivity of the np.isclose() function!

sr = 44100
test_signal = np.sin(2*np.pi*400*np.linspace(0,1,sr))
assert np.isclose(rms(test_signal), np.sin(np.pi/4), rtol=0.0001)
# The default value of rtol is 0.00001. Setting an error tolerance 10x bigger lets the assertion pass.

# %%
# CREST FACTOR

def crest_factor(signal):
    return peak_amplitude(signal) / rms(signal)

# PAPR

def papr(signal):
    peak_power = peak_amplitude(signal) ** 2
    average_power = rms(signal) ** 2
    papr = peak_power / average_power
    return papr

def papr_db(signal):
    papr_ratio = papr(signal)
    return 10 * np.log10(papr_ratio)

# %% [markdown]
# <div style="background-color: pink;">
# 
# Here are some reference values for the RMS, crest factor, and PAPR (in dB) for a variety of simple signals.
# 
# Verify that these values are accurate.
# 
# ![image.png](crest_factor_examples_wikipedia.jpg)
# 
# </div>

# %%
solution_block()

# Build our test signals:

sr = 40000
t = np.linspace(0,1,sr)
freq = 2
sinewave = np.sin(2*np.pi*freq*t)

test_signals = [
    ("dc", np.ones(1000)),
    ("sine", sinewave),
    ("fullwaverectified", np.abs(sinewave)),
    ("halfwaverectified", sinewave * (sinewave >= 0)),
    ("triangle", np.arcsin(sinewave) * 2 / np.pi),
    ("square", np.sign(sinewave))
]

# Plot to verify they look correct and are scaled correctly:

i = 0
plt.figure(figsize=(10,5))
for name,wave in test_signals:
    i += 1
    plt.subplot(2,3,i)
    plt.plot(wave)
    plt.title(name)
    plt.ylim(-1.1, 1.1)
    assert np.isclose(peak_amplitude(wave), 1, rtol=0.001)

plt.tight_layout()


# %%
solution_block()

# Expected table:
root2 = np.sqrt(2); root3 = np.sqrt(3)
expected_table_data = np.array([
    [1,1,0],
    [1/root2, root2, 3.01],
    [1/root2, root2, 3.01],
    [.5, 2, 6.02],
    [1/root3, root3, 4.775],
    [1, 1, 0]
])

# Calculate RMS, Crest Factor and PAPR for each signal:
obtained_data = np.zeros_like(expected_table_data)
for i, (name, waveform) in enumerate(test_signals):
    obtained_data[i,:] = rms(waveform), crest_factor(waveform), papr_db(waveform)

# Compare tables of data to verify they are approximately equal:
assert np.allclose(expected_table_data, obtained_data, atol=0.004)
# Note: we need a high tolerance here because the dB values are rounded to 2 decimal places.

# Visual comparison for fun!
plt.figure(figsize=(10,3))

plt.subplot(1,2,1)
plt.plot(expected_table_data)
plt.title("Expected values of RMS, CF and PAPR (dB)\nfor 6 waveforms")

plt.subplot(1,2,2)
plt.plot(obtained_data)
plt.title(f"Approximated values of RMS, CF and PAPR (dB)\nfor 6 waveforms ({sr} points)")

plt.tight_layout()

# %%
exercise_block()

# LOOK AT CREST FACTORS

# What kinds of wave forms have a high crest factor, and which have a lower crest factor?

# 1. Compute the crest factor for each of the 9 signals we loaded.
# 2. Make a 3x3 plot of the 9 waveforms, as above.
# 3. In each subplot, plot a horizontal line indicating the RMS value.
# 4. In each subplot, add the crest factor value into the title of the plot.


# %%
solution_block()

plt.figure(figsize=(10,6))
for i in range(9):
    plt.subplot(3,3,i+1)
    plt.plot(signals[i])

    # Get Crest factor:
    cf = crest_factor(signals[i])
    # Add to title:
    plt.title(f"{filenames[i][:-4]} (CF: {format(cf, '.2f')})")

    # Get peak amplitude:  (this wasn't part of the question, but it's nice to include)
    pa_index = np.argmax(np.abs(signals[i]))
    plt.scatter(pa_index, signals[i][pa_index], c="m")
    
    # Get RMS value:
    rms_value = rms(signals[i])
    # Plot a horizontal line along length of plot (set color to red for visibility)
    plt.hlines([rms_value, -rms_value], 0, len(signals[i]), color="r")
    plt.hlines([0], 0, len(signals[i]), color="black")
    # I added more horizontal lines for clarity
    # plt.ylim(0,1)
plt.tight_layout()

# As you can see, waveforms with sharper peaks have higher crest factors.

# %%
# ZERO CROSSING RATE

# ZCR can be measured by indexing into the signal cleverly and tallying how often
# adjacent values are opposite sign.

def zcr(signal):
    signal_sign = np.sign(signal)
    signal_flips = signal_sign[:-1] != signal_sign[1:]
    return np.sum(signal_flips) / len(signal)


# %%
# CALCULATE RMS AND ZCR FOR THE SOUNDS AND PLOT THEM

features = [(zcr(sig), rms(sig)) for sig in signals]
feat_x, feat_y = zip(*features)
plt.scatter(feat_x, feat_y)
for i in range(len(feat_x)):
    plt.text(feat_x[i]+.001, feat_y[i]+.001, s=filenames[i][:-4], rotation=45, fontsize=8)

plt.xlabel("ZCR")
plt.ylabel("RMS")
plt.title("2-dimensional feature space for instrument sounds")

# %%
exercise_block()

# Questions to consider:

# 1. How would you group the points into 3 groups, based on the scatter plot above?

# 2. Do the groups based on the plot match the groups you decided on earlier in the notebook?

# 3. Do you think this is a "fair" comparison of the sounds?

# 4. Try making different 2-D plots using other combinations of features:

# - crest factor
# - peak amplitude
# - rms
# - zcr

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# Here is a table showing my grouping choices in the first task (based on listening to the audio), the second task (based on visual inspection of the waveform) and this third task (grouping based on a scatter plot of 2 features):
# 
# | Sound | My grouping (audio) | My grouping (visual) | My grouping (features) |
# | --- | --- | --- | --- |
# | Castanets | A | A | A |
# | Celesta | A | D | B |
# | ClarinetBb | C | C | C |
# | FluteNoVibe | B | B | B |
# | FrenchHorn | C | C | B |
# | Piano | A | B | A |
# | SaxTenorGrowls | B | C | C |
# | VibraphoneHardMallet | A | D | B |
# | ViolinNoVibe | B | B | C |
# 
# Clearly, none of these groupings are the same as the others!
# 
# There are some commonalities:
# 
# - I always placed the Castanets, Clarinet, and Flute in different groups.
# - I always grouped Celesta and Vibraphone together
# 
# But many differences, such as:
# 
# - There are four sounds belonging to "percussive" instruments: Castanets, Celesta, Piano, Vibraphone.
#     - I put these all together based on listening (A,A,A,A)
#     - I split them into 3 groups based on waveform (A,D,B,D)
#     - I split them into 2 groups based on features (A,B,A,B)
# 
# Grouping them based on listening is hard: it requires lots of listening and re-listening, and I need to rely on memory and my subjective choice of words to group them.
# 
# Grouping based on waveforms is easier: I can put two waves side-by-side and compare their qualities. However, there are still so many different dimensions on which to compare two sounds, so the choice of groupings still feels subjective.
# 
# Grouping based on a single 2D plot feels easiest, like there is a "correct" answer. But the choice of features to use in a plot is somewhat arbitrary!
# 
# George Box is famous for his line, "All models are wrong, some are useful." Our methods for grouping sounds are all imperfect, but they are all useful and important too!
# 
# </div>

# %%
features = [
    list(zcr(sig) for sig in signals),
    list(rms(sig) for sig in signals),
    list(papr_db(sig) for sig in signals),   # PAPR_DB is crest factor expressed in DB
    list(peak_amplitude(sig) for sig in signals),
]

feat_names = ["RMS", "ZCR", "CF (DB)", "PA"]

# Create a list of all pairs of features to use:
choices = [(i,j) for i in range (0,3) for j in range(i+1,4)]

print(choices)

# Create all possible plots:

plt.figure(figsize=(12,7))
for plot_i in range(6):
    plt.subplot(2,3,plot_i + 1)
    i,j = choices[plot_i]
    plt.scatter(features[i], features[j])
    for k in range(len(features[i])):
        plt.text(features[i][k]+.001, features[j][k]+.001, s=filenames[k][:-4], rotation=45, fontsize=8)

    plt.xlabel(feat_names[i])
    plt.ylabel(feat_names[j])

plt.tight_layout()

# This exercise makes at least one thing clear: Castanets is an outlier with almost every choice of features — except RMS and ZCR!

# %% [markdown]
# ### 1.3. Normalisation
# 
# Sometimes we want to compare audio signals that were recorded in different environments.
# 
# However, this means comparing signals recorded with different equipment, in environments with different levels of ambient noise.
# 
# So, a common operation is to normalise signals to have the same peak amplitude, or the same RMS amplitude.

# %%
# NORMALISING BY AMPLITUDE OR RMS

exercise_block()

# 1. Create a function normalise_amp(signal, A) that returns a version of the signal with peak_amplitude A.

def normalise_amp(signal, A):
    # YOUR WORK HERE
    return


# 2. Create a function normalise_rms(signal, R) that returns a version of the signal with RMS R.

def normalise_rms(signal, R):
    # YOUR WORK HERE
    return


# # Double check that the output is as expected.
# # Note that the crest factor should be independent of any linear scaling!

# for signal in signals:
#     test_val = 1.234
#     assert np.isclose(peak_amplitude(normalise_amp(signal, test_val)), test_val)
#     assert np.isclose(rms(normalise_rms(signal, test_val)), test_val)
#     assert np.isclose(crest_factor(signal), crest_factor(normalise_rms(signal, test_val)))


# %%
# NORMALISING BY AMPLITUDE OR RMS

solution_block()

# 1. Create a function normalise_amp(signal, A) that returns a version of the signal with peak_amplitude A.

def normalise_amp(signal, A):
    return signal * A / peak_amplitude(signal)


# 2. Create a function normalise_rms(signal, R) that returns a version of the signal with RMS R.

def normalise_rms(signal, R):
    return signal * R / rms(signal)


# Double check that the output is as expected

for signal in signals:
    test_val = 1.234
    assert np.isclose(peak_amplitude(normalise_amp(signal, test_val)), test_val)
    assert np.isclose(rms(normalise_rms(signal, test_val)), test_val)
    assert np.isclose(crest_factor(signal), crest_factor(normalise_rms(signal, test_val)))


# %%
exercise_block()

# Create a plot of RMS vs ZCR using amplitude-normalised signals.

# Compare it to the previous plot of RMS vs ZCR using original signals.

# What differences do you notice?

# %%
solution_block()


# Make two plots. In the left one, we copy-paste the code from before:
plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
features = [(zcr(sig), rms(sig)) for sig in signals]
feat_x, feat_y = zip(*features)
plt.scatter(feat_x, feat_y)
for i in range(len(feat_x)):
    plt.text(feat_x[i]+.001, feat_y[i]+.001, s=filenames[i][:-4], rotation=45, fontsize=8)

plt.xlabel("ZCR")
plt.ylabel("RMS")
plt.title("2-dimensional feature space for instrument sounds")



# For the right plot, we peak-normalise the signals anad then plot feature values again:
plt.subplot(1,2,2)
signals_peak1 = [normalise_amp(sig, 1) for sig in signals]
signals_rms1 = [normalise_rms(sig, 1) for sig in signals]
features = [(zcr(sig), rms(sig)) for sig in signals_peak1]
feat_x, feat_y = zip(*features)
plt.scatter(feat_x, feat_y)
for i in range(len(feat_x)):
    plt.text(feat_x[i]+.001, feat_y[i]+.001, s=filenames[i][:-4], rotation=45, fontsize=8)

plt.xlabel("ZCR")
plt.ylabel("RMS")
plt.title("2-dimensional feature space for instrument sounds")

plt.tight_layout()


# Comparing the two plots:

# - All the RMS values are much higher after normalisation
# - The ZCR rates did not change at all after normalisation
# - With the updated RMS values, "Castanets" got further from the rest of the points
# - The ranking of the sounds by RMS (i.e., the order of greatest-to-least RMS value) changed after normalisation. E.g.:
#      - Vibraphone previously had the highest RMS, and saxophone was 4th from the bottom. After normalisation, they are tied for 2nd place.

# %% [markdown]
# ### 1.4. Spectral features
# 
# In the lab on Additive Synthesis (Lab 1), we saw that adding different components leads to different kinds of sounds.
# 
# So, it stands to reason that we can derive useful features for sounds by measuring properties of the spectrum.
# 
# First, let's retrieve code from a previous lab for calculating the spectrum, and plot the spectra for the 9 sounds.
# 
# Second, let's do the same exercise as before, grouping the sounds based on how the spectra look.
# 
# Finally, let's compute some spectral features, and then build a scatter plot of the signals based on those features, to see what groupings make sense there.

# %%
# Code to get magnitude spectrum

def spectrum_info_from_signal_reused(signal, sr):
    complex_spectrum = np.fft.rfft(signal)
    magnitude_spectrum = np.abs(complex_spectrum)
    phase = np.angle(complex_spectrum)
    frequencies = np.fft.rfftfreq(signal.shape[0], 1 / sr)
    return magnitude_spectrum, phase, frequencies


# %%
sr = 44100
spectra = []
for signal in signals:
    mag_spec, phase, freqs = spectrum_info_from_signal_reused(signal, sr)
    spectra.append(mag_spec)

for i in range(len(signals)):
    plt.subplot(3,3,i+1)
    plt.plot(freqs, spectra[i])

# OOOPS! This returns an error.
# Let's deal with it.

# %% [markdown]
# The sample rate was the same for every file --- we checked that at the start.
# 
# But the FFT functions also depend on the *length* of the audio files.
# We didn't check that these were identical. If they aren't, then we cannot 
# assume the same vector of frequency bins 'freqs' will work for each plot.
# 
# And there is a difference:

# %%
freq_values = [spectrum_info_from_signal_reused(signal, sr)[2] for signal in signals]
print([len(freq_vals) for freq_vals in freq_values])

# %% [markdown]
# There are a few ways to fix this:
# 
# 1. trim the audio files to all have the same length in samples
# 2. zero-pad the audio files to have the same length in samples
# 3. when calling the function 'np.fft.rfft', instead of using an N-point FFT where N is the length of the signal, use a fixed value — e.g., the sample rate, `sr`.
# 
# For now, we will use method 3. But the other operations (trimming and zero-padding) are important in other situations, and we may seem them again.

# %%
# Revised code for spectrum

def spectrum_info_from_signal(signal, sr):
    complex_spectrum = np.fft.rfft(signal, n=sr)
    magnitude_spectrum = np.abs(complex_spectrum)
    phase = np.angle(complex_spectrum)
    frequencies = np.fft.rfftfreq(sr, 1 / sr)
    return magnitude_spectrum[1:], phase[1:], frequencies[1:]


freq_values = [spectrum_info_from_signal(signal, sr)[2] for signal in signals]
for i in range(1,len(freq_values)):
    assert np.all(freq_values[i] == freq_values[0])


# %%
# Now we can plot the spectra!
plt.figure(figsize=(10,5))
sr = 44100
spectra = []
for signal in signals:
    mag_spec, phase, freqs = spectrum_info_from_signal(signal, sr)
    spectra.append(mag_spec)

for i in range(len(signals)):
    plt.subplot(3,3,i+1)
    plt.plot(freqs, spectra[i])
    plt.title(filenames[i][:-4])

plt.tight_layout()

# %%
solution_block()
plt.figure(figsize=(10,5))
for i in range(len(signals)):
    plt.subplot(3,3,i+1)
    plt.plot(freqs, spectra[i])

    # The plots in the previous cell are very zoomed-out.
    # Try using these commands to zoom in on the most relevant parts of the range.
    # (Decide for yourself what range is interesting to look at!)
    plt.xlim(10,10000)
    plt.ylim(.1,1000)
    # NB: these are not "Correct" answers --- it's subjective again!
    
    # Also, both axes are linearly scaled by default, but the perception of pitch
    # and of amplitude is logarithmic. Try making one or both of the axes logarithmic.
    # plt.xscale("log")
    plt.yscale("log")

plt.tight_layout()

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# Explore the plotting options in the previous block to visualise the spectra in different ways.
# 
# After exploring, choose a few words to describe each spectrum.
# 
# Then, try grouping the sounds. Feel free to group them into more (or less) than 3 clusters if needed.
# 
# Your answers:
# 
# | Sound | Two or three words | Group name |
# | --- | --- | --- |
# | Castanets | noisy, flat  | A |
# | Celesta | peaked, pure, concentrated   |  A  |
# | ClarinetBb | bright, harmonic   |  B  |
# | FluteNoVibe | dark, harmonic   | C   |
# | FrenchHorn | dark, harmonic   | C   |
# | Piano | bright, harmonic   | B   |
# | SaxTenorGrowls | broadband,    | B   |
# | VibraphoneHardMallet | peaked, pure   |  A  |
# | ViolinNoVibe | bright, harmonic   |  B  |
# 
# Some common words to describe the spectrum of a sound are:
# 
# - bright (lots of high-frequency content) vs. dark (opposite of bright)
#     - the difference between bright and dark might only be apparent in a log-log plot
# - harmonic (lots of regularly spaced peaks, indicating the harmonics of the fundamental frequency) vs. pure (energy concentrated on the fundamental)
# - peaked (energy focused on specific frequencies) vs. flat (a flat spectrum corresponds to white noise)
# 
# </div>

# %% [markdown]
# We will now compute the following features:
# 
# **Spectral centroid**
# 
# - the centre of mass of the spectrum
# - sounds with a high spectral centroid are described as "bright"
# - sounds with a low spectral centroid are described as "dark"
# 
# <div style="background-color:pink;">
# (THIS PART WAS UNCLEAR)
#     
# - centroid $ \mu_1 = \frac{\sum_{n=0}^{N-1} f(n) x(n)} {\sum_{n=0}^{N-1} x(n)}$ \
# where $x(n)$ represents magnitude of the $n^{th}$ bin, and $f(n)$ represents the center frequency of that bin.
# 
# </div>
# 
# **Spectral spread**
# 
# - a normal distribution is characterised by its mean and its standard deviation
# - the spectral centroid is like the mean: it indicates the "average" location of the spectrum
# - accordingly, the spectral spread is like the standard deviation of the spectrum around that mean
# - spread $ \mu_2 = \sqrt{ \frac{\sum_{n=0}^{N-1} (f(n) - \mu_1)^2 x(n) } {\sum_{n=0}^{N-1} x(n)} }$
# 
# These are just two of many, many features that have been proposed to characterise signals.
# 
# For a thorough description of these many other features, you can look up:
# 
# > "The Timbre Toolbox: Extracting audio descriptors from musical signals". Geoffroy Peeters, Bruno L. Giordano, Patrick Susini, Nicolas Misdariis and Stephen McAdams. 2011. *Journal of the Acoustical Society of America* 130 (5): 2902–2916.

# %% [markdown]
# <div style="background-color:honeydew;">
# 
# ### CORRECTION
# 
# I did not make it clear (because I didn't realise it was important) that $x(n)$ should be the magnitude of the $n^{th}$ bin of the **power spectrum**, not the magnitude spectrum that we have been using so far. Power is the square of the magnitude.
# 
# </div>

# %%
solution_block()

# CORRECTION 

# You can tell that the POWER spectrum is needed by computing the centroid of a sine wave,
# which should clearly return the sine wave's frequency.

# Make a 130-Hertz sine wave
freq = 130
dur = 5
sr = 44100
t = np.linspace(0,dur,int(sr*dur))
signal = np.sin(2*np.pi*freq*t)

# Compute complex and power spectra
complex_spectrum = np.fft.rfft(signal, n=sr)
magnitude_spectrum = np.abs(complex_spectrum)
power_spectrum = magnitude_spectrum ** 2
frequencies = np.fft.rfftfreq(sr, 1 / sr)

# Compute centroid using both versions of the spectrum
mag_centroid = (magnitude_spectrum * frequencies).sum() / magnitude_spectrum.sum()
power_centroid = (power_spectrum * frequencies).sum() / power_spectrum.sum()

# Which gets us the expected value of 130 Hz?
print(mag_centroid, np.isclose(freq, mag_centroid))
print(power_centroid, np.isclose(freq, power_centroid))

# %%
exercise_block()

# SPECTRAL FEATURE DESIGN

# Finish the functions below to compute the two features.
# The code for 'spectral centroid' is provided, but the exact commands are scrambled.


def spectral_centroid(spectrum, freq_bins):
    """
    Inputs:
    - spectrum (np.ndarray): the real-valued magnitude spectrum
    - freq_bins (np.ndarray): the centre frequency for each bin in spectrum
    """
    return (foo * foo).foo() / (foo.foo())

# Replace each instance of 'foo' with one of:
# - freq_bins
# - spectrum
# - sum


def spectral_spread(spectrum, freq_bins):
    # YOUR WORK HERE
    return


# %% [markdown]
# Once you have those functions, you can use the code below to generate a plot that looks like this one (exact values will be different!):
# 
# ![image.png](attachment:e632d058-e204-4860-b500-fde4b8975561.png)
# 

# %%
solution_block()

# Define the functions:

def spectral_centroid(power_spectrum, freq_bins):
    """
    Inputs:
    - spectrum (np.ndarray): the real-valued POWER spectrum
    - freq_bins (np.ndarray): the centre frequency for each bin in spectrum

    Output:
    - the centroid of the spectrum
    """
    return (freq_bins * power_spectrum).sum() / (power_spectrum.sum())


def spectral_spread(power_spectrum, freq_bins):
    """
    Inputs:
    - spectrum (np.ndarray): the real-valued POWER spectrum
    - freq_bins (np.ndarray): the centre frequency for each bin in spectrum

    Output:
    - the spread of the spectrum
    """
    centroid = spectral_centroid(power_spectrum, freq_bins)
    deviations_squared = (freq_bins - centroid) ** 2
    numerator = (deviations_squared * power_spectrum).sum()
    denominator = power_spectrum.sum()
    spread = np.sqrt( numerator / denominator )
    return spread


# %%
solution_block()

# Pick a signal from our list:
sig_ind = 8
signal = signals[sig_ind]
signame = filenames[sig_ind][:-4]

# Get magnitude and power spectra:
mag_spec, phase, freqs = spectrum_info_from_signal(signal, sr)
pow_spec = mag_spec ** 2

# Compute centroid and spread:
mu1 = spectral_centroid(pow_spec, freqs)
mu2 = spectral_spread(pow_spec, freqs)

# Build the plot:
plt.plot(freqs, pow_spec)
plt.vlines([mu1], 0, max(pow_spec), 'r', linestyles='solid')
plt.vlines([mu1-mu2, mu1+mu2], 0, max(pow_spec)/2, 'g', linestyles='dashdot')
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Frequency bin")
plt.ylabel("Power")
plt.title(f"Power spectrum of {signame} with centroid ({format(mu1, '.1f')} Hz) ± spread ({format(mu2, '.1f')} Hz)")

# NB: the plot looks different from the example image I prepared.
# This is because I was previously using the magnitude spectrum (incorrectly!)
# instead of the power spectrum.

# %%
exercise_block()

# 1. Compute spectral centroid and spectral spread for all the signals.

# 1a. Consider: should you use original, amplitude-normalised, or RMS-normalised signals?

# 2. Create a plot of centroid vs spread for the signals, and label the points.

# 3. How would you group the signals based on this plot?

# 3a. See whether / how the obvious groupings change if you plot:
#   - centroid vs RMS
#   - centroid vs ZCR
#   - spread vs RMS
#   - spread vs ZCR

# %%
solution_block()

# 1. Get features

n_sigs = len(signals)
centroids = np.zeros(n_sigs)
spreads = np.zeros(n_sigs)

for i in range(n_sigs):
    mag_spec, phase, freqs = spectrum_info_from_signal(signals[i], sr)
    pow_spec = mag_spec ** 2
    # Compute centroid and spread:
    centroids[i] = spectral_centroid(pow_spec, freqs)
    spreads[i] = spectral_spread(pow_spec, freqs)

# 1a. It does not matter: the amplitude of the signal should not affect the spectral content.

# 2. Create a scatter plot

plt.scatter(centroids, spreads)
plt.xlabel("Spectral centroid")
plt.ylabel("Spectral spread")

for i in range(n_sigs):
    plt.text(centroids[i]+.001, spreads[i]+.001, s=filenames[i][:-4], rotation=45*np.random.uniform(0,1), fontsize=8)
    # Some points were nearly on top of each other, so I added a random rotation between 0 and 30 degrees. :-)

plt.title("2-dimensional spectral feature space for instrument sounds")

plt.tight_layout()

# 3. Groupings are subjective, of course! But I might put Castanets in group C; Clarinet and Violin in group B; and the rest in group A.
#    Alternatively: Celesta and Vibraphone in group A; Piano, Flute, FrenchHorn and Sax in group B; and Clarinet, Violin and Castanets in group C.

# %%
solution_block()

# Get list of ZCR and RMS values
zcr_feat = [zcr(sig) for sig in signals]
rms_feat = [rms(sig) for sig in signals]
point_names = [filename[:-4] for filename in filenames]

# Turn our scatterplot code into a function so we can call it 4 times
def scatter_feats(feat1, feat2, name1, name2, point_names):
    plt.scatter(feat1, feat2)
    plt.xlabel(name1)
    plt.ylabel(name2)
    for i in range(len(point_names)):
        plt.text(feat1[i]+.001, feat2[i]+.001, s=point_names[i], rotation=45, fontsize=8)

# Make the plots:
#   - centroid vs RMS
#   - centroid vs ZCR
#   - spread vs RMS
#   - spread vs ZCR
plt.figure(figsize=(10,10))
plt.subplot(2,2,1)
scatter_feats(centroids, rms_feat, "Centroid", "RMS", point_names)
plt.subplot(2,2,2)
scatter_feats(centroids, zcr_feat, "Centroid", "ZCR", point_names)
plt.subplot(2,2,3)
scatter_feats(spreads, rms_feat, "Spread", "RMS", point_names)
plt.subplot(2,2,4)
scatter_feats(spreads, zcr_feat, "Spread", "ZCR", point_names)

plt.tight_layout()

# %% [markdown]
# 
# We have calculated several features, but they only offer a limited view of the characteristics of a sound. Have you noticed any aspects of sound that they *don't* capture closely?
# 

# %% [markdown]
# <div style="background-color: pink;">
# 
# 1. Think of some characteristic of sound that you would like to quantify.
# 2. Design a feature to capture it. Give your feature a name!
# 3. Test your feature on the sounds in this lab, or on some sound clips of your own choosing. Does the feature give a useful range of values? 
# 
# </div>

# %% [markdown]
# ### 2.1. Data science
# 
# Data science experiments often follow the following workflow:
# 
# - Formulate a problem.
#     - For example: "detect the language being spoken in audio clips".
# - Collect data.
#     - For language detection, you will need many clips from different speakers (probably of varying age and gender) of different languages. You will need to label each data point too.
# - Build a solution
#     - You need to build a model that can make predictions
#     - As input to the model, you might use "raw data"
#         - This is what's done in modern neural networks, but these systems demand enormous amounts of data and training time. We won't deal with that yet!
#     - If not using raw data, you will use features
#         - You might use features defined for other problems
#         - You might design features for your problem domain 
# - Evaluate its quality
#     - You need to assess how the model performs in order to know if it's doing anything useful!
#     - Evaluation should also compare your model with a simpler approach, called your baseline. Because why do something complicated (your proposed model) if a naive baseline does just as well?
# - Deploy the solution
# 
# The diagram below illustrates how after evaluating a result, you may choose to step back to any previous step:
# 
# - to the "build a solution" step, if you have an idea about how to refine the model;
# - to the "collect data" step if you realise your data are insufficient; e.g., they may have a hidden bias, or not have a representative sample of a case you realise is important;
# - to the "formulate a problem" step, if your analysis leads you to realise that you did not frame the problem correctly. You may need to narrow the scope, or broaden it!
# 
# ![image.png](attachment:af9b1e2b-e0db-4969-8454-765f865441f1.png)

# %% [markdown]
# <div style="background-color: pink;">
# 
# ### 2.2 Group exercise
# 
# Get into a group of 2–4 people. Let the number of people in your group be $P$.
# 
# #### 1. Define a classification problem.
# 
# - Pick a category of sounds that you want to be able to classify.
# - Define $K$ categories of interest. $K$ should be at least 3 but does not need to be any bigger!
# - Examples could be:
#     - which of 4 instruments is being played (trumpet, clarinet, oboe, french horn);
#     - which of 3 people is speaking (you, your friend, your sibling);
#     - which of 4 vowel sounds is being spoken (/a/, /e/, /o/, /u/);
#     - which of 3 natural sounds is present (wind, rain, birds chirping).
# 
# 
# #### 2. As a group, collect $5P$ recordings of each sound
# 
# - I.e., everyone in your group should collect 5 sounds of each category each.
#     - If you are $P=3$ people working on identifying $K=4$ different instrument sounds, then you each need to collect $N$ examples of each instrument, or $4 * 5 = 20$ examples each, or $60$ examples altogether.
# - Each example should be short: up to a few seconds long.
# - Depending on the problem your group has chosen, you might collect this data in different ways.
#     - If you are classifying vowel sounds, you might record yourselves making the sounds.
#     - If you are classifying natural sounds, you might find online videos that feature the sounds, and use Audacity to record a few seconds of the audio.
# 
# #### 3. Collect and label your recordings
# 
# - Export all the audio clips to individual `.wav` files, with consistent naming.
# - Create a `.csv` file or spreadsheet that contains the filenames and category labels for each sound
# 
# #### 4. Explore your dataset
# 
# - Load all of the signals into a Jupyter notebook
# - Calculate standard features for all signals
# - Visualise the data points using the features
#     - Based on your exploration, is there a clear strategy for classifying the signals?
#     - Is there some other feature that would help?
#     - Do you need to 'normalise' the data samples the ensure you can compare them fairly? You may need to adjust the length and the strength of the signals.
# 
# </div>

# %%
# YOUR WORK HERE

# %%
# 1. Define the problem

# %%
# 2. Describe how the data were collected

# %%
# 3. Load the data and annotations, and explain what the annotations mean.

# %%
# 4. Calculate features and visualise the data

# %% [markdown]
# #### Mini example
# 
# Here is a concrete example of what the above tasks might lead you to build.
# 
# I picked the task of "recognising fricative phonemes".
# 
# 1. Problem definition: categorise recordings of isolated phonemes as "voiced fricatives" or "unvoiced fricatives".
# 
# A little background:
# 
# - When we speak, we produce a sequence of discrete sounds that linguists call "phonemes". For example, the word "fifth" is said as a sequence of four sounds: "/f/ /i/ /f/ /th/". The /i/ is a vowel, and the other sounds are consonants.
# - Linguists have determined important categories of phonemes. For example, the group of unvoiced fricatives includes, in the English language:
#     - /s/ as in "sink"
#     - /f/ as in "find"
#     - /th/ as in "think"
#     - /sh/ as in "shut"
# - These have voiced equivalents:
#     - /z/ as in "zip"
#     - /v/ as in "vocal"
#     - /dth/ as in "these"
#     - /j/ as in "just"
# - You can confirm for yourself that, for example, "v" uses the same mouth position as "f", but with your voicebox active.
# 
# 2. Collect data:
#     - Using Audacity, I recorded myself saying each of the 8 consonants above.
#     - I said each one at regular volume, quietly, and loudly.
#     - I used the "Export Audio" > "Current selection" to quickly chop this into 24 separate recordings, and give each a useful filename.
#     - This resulted in 24 recordings. They are included with this notebook in the folder "fricatives".
# 
# ![image.png](attachment:44070ac4-6077-4691-8252-86e2c97432eb.png)
# 
# 3. Label data:
#     - I labeled the data when I saved the audio files.
#     - The phoneme is in the filename, and with some Python trickery (see below), I extract these labels into a usable list.
#         - Tip: use `glob` to find files in a directory
#         - Tip: use `os.path` methods to do common manipulations of file paths
# 
# 4. Explore data
#     - For each file, I load it and compute the RMS and spectral centroid.
#     - I plot RMS vs spectral centroid, colouring the points according to the category.
#     - Already, a trend seems to be emerging: unvoiced fricatives have much higher spectral centroid.

# %%
import glob
fricative_path = "./fricatives"
fricative_files = glob.glob(os.path.join(fricative_path, "*.wav"))

fricative_file_codes = [os.path.splitext(os.path.split(ff)[1])[0].split("-")[0] for ff in fricative_files]
voiced_codes = ["z", "j", "dth", "v"]
unvoiced_codes = ["s", "sh", "th", "f"]
labels = [ffcode in voiced_codes for ffcode in fricative_file_codes]
# The list 'labels' is True if the file is a voiced fricative, and False otherwise.
plot_colors = ["r" if lab else "b" for lab in labels ]
# Make points in the plot red for voiced and blue for unvoiced

# %%
audios = [soundfile.read(path) for path in fricative_files]
power_spectra = []
freq_bins = []
for audio, tmp_sr in audios:
    mag_spec, phase, freqs = spectrum_info_from_signal(audio, tmp_sr)
    power_spectra.append(mag_spec**2)   # NB: Changed mag to power spectrum
    freq_bins.append(freqs)


rms_values = [rms(audio[0]) for audio in audios]
centroids = [spectral_centroid(spectrum, fb) for (spectrum,fb) in zip(power_spectra, freq_bins)]

plt.scatter(rms_values, centroids, c=plot_colors)
plt.xlabel("RMS")
plt.ylabel("Spectral centroid")
plt.title("RMS vs spectral centroid for voiced (red) and unvoiced (blue) fricatives")

# %% [markdown]
# ### That's it!
# 
# Bravo on completing another notebook.
# 
# If you have any questions, please contact the lecturer (Jordan Smith) or the lab session leader (Bo Zhang).

# %%
set_background("honeydew")
sr = 10000
t = np.arange(0,100) / sr  # a 100-sample vector

signal1 = cosinewave(t, 520, 0, 1)
magspec1 = np.abs(np.fft.rfft(signal1))
signal2 = cosinewave(t, 530, 0, 1)
magspec2 = np.abs(np.fft.rfft(signal2))
signal3 = cosinewave(t, 540, 0, 1)
magspec3 = np.abs(np.fft.rfft(signal3))

plt.plot(np.array([magspec1, magspec2, magspec3]).transpose())
plt.title("100-point FFTs for 3 sinusoids of frequency 520, 530 and 540 Hz")

# If all you had was the 100-point FFT, it would be hard to tell the frequencies of the signals apart.

# %%
set_background("honeydew")
sr = 10000
t = np.arange(0,10000) / sr  # a 100-sample vector

signal1 = cosinewave(t, 520, 0, 1)
magspec1 = np.abs(np.fft.rfft(signal1))
signal2 = cosinewave(t, 530, 0, 1)
magspec2 = np.abs(np.fft.rfft(signal2))
signal3 = cosinewave(t, 540, 0, 1)
magspec3 = np.abs(np.fft.rfft(signal3))

plt.plot(np.array([magspec1, magspec2, magspec3]).transpose())
plt.title("10000-point FFTs for 3 sinusoids of frequency 520, 530 and 540 Hz")
plt.xlim(500,550)  # Zoom in on just a portion of the x-axis

# But if you have a 10000-point FFT, then you *can* resolve the frequency components!

# %% [markdown]
# ### Synthesis and analysis: Square wave
# 
# In Audacity, we generated square waves, triangle waves, sawtooth waves, and noise. Let's generate these again, and look at the spectrum of each.
# 
# The square wave oscillates between -1 and 1. If the period of the signal is $T$ seconds, then the signal should have value -1 for $T/2$ seconds and value +1 for $T/2$ seconds. The waveform should look like:

# %%
square_wave = [1] * 10 + [-1] * 10 + [1] * 10 + [-1] * 10
plt.stem(square_wave)

# %% [markdown]
# There are many ways to generate a wave like this. One of the simplest will be to start with a sine wave of the correct frequency, and derive a square wave from it.

# %%
# Generate a 200 Hz square wave

sr = 10000
duration = 1
t = np.linspace(0, duration, sr*duration, endpoint=False)

freq = 200
cosine_signal = np.cos(2*np.pi*freq*t)
square_signal = np.sign(cosine_signal)

plt.figure()
plt.plot(cosine_signal[:100])
plt.plot(square_signal[:100])
display(Audio(square_signal, rate=sr))

# %%
# Plot the spectrum

complex_spectrum = np.fft.rfft(square_signal)
magnitude_spectrum = np.abs(complex_spectrum)
phase = np.angle(complex_spectrum)
frequencies = np.arange(0, len(square_signal)//2+1)
plt.plot(frequencies, magnitude_spectrum)

# %% [markdown]
# You may notice a regular pattern to this spectrum!
# 
# - There is a peak value at the fundamental frequency, 200 Hz
# - There is a lesser peak at 600 Hz (3 times the fundamental)
# - There is a lesser peak at 1000 Hz (5 times the fundamental)
# - Peaks continue at 1400, 1800, 2200, ... or 7, 9 and 11 times the fundamental...
# 
# In fact, the square wave $x(t)$ can be defined as the sum of components:
# 
# ![image.png](attachment:ab52f2c2-3f7b-442e-9f9d-4df405dae17c.png)
# 
# In a complex tone, multiples of the fundamental frequency are called **harmonics**.

# %%
# We earlier wrote a function:

def sinewave(time_vector, freq, phase, amplitude):
    return amplitude * np.sin(2*np.pi*freq*time_vector + phase)


# Which made it easy to create complex sounds like:

signal = sinewave(t, 250, 0, 1) +\
         sinewave(t, 500, np.pi/2, 0.4) +\
         sinewave(t, 1030, np.pi/3, .3)

# Now, we can write a new function:

def squarewave(time_vector, freq, n_harmonics):
    """
    Generates a square wave at time instants in time_vector (in seconds),
    frequency freq (in hertz).

    The square wave is synthesised with the specified number of harmonics. (If only 1,
    the result is a sine wave.)
    """
    signal = np.zeros_like(time_vector)
    for k in range(1, n_harmonics+1):
        component = np.sin(2*np.pi*(2*k-1)*freq*time_vector) / (2*k-1)
        signal = signal + component
    return 4 * signal / np.pi

# %%
# We use the function to generate a 160 Hz square wave with any number of components:

n_harmonics = 5
freq = 160
sr = 10000
t = np.linspace(0,1,sr)
signal = squarewave(t, freq, n_harmonics)
    
plt.subplot(1,2,1)
plt.plot(t[:100],signal[:100])
display(Audio(signal, rate=sr))

complex_spectrum = np.fft.rfft(signal)
magnitude_spectrum = np.abs(complex_spectrum)
phase = np.angle(complex_spectrum)
frequencies = np.arange(0, len(signal)//2+1)
plt.subplot(1,2,2)
plt.plot(frequencies, magnitude_spectrum)

# %% [markdown]
# <div style="background-color:pink;">
# 
# **Exercise 5**
# 
# 1. Rerun the code above using different values for `n_harmonics`. How does the sound change?
#     - Be sure to try at least these values: [2, 5, 10, 14, 16, 20, 30, 50]
#     - What do you notice about the spectrum when you add more than 14 harmonics? What about when you add more than 30?
# 2. Rerun the code above using different values for `sr` and `freq`. What happens?
# 3. Share your observations with your neighbour. Do you have the same theory as to what's going on?
# 
# </div>

# %%
set_background("honeydew")

# You should notice the frequencies "wrap around" the maximum frequency value of 5000 Hz
# (which is half the sample rate of 10000 Hz).

# Let's turn the above code into a function so we can generate plots more easily:

def plot_with_n_harmonics(n_harmonics):
    freq = 160
    sr = 10000
    t = np.linspace(0,1,sr)
    signal = squarewave(t, freq, n_harmonics)
        
    plt.subplot(1,2,1)
    plt.plot(t[:100],signal[:100])
    display(Audio(signal, rate=sr))
    
    complex_spectrum = np.fft.rfft(signal)
    magnitude_spectrum = np.abs(complex_spectrum)
    phase = np.angle(complex_spectrum)
    frequencies = np.arange(0, len(signal)//2+1)
    plt.subplot(1,2,2)
    plt.plot(frequencies, magnitude_spectrum)


# %%
set_background("honeydew")

plot_with_n_harmonics(16)
# We've completely filled the x-axis with sine waves!

# %%
set_background("honeydew")

plot_with_n_harmonics(18)
# Notice the 17th and 18th harmonic can't fit on this plot. They appear to have 'bounced' off 
# the edge of the plot!

# %%
set_background("honeydew")

# We can adjust the view of the y-axis to get a clearer look:
plot_with_n_harmonics(18)
plt.ylim(0, 500)

# %%
set_background("honeydew")

plot_with_n_harmonics(31)
plt.ylim(0, 500)
# The 'bounced' harmonics keep marching leftward as we add them...

# %%
set_background("honeydew")
plot_with_n_harmonics(37)
plt.ylim(0, 500)
# ... until they reach the left axis, and then appear to 'bounce' rightward again!

# %% [markdown]
# <div style="background-color:honeydew;">
# 
# This is a phenomenon called 'aliasing', and it has a deep meaning.
# 
# We will unpack this in a future lab, but <a href="https://brianmcfee.net/dstbook-site/content/ch02-sampling/Aliasing.html">this website</a> has a good explanation you may be interested to read now.
# 
# </div>

# %%
set_background("honeydew")

# Also, note that the sound changed a lot as we added harmonics.

# At 5 harmonics, it had a warm, buzzy sound.
# At 16 harmonics, it sounded a bit harsher.
# At 37, the harshness was even stronger; it sounds like a crackle in the background.

freq = 160
sr = 10000
t = np.linspace(0,1,sr)
display(Audio(squarewave(t, freq, n_harmonics=5), rate=sr))
display(Audio(squarewave(t, freq, n_harmonics=16), rate=sr))
display(Audio(squarewave(t, freq, n_harmonics=37), rate=sr))


# %% [markdown]
# ### Synthesis and analysis: Triangle and Sawtooth waves
# 
# In the above section, we walked through a 3-stage synthesis, analysis and re-synthesis of the square wave.
# 
# 1. Synthesis: we implemented a hard-coded square wave according to the definition of the shape (oscillating between -1 and 1 at the frequency).
# 2. Analysis: we computed the spectrum of a synthesised square wave, and observed the pattern of harmonics.
# 3. Re-synthesis: using the formula for the harmonics, we made a new square wave synthesiser that sounded better, and which we had finer control over.
# 
# Your task in this section is to perform the same synthesis / analysis / re-synthesis tasks for the sawtooth wave and triangle wave.

# %% [markdown]
# Here are the 3 wave forms we are dealing with, all illustrated at 1 Hz:
# 
# Square and sine wave:
# 
# ![image.png](attachment:804742a7-5a1f-4c00-b943-74025235ca72.png)
# 
# Triangle:
# 
# ![image.png](attachment:7647c0bf-2780-4949-aeae-33841f25332d.png)
# 
# Sawtooth:
# 
# ![image.png](attachment:b9053cd5-a8dc-42af-844f-7fdeb893340a.png)
# 

# %% [markdown]
# <div style="background-color: pink;">
#     
# #### Triangle wave exercise
# 
# Whereas a square wave oscillated between -1 and 1 over the period, a triangle will ramp linearly from -1 up to +1 and back to -1 over the period.
# 
# 1. Define a function `draw_triangle` that draws a triangle wave, with a given input frequency and time vector.
# 2. Generate a triangle wave at a known frequency and plot the spectrum.
# 3. Inspect the spectrum and infer a formula for the harmonic components.
# 4. Use the formula to define a new function, `synth_triangle`, that synthesises a triangle wave with a given frequency.
# 
# </div>

# %%
set_background("honeydew")

##### 1. Define a function `draw_triangle` that draws a triangle wave, with a given input frequency
# and time vector.

# Hint: starting from a sine wave is always best!
# Hint: what would arcsin get you?

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# We used $sin(t)$ to turn a variable that was increasing linearly and monotonically (i.e., $t$ was always increasing at a fixed rate) into a variable that was oscillating sinusoidally.
# 
# If we then take $arcsin(sin(t))$, we will turn that variable back into a value that that varies linearly — but it will still be oscillating, because the output of $arcsin(\theta)$ is always wrapped into the range $(-\pi, \pi]$.
# 
# If we plot $arcsin(sin(t))$, we will find that we already have almost exactly what we want!
# 
# </div>

# %%
set_background("honeydew")

sr = 1300
t = np.linspace(0,1,sr)
freq = 5
sinewave = np.sin(2*np.pi*freq*t)
plt.plot(t, sinewave)
plt.plot(t, np.arcsin(sinewave))

# %%
set_background("honeydew")

# The only difference is that the maximum value seems to exceed 1. Let's find that value 
# so we can re-scale the function to a "unit" triangle:

max_val = np.arcsin(sinewave).max()
print(max_val)  # The scaling factor is arcsin(1) = pi/2.
triangle = np.arcsin(sinewave) / max_val
plt.plot(t, triangle)

# %%
set_background("honeydew")

# We can confidently write the function to draw a triangle wave now:

def draw_triangle(freq, t):
    return np.arcsin(np.sin(2*np.pi*freq*t)) / np.arcsin(1)

# Example: 1 second of a 150-Hz triangle function:

sr = 44100
t = np.linspace(0,1,sr)
plt.plot(draw_triangle(150, t))
display(Audio(draw_triangle(t, 150), rate=sr))

# %%
set_background("honeydew")

#### 2. Generate a triangle wave at a known frequency, and plot the spectrum.

# Let's draw a 200-Hertz triangle wave with sample rate 10000 Hz.
sr = 10000
t = np.linspace(0, 2, sr*2)
signal = draw_triangle(200, t)

complex_spectrum = np.fft.rfft(signal)
magnitude_spectrum = np.abs(complex_spectrum)
phase = np.angle(complex_spectrum)
frequencies = np.fft.rfftfreq(signal.shape[0], 1 / sr)

plt.plot(frequencies, magnitude_spectrum)

# %%
set_background("honeydew")
# Zoom in on the y-axis
plt.plot(frequencies, magnitude_spectrum)
plt.ylim(0, 1000)

# %%
set_background("honeydew")

#### 3. Inspect the spectrum and infer a formula for the harmonic components

# Like with the square wave, this appears to be a sum of the odd harmonics of the known fundamental.

# Recall that the vector 'frequencies' contains the labels for each component.
# We are interested in the value of 'magnitude_spectrum' at the given frequencies.

# If we want to see the magnitude at f=600 Hz, we can't just look at

print(f"600th bin value: {magnitude_spectrum[600]}")

# We need to look at:
print(f"bin value for 600 Hz: {magnitude_spectrum[frequencies == 600][0]}")

# Clearly, the second value matches what we see in the figure above!

# %%
set_background("honeydew")

# Let's look at the amplitude at all the odd harmonics of the signal.
# Since the fundamental frequency is 200 Hz, the odd harmonics are:
# 3*200 = 600
# 5*200 = 1000
# 7*200 = 1400
# etc.

# Look at the amplitude values near each harmonic:
harmonics = [3, 5, 7, 9, 11, 13, 15, 17, 19]
peak_values = [magnitude_spectrum[frequencies==200*k][0] for k in harmonics]
for h, pv in zip(harmonics, peak_values):
    print(f"Strength of harmonic  {h}: \t{pv}")

# %%
set_background("honeydew")
# We may also want to look at the phase at these values:
phase_values = [phase[frequencies==200*k] for k in harmonics]
for h, pv in zip(harmonics, phase_values):
    print(f"Phase of harmonic  {h}: \t{pv}")


# %%
set_background("honeydew")
# Based on the amplitudes, we know we are selecting only the odd harmonics again,
# but they are tapering off more quickly than with the square wave.

# Maybe we can add 1/k^2 as a scaling coefficient?
# Let's try that!

def synth_triangle_test1(time_vector, freq, n_harmonics):
    """
    Generates a triangle wave (?? we hope ??) at time instants in time_vector (in seconds),
    frequency freq (in hertz).

    The triangle wave is synthesised with the specified number of harmonics. (If only 1,
    the result is a sine wave.)
    """
    signal = np.zeros_like(time_vector)
    for k in range(1, n_harmonics+1):
        component = np.sin(2*np.pi*(2*k-1)*freq*time_vector) / (2*k-1) ** 2
        signal = signal + component
    return signal

plt.plot(synth_triangle_test1(np.linspace(0,0.1,100), 50, 6))

# %%
set_background("honeydew")
# This isn't bad... it's *somewhere* between a square and a sine wave, but still not quite right yet.
# Why not?
# Well... did we use the correct phase?
# Look back at the phase values. They tend to alternate between + and - values for the odd harmonics.
# So, let's add a (-1)^k term to introduce this fluctuation.

def synth_trianglewave_test2(time_vector, freq, n_harmonics):
    """
    Generates a triangle wave (?? we hope ??) at time instants in time_vector (in seconds),
    frequency freq (in hertz).

    The triangle wave is synthesised with the specified number of harmonics. (If only 1,
    the result is a sine wave.)
    """
    signal = np.zeros_like(time_vector)
    for k in range(1, n_harmonics+1):
        component = ((-1) ** k) * np.sin(2*np.pi*(2*k-1)*freq*time_vector) / (2*k-1) ** 2
        signal = signal + component
    return signal

plt.plot(synth_trianglewave_test2(np.linspace(0,0.1,100), 50, 6))

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# That's much better!
# 
# In fact, the additive synthesis formula for the triangle wave is not far off from that — only a scaling term is missing:
# 
# ![image.png](attachment:440c6857-bfed-408d-b4b9-2df65aa8f3ce.png)
# 
# where $n = 2i + 1$ so that we select only the odd harmonics: i.e., when $i = 2$, we add compute the $2*2+1 = 5th$ harmonic.
# 
# </div>

# %%
set_background("honeydew")

##### 4. Use that formula to define a new function, `synth_triangle`, that synthesises a triangle wave
# with a given frequency.

def synth_trianglewave(time_vector, freq, n_harmonics):
    """
    Generates a triangle wave at time instants in time_vector (in seconds),
    frequency freq (in hertz).

    The triangle wave is synthesised with the specified number of harmonics. (If only 1,
    the result is a sine wave.)
    """
    signal = np.zeros_like(time_vector)
    for i in range(0, n_harmonics):
        n = 2*i+1
        component = ((-1) ** i) * (n ** -2) * np.sin(2*np.pi*freq*n*time_vector)
        signal = signal + component
    return signal * 8 / (np.pi ** 2)

t = np.linspace(0,0.1,sr//4)
freq = 234
sr = 4000
triangle_signal = synth_trianglewave(t, freq, 5)
plt.subplot(1,2,1)
plt.plot(t, triangle_signal)
plt.title(f"Waveform of {freq} Hz triangle wave")
plt.subplot(1,2,2)
mag_spec = np.abs(np.fft.rfft(triangle_signal))
freq_bins = np.fft.rfftfreq(triangle_signal.shape[0], 1 / sr)
plt.plot(freq_bins, mag_spec)
plt.title(f"Spectrum of {freq} Hz triangle wave")
display(Audio(triangle_signal, rate=sr))

# %% [markdown]
# <div style="background-color: pink;">
# 
# #### Sawtooth wave exercise
# 
# A sawtooth wave ramps from -1 to +1 over one period.
# 
# 1. Define a function `draw_saw` that draws a sawtooth wave with given frequency.
# 2. Generate a saw wave and plot the spectrum.
# 3. Inspect the spectrum and infer the formula for the harmonics.
# 4. Create a new function, `synth_saw`, to synthesise sawtooth waves.
# 
# </div>

# %%
set_background("honeydew")

# We need a function that ramps from -1 (at the beginning of each period) to +1 (at the end of each period.
# We can do this using modulo:

freq = 5
sr = 1000
t = np.linspace(0,1,sr)
period = 1/freq
sawtooth = t % period
plt.plot(t, sawtooth)


# %%
set_background("honeydew")
# This has the right shape but the wrong vertical scale. We can fix this easily with a division and subtraction:

sawtooth = ((t % period)/period - 0.5)*2
plt.plot(sawtooth)

# %%
# 1. Define a function `draw_saw` that draws a sawtooth wave with given frequency.
set_background("honeydew")

def draw_saw(freq, t):
    period = 1.0 / freq
    return ((t % period)/period - 0.5)*2

# Example: 1 second of a 150-Hz saw function:

freq = 150
sr = 44100
t = np.linspace(0,1,sr)
plt.plot(draw_saw(freq, t))
display(Audio(draw_saw(freq, t), rate=sr))

# %%
# 2. Generate a saw wave and plot the spectrum.
set_background("honeydew")

freq = 200
sr = 10000
t = np.linspace(0, 2, sr*2)
signal = draw_saw(freq, t)

complex_spectrum = np.fft.rfft(signal)
magnitude_spectrum = np.abs(complex_spectrum)
phase = np.angle(complex_spectrum)
frequencies = np.fft.rfftfreq(signal.shape[0], 1 / sr)

plt.plot(frequencies, magnitude_spectrum)


# %%
# 3. Inspect the spectrum and infer the formula for the harmonics.
set_background("honeydew")

harmonics = range(1,10)
peak_values = [magnitude_spectrum[frequencies==freq*k] for k in harmonics]
phase_values = [phase[frequencies==freq*k] for k in harmonics]
max_p1 = max(peak_values)
for h, p1, p2 in zip(harmonics, peak_values, phase_values):
    print(f"Harmonic {h}: \t Relative strength {p1/max_p1}  \t Phase {p2}")

# - spectrum appears to contain all harmonics (even and odd)
# - harmonics appear to taper as 1/k (e.g., the 3rd harmonic has 1/3 the amplitude of the fundamental)
# - phase of harmonics appears to be pi/2 (but it drifts from there)

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# The formula for synthesising a sawtooth wave is:
# 
# ![image.png](attachment:6cd76a06-27f3-4873-82e6-3af5aeedac79.png)
# 
# where $a$ is the amplitude.
# 
# Note:
# 
# - the denominator is $k$, which corresponds to the $1/k$ intuition we had;
# - the minus sign in front of each term inverts the phase of each component, which corresponds to the ~$\pi/2$ phase offset we observed.
# 
# </div>

# %%
# 4. Create a new function, `synth_saw`, to synthesise sawtooth waves.
set_background("honeydew")

def synth_saw(time_vector, freq, n_harmonics):
    """
    Generates a sawtooth wave at time instants in time_vector (in seconds),
    frequency freq (in hertz).

    The sawtooth wave is synthesised with the specified number of harmonics. (If only 1,
    the result is a sine wave.)
    """
    sum_part = np.zeros_like(time_vector)
    for k in range(1, n_harmonics+1):
        component = (-1 ** k) * np.sin(2*np.pi*k*freq*time_vector) / k
        sum_part = sum_part + component
    signal = 0.5 - (1/np.pi) * sum_part
    return signal

freq = 200
sr = 5000
t = np.linspace(0,1,sr)
n_harmonics = 10
saw_signal = synth_saw(t, freq, n_harmonics)

plt.subplot(1,2,1)
plt.plot(t[:100], saw_signal[:100])
plt.title(f"Waveform of {freq} Hz sawtooth wave")

plt.subplot(1,2,2)
mag_spec = np.abs(np.fft.rfft(saw_signal))
freq_bins = np.fft.rfftfreq(saw_signal.shape[0], 1 / sr)
plt.plot(freq_bins, mag_spec)
plt.title(f"Spectrum of {freq} Hz sawtooth wave")
display(Audio(saw_signal, rate=sr))

# %% [markdown]
# <div style="background-color: pink;">
# 
# #### Noise exercise
# 
# We earlier used `np.random.rand` to generate "white noise". This is called white noise by analogy to "white light", which contains equal amounts of all frequencies of light.
# 
# Generate some white noise. Plot the spectrum. What does it contain? Can you synthesise "white noise" using sine waves?
# 
# </div>

# %%
set_background("honeydew")

sr = 44100
t = np.linspace(0, 1, sr)
noise = np.random.rand(sr)

plt.subplot(1,2,1)
plt.plot(t[:100], noise[:100])
plt.title(f"Waveform of noise")

plt.subplot(1,2,2)
mag_spec = np.abs(np.fft.rfft(noise))
freq_bins = np.fft.rfftfreq(noise.shape[0], 1 / sr)
plt.plot(freq_bins, mag_spec)
plt.title(f"Spectrum of white noise")
display(Audio(noise, rate=sr))

# %%
# The spectrum looks unusual — all the energy is in the first bin!
# That's because we made a signal with range (0, 1). I.e., if it's a sound wave, it's oscillating around the value 0.5.
# We need to make it oscillate around 0. This is called "removing the DC offset". (DC stands for 'direct current'.)
set_background("honeydew")

noise = np.random.rand(sr) - 0.5
plt.subplot(1,2,1)
plt.plot(t[:100], noise[:100])
plt.title(f"Waveform of noise")

plt.subplot(1,2,2)
mag_spec = np.abs(np.fft.rfft(noise))
freq_bins = np.fft.rfftfreq(noise.shape[0], 1 / sr)
plt.plot(freq_bins, mag_spec)
plt.title(f"Spectrum of white noise")
display(Audio(noise, rate=sr))

# %%
# The shape of the spectrum is clear now: it appears to contain all frequencies, in roughly equal proportions!
# Indeed, that is why it is called "white noise", by analogy to "white light",
set_background("honeydew")

# Using the np.random.rand function is a perfectly good way to synthesise noise. But could we generate it by summing "all" sine waves?

sr = 44100
t = np.linspace(0, 1, sr)
signal = np.zeros_like(t)

for i in range(100):
    # pick a random frequency:
    freq = np.random.uniform(low=20, high=20000)
    phase = np.random.uniform(low=-np.pi, high=np.pi)
    signal = signal + np.sin(2*np.pi*freq*t + phase)

plt.subplot(1,2,1)
plt.plot(signal)
plt.subplot(1,2,2)
mag_spec = np.abs(np.fft.rfft(signal))
freq_bins = np.fft.rfftfreq(signal.shape[0], 1 / sr)
plt.plot(freq_bins, mag_spec)
plt.title(f"Spectrum of white noise")
display(Audio(signal, rate=sr))

# %%
set_background("honeydew")
# That is sounding like noise, but also like a set of dissonant sine waves.
# If you add more and more components — increase 'range(100)' to 'range(5000)' or so —
# it will sound and look more and more like noise.

# %% [markdown]
# #### Duty cycle
# 
# A square wave spends 50% of the time at the maximum value, and 50% of the time at the minimum value.
# 
# The square wave is a specific case of a "pulse wave", which takes a max value D% of the time. D is known as the 'duty cycle'.
# 
# Here is a pulse wave with 80% duty cycle:
# 
# ![image.png](attachment:db642c94-c83a-4a7b-899b-2c0480562e84.png)
# 

# %% [markdown]
# <div style="background-color: pink">
# 
# **Exercise**
# 
# How does the spectrum of a pulse wave differ from a square wave?
# 
# </div>

# %%
# First we need to build a function to generate a pulse wave.
set_background("honeydew")

# We can use the same modulo trick from the sawtooth function, but now turn it into a logical value
# that says whether the time (within the current period) is greater than the duty cycle or not.
# We then scale (*2) and shift it (-1) as before.

def draw_pulse(freq, duty_cycle, t):
    period = 1.0 / freq
    return ((t % period)/period > duty_cycle)*2-1

# Draw a 5 Hz pulse with different duty cycles:
sr = 1000
t = np.linspace(0,1,sr)
plt.subplot(1,3,1)
plt.plot(draw_pulse(5, 0.5, t))
plt.subplot(1,3,2)
plt.plot(draw_pulse(5, 0.75, t))
plt.subplot(1,3,3)
plt.plot(draw_pulse(5, 0.9, t))

# %%
# Now let's look at the spectra for these different signals:
set_background("honeydew")

def compute_and_plot_spectrum(signal):
    mag_spec = np.abs(np.fft.rfft(signal))
    freq_bins = np.fft.rfftfreq(signal.shape[0], 1 / sr)
    plt.plot(freq_bins, mag_spec)

plt.subplot(1,3,1)
compute_and_plot_spectrum(draw_pulse(5, 0.5, t))
plt.subplot(1,3,2)
compute_and_plot_spectrum(draw_pulse(5, 0.75, t))
plt.subplot(1,3,3)
compute_and_plot_spectrum(draw_pulse(5, 0.9, t))

# %%
# Zoom in on the bottom left of the plot to see the patterns better:
set_background("honeydew")

plt.subplot(1,3,1)
compute_and_plot_spectrum(draw_pulse(5, 0.5, t))
plt.xlim(0,100)
plt.ylim(0,200)
plt.subplot(1,3,2)
compute_and_plot_spectrum(draw_pulse(5, 0.75, t))
plt.xlim(0,100)
plt.ylim(0,200)
plt.subplot(1,3,3)
compute_and_plot_spectrum(draw_pulse(5, 0.9, t))
plt.xlim(0,100)
plt.ylim(0,200)


# %% [markdown]
# <div style="background-color:honeydew;">
# 
# The spectrum is complicated! It's still a sum of harmonically-related components, 
# but they interact in chaotic ways.
# 
# In fact, any pulse wave can be considered the sum of two sawtooth waves, with
# one of the waves reversed. The phase offset between the two sawtooth waves
# determines the duty cycle.
# 
# Accordingly, changing the duty cycle also changes the quality of the sound a lot.
# They sound like different 'instruments', as different from each other as
# do the 'square', 'triangle' and 'sawtooth' waves.
# 
# </div>

# %%
# Listen to pulse waves with different duty cycles:
set_background("honeydew")

sr = 44100
t = np.linspace(0,1,sr)
print("Square wave")
display(Audio(draw_pulse(440, 0.5, t), rate=sr))
print("Pulse wave, 25% duty cycle")
display(Audio(draw_pulse(440, 0.25, t), rate=sr))
print("Pulse wave, 12.5% duty cycle")
display(Audio(draw_pulse(440, 0.125, t), rate=sr))

# %% [markdown]
# <div style="background-color: honeydew;">
# 
# Some trivia: on the original Nintendo Entertainment System, this was how different sounds were synthesised!
# 
# They didn't have enough memory available to save complex waveforms, so they could only generate a few different types of sound. They had 3 different 'instrument' sounds corresponding to pulse waves with 50%, 25% and 12.5% dute cycles.
# 
# If you are curious about how early video game systems generated sound, this is an area that many hobbyists are interested in, and you can find lots of details online!
# 
# But that is the end of this notebook. Thank you for exploring additive synthesis!
# 
# </div>

# %% [markdown]
# ## 


