import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.colors import Normalize

def plot_clustered_matrix(clustered_matrix, corr_mean_df, feature, dest_dir, save_pdf=True):
    size = len(clustered_matrix.columns)
    orig_matrix = clustered_matrix.copy()
    numeric_matrix = clustered_matrix.replace(r'\*', '', regex=True).astype(float).values

    # Masks
    upper_mask = np.tril(np.ones_like(numeric_matrix, dtype=bool), k=0)
    lower_mask = np.triu(np.ones_like(numeric_matrix, dtype=bool), k=0)

    # Values for color scaling
    upper_vals = numeric_matrix[np.triu(np.ones_like(numeric_matrix, dtype=bool), k=1)]
    lower_vals = numeric_matrix[np.tril(np.ones_like(numeric_matrix, dtype=bool), k=-1)]

    # Adaptive figure sizing
    fig_size = max(8, size*0.07)
    min_font = 1
    max_font = 10
    annot_font = min_font + (max_font - min_font) * np.exp(-size / 50)
    label_font = annot_font
    line_width = max(0.1, 2*8/size)

    fig, ax = plt.subplots(figsize=(fig_size, fig_size))

    # Upper triangle
    sns.heatmap(numeric_matrix, mask=upper_mask, cmap='coolwarm', annot=orig_matrix.values,
                fmt='', square=True, cbar=False, linewidths=line_width,
                annot_kws={"fontsize": annot_font}, ax=ax)

    cax_upper = fig.add_axes([0.92, 0.15, 0.03, 0.75])
    sm_upper = plt.cm.ScalarMappable(cmap='coolwarm',
                                     norm=Normalize(vmin=np.nanmin(upper_vals), vmax=np.nanmax(upper_vals)))
    sm_upper.set_array([])
    fig.colorbar(sm_upper, cax=cax_upper, label='FC Correlation Values')

    # Lower triangle
    sns.heatmap(numeric_matrix, mask=lower_mask, cmap='YlGnBu', annot=orig_matrix.values,
                fmt='', square=True, cbar=False, linewidths=line_width,
                annot_kws={"fontsize": annot_font}, ax=ax)

    # Left colorbar
    left_margin = max(0.15, 0.4 - 2/size)
    fig.subplots_adjust(left=left_margin)
    cax_lower = fig.add_axes([0, 0.15, 0.03, 0.75])
    sm_lower = plt.cm.ScalarMappable(cmap='YlGnBu',
                                     norm=Normalize(vmin=np.nanmin(lower_vals), vmax=np.nanmax(lower_vals)))
    sm_lower.set_array([])
    fig.colorbar(sm_lower, cax=cax_lower, label='Prediction t-values')

    ax.set_xticks(np.arange(size)+0.5)
    ax.set_yticks(np.arange(size)+0.5)
    ax.set_xticklabels(clustered_matrix.columns, fontsize=label_font, rotation=90)
    ax.set_yticklabels(clustered_matrix.index, fontsize=label_font)

    fig.suptitle(f"FC Predicting {feature}", fontsize=max(12, fig_size), y=0.95)

    if save_pdf:
        save_path = os.path.join(dest_dir, f'{feature}_cluster_results.pdf')
        fig.savefig(save_path, bbox_inches='tight')