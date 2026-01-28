import numpy as np
import librosa
from scipy import signal

def compute_stft(audio, sr, n_fft: int = None, hop_length: int = None):
    """
    compute a short-time fourier transform on the audio data to get the frequency spectrum

    turns raw audio data into a "spectrogram"

    n_fft (int): FFT size; number of samples used to calculate each FFT (considered equivalent to 'window_size')

    hop_length (int): number of samples the window slides over each time (step size)
    
    """
    if n_fft is None:
        #window_len_s = 0.5
        #window_samples = int(window_len_s * sr)
        fft_window_size = 1024
    else:
        fft_window_size=n_fft

    if hop_length is None:
        hop_length = fft_window_size + (fft_window_size // 2)

    frequencies, times, stft = signal.stft(audio, fs=sr, 
                                           window="hamming",
                                           nperseg=fft_window_size,
                                           noverlap=fft_window_size - hop_length,
                                           padded=True,
                                           return_onesided=True
                                           #noverlap=window_size // 2,
                                           )

    magnitude = np.abs(stft)

    return frequencies, times, magnitude

def preprocess_audio(audio_path, sr = 11_025):
    """
    returns `(audio, sr)`

    Common resampling rates: 11025 Hz, 44100 Hz
    """
    # uses a low pass filter to filter the higher frequencies to avoid aliasing (Nyquist-Shannon)
    # then takes sequential samples of size 4 and keeps the first of each ("decimate")
    audio, sr = librosa.load(audio_path, sr=sr)

    return audio, sr

def add_noise(audio, noise_weight: float = 0.5):

    def peak_normalize(x):
        # Normalize the audio to be within the range [-1, 1]
        return x / np.max(np.abs(x))

    noise = np.random.normal(0, 1, audio.shape[0])
    noise = np.cumsum(noise)
    noise = peak_normalize(noise)

    audio_with_noise = (audio + noise*noise_weight)
    return peak_normalize(audio_with_noise)

def create_samples(audio_path: str, sr: int = None, n_samples: int = 5, n_seconds: int = 5, seed=1):
    audio, sr = preprocess_audio(audio_path, sr)
    samples = []
    window_size = n_seconds * sr
    if len(audio) < window_size:
        raise ValueError(f"{audio_path}: could not create samples of length {n_seconds} sec")
    max_start_idx = len(audio) - window_size - 1

    np.random.seed(seed)
    start_indices = np.random.randint(0, max_start_idx, size=n_samples)
    for start_idx in start_indices:
        sample = audio[start_idx:start_idx + window_size]
        samples.append(sample)
    return samples
