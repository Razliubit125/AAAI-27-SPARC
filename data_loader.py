"""SPARC data loader interfaces."""
import os
from typing import Any, Dict, List, Tuple
import numpy as np
import scipy.io as sio
import scipy.sparse as sp
import torch
from torch.utils.data import Dataset, DataLoader

def _as_list(x):
    raise NotImplementedError('Pending release.')

def find_mat_file(cfg):
    raise NotImplementedError('Pending release.')

def _load_mat(path):
    raise NotImplementedError('Pending release.')

def _extract_views_from_cell(cell_array):
    raise NotImplementedError('Pending release.')

def _extract_views(data_dict, mat_key_X):
    raise NotImplementedError('Pending release.')

def _extract_labels(data_dict, label_key):
    raise NotImplementedError('Pending release.')

def _normalize_labels(labels):
    raise NotImplementedError('Pending release.')

def _standardize_view(x, eps=1e-12):
    raise NotImplementedError('Pending release.')

def _apply_transpose(views, need_transpose):
    raise NotImplementedError('Pending release.')

def _fix_orientation_if_needed(views, labels, auto_fix=True):
    raise NotImplementedError('Pending release.')

def _dense_size_mb(shape):
    raise NotImplementedError('Pending release.')

def _sparse_to_dense_or_reduce(x, cfg, view_idx):
    raise NotImplementedError('Pending release.')

def _materialize_views(views, cfg):
    raise NotImplementedError('Pending release.')

def _apply_view_indices(views, cfg):
    raise NotImplementedError('Pending release.')

def _load_reuters_dim10(data_dict, cfg, path):
    raise NotImplementedError('Pending release.')

def load_mat_views(cfg):
    raise NotImplementedError('Pending release.')

def split_anchor_non_anchor(n_samples, align_rate, rng):
    raise NotImplementedError('Pending release.')

def build_missing_mask(n_samples, n_views, anchor_ids, non_anchor_ids, complete_rate, cfg, rng):
    raise NotImplementedError('Pending release.')

def build_observed_views(views, labels, mask, anchor_ids, non_anchor_ids, rng):
    raise NotImplementedError('Pending release.')

def build_anchor_dict(anchor_ids, global_ids_per_view):
    raise NotImplementedError('Pending release.')

def compute_protocol_stats(mask, anchor_ids, non_anchor_ids, complete_non_ids, incomplete_non_ids):
    raise NotImplementedError('Pending release.')

def build_protocol(views, labels, cfg):
    raise NotImplementedError('Pending release.')

class ViewDataset(Dataset):

    def __init__(self, features, labels, global_ids):
        raise NotImplementedError('Pending release.')

    def __len__(self):
        raise NotImplementedError('Pending release.')

    def __getitem__(self, idx):
        raise NotImplementedError('Pending release.')

def build_dataloaders(data, cfg):
    raise NotImplementedError('Pending release.')

def build_estep_tensors(data, device):
    raise NotImplementedError('Pending release.')

def get_data(cfg, device=None):
    raise NotImplementedError('Pending release.')
