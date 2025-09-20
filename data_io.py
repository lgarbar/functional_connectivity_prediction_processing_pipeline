import pandas as pd
import glob
from config import DEST_DIR, A_M_NUMBER_PATH, CPCST_PATH, MEDIAN_FD_PATH, MRI_CORR_DIR

def load_a_m_number():
    return pd.read_csv(A_M_NUMBER_PATH)

def load_cpcst():
    df = pd.read_csv(CPCST_PATH, index_col=[0])
    return df

def load_median_fd(threshold=0.2):
    df = pd.read_csv(MEDIAN_FD_PATH, index_col=[0])
    df = df[df['median_fd'] < threshold]
    df['Participant'] = df['Participant'].apply(lambda ptp: ptp.split('-')[1])
    return df['Participant'].values

def list_mri_corr_files(ptps):
    files = glob.glob(f'{MRI_CORR_DIR}/*.tsv')
    return [f for f in files if any(a_num in f for a_num in ptps)]