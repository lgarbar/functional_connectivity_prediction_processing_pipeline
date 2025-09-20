import os

# ---------------------
# Environment
# ---------------------
os.environ["OMP_NUM_THREADS"] = "2"
os.environ["OPENBLAS_NUM_THREADS"] = "2"
os.environ["MKL_NUM_THREADS"] = "2"
os.environ["NUMEXPR_NUM_THREADS"] = "2"
os.environ["VECLIB_MAXIMUM_THREADS"] = "2"
os.environ["BLIS_NUM_THREADS"] = "2"

# ---------------------
# Directories
# ---------------------
FLDR_TYPE = 'Yeo7'
DEST_DIR = os.path.expanduser(f'~/Desktop/rest_corr_cluster_results/{FLDR_TYPE}')
os.makedirs(DEST_DIR, exist_ok=True)

# ---------------------
# File paths
# ---------------------
A_M_NUMBER_PATH = os.path.join(DEST_DIR, 'a_m_number_id.csv')
CPCST_PATH = os.path.join(DEST_DIR, 'calcst_cpcst_data.csv')
MEDIAN_FD_PATH = os.path.join(DEST_DIR, 'median_fd.csv')
MRI_CORR_DIR = '/Users/danielgarcia-barnett/Desktop/fMRI_fd_data/rest/corr_data/Yeo/7_network'