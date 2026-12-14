"""SPARC visualization interfaces."""
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from scipy.optimize import linear_sum_assignment
from sklearn.manifold import TSNE

def _align_cluster_labels(y_true, y_pred):
    raise NotImplementedError('Pending release.')

def _set_paper_style():
    raise NotImplementedError('Pending release.')

def get_palette(n):
    raise NotImplementedError('Pending release.')

def _mark_prototype_updates(ax, df):
    raise NotImplementedError('Pending release.')

def plot_loss_curve(csv_path, save_path):
    raise NotImplementedError('Pending release.')

def plot_metrics_curve(csv_path, save_path):
    raise NotImplementedError('Pending release.')

def _subsample_indices(labels, max_points, seed=42):
    raise NotImplementedError('Pending release.')

def plot_tsne_gt_pred(embeddings, labels_true, labels_pred, prototypes, save_path, cfg=None):
    raise NotImplementedError('Pending release.')

def plot_reliability_bins(reliability, y_true, y_pred, subset_mask, subset_name, csv_path, figure_prefix, n_bins=5):
    raise NotImplementedError('Pending release.')

def visualize_run_outputs(output_dir, epoch_csv_path, eval_outputs, prototypes, cfg):
    raise NotImplementedError('Pending release.')
