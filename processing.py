import pandas as pd
import numpy as np
from scipy.cluster import hierarchy
from statsmodels.formula.api import smf
from itertools import combinations

def compute_edge_data(mri_corr_list, network_names):
    edge_labels = [f"{i}_{j}" for i, j in combinations(network_names, 2)]
    all_data = []

    for corr_fname in mri_corr_list:
        a_num = corr_fname.split('/')[-1].split('_')[0].split('-')[1]

        corr_df = pd.read_csv(corr_fname, sep='\t')
        corr_df = corr_df.reindex(range(len(corr_df)+1)).shift(1)
        corr_df.iloc[0] = corr_df.columns
        corr_df.columns = network_names
        corr_df.index = network_names
        corr_df = corr_df.apply(pd.to_numeric).round(6)

        fc_vector = corr_df.where(np.triu(np.ones(corr_df.shape), k=1).astype(bool)).stack().values
        all_data.append([a_num] + list(fc_vector))

    return pd.DataFrame(all_data, columns=['a_number'] + edge_labels)

def merge_behavioral(edge_data, a_m_number_df, cpcst_df):
    corr_df = pd.merge(a_m_number_df, edge_data, on='a_number').drop(columns=['a_number']).rename(columns={'ursi':'participant'})
    merged = pd.merge(cpcst_df, corr_df, on='participant')
    return merged

def generate_pred_df(feature, merged_data, network_names, edge_labels):
    pred_df = pd.DataFrame('', index=network_names, columns=network_names)
    np.fill_diagonal(pred_df.values, 1)

    for fc_edge in edge_labels:
        model = smf.ols(f'{feature} ~ {fc_edge}', data=merged_data).fit()
        t, p = np.round(model.tvalues[fc_edge], 3), model.pvalues[fc_edge]

        t_fmt = (f'{t}***' if p < 0.001 else 
                 f'{t}**' if p < 0.01 else 
                 f'{t}*' if p < 0.05 else 
                 f'{t}')
        net1, net2 = fc_edge.split('_')
        pred_df.loc[net1, net2] = t_fmt
        pred_df.loc[net2, net1] = t_fmt

    return pred_df

def cluster_pred_df(pred_df_clean):
    linkage = hierarchy.linkage(pred_df_clean.astype(float), method='average')
    indices = hierarchy.dendrogram(linkage, no_plot=True)['leaves']
    return pred_df_clean.iloc[indices, indices]