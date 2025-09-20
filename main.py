from config import DEST_DIR
from data_io import load_a_m_number, load_cpcst, load_median_fd, list_mri_corr_files
from processing import compute_edge_data, merge_behavioral, generate_pred_df, cluster_pred_df
from visualization import plot_clustered_matrix
import os
import itertools

# ---------------------
# Load data
# ---------------------
a_m_number_df = load_a_m_number()
cpcst_df = load_cpcst()
ptps = load_median_fd()
mri_corr_list = list_mri_corr_files(ptps)

network_names = pd.read_csv(f'{DEST_DIR}/*Networks*.csv', index_col=0)['Network Abbreviation'].values
edge_labels = [f"{i}_{j}" for i, j in itertools.combinations(network_names, 2)]

# ---------------------
# Compute edges and merge
# ---------------------
edge_data = compute_edge_data(mri_corr_list, network_names)
merged_data = merge_behavioral(edge_data, a_m_number_df, cpcst_df)

behav_cols = [col for col in cpcst_df.columns if col != 'participant']

# ---------------------
# Process each behavioral feature
# ---------------------
for feature in behav_cols:
    print(f"Processing feature: {feature}")

    # Generate prediction matrix (with t-values as annotations)
    pred_df = generate_pred_df(feature, merged_data, network_names, edge_labels)

    # Clean numeric values for clustering
    pred_df_clean = pred_df.replace(r'\*', '', regex=True).astype(float)

    # Cluster the prediction matrix
    clustered_matrix = cluster_pred_df(pred_df_clean)

    # Fill upper triangle with correlation means (optional)
    corr_mean_df = edge_data[edge_labels].mean()
    for row_ind, row_net in enumerate(clustered_matrix.index):
        for col_ind, col_net in enumerate(clustered_matrix.columns):
            if row_ind < col_ind:
                edge_label = f'{row_net}_{col_net}'
                edge_label = edge_label if edge_label in corr_mean_df.keys() else f'{col_net}_{row_net}'
                clustered_matrix.iloc[row_ind, col_ind] = round(corr_mean_df[edge_label], 3)
    clustered_matrix = clustered_matrix.astype(str)

    # Save parquet file for downstream processing
    save_path = os.path.join(DEST_DIR, f'{feature}_cluster_results.parquet')
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    clustered_matrix.to_parquet(save_path, engine='fastparquet')

    # Plot heatmap figure
    plot_clustered_matrix(clustered_matrix, corr_mean_df, feature, DEST_DIR)

    print(f"Finished feature: {feature}\n")
