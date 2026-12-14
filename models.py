"""SPARC models interfaces."""
import math
from typing import Dict, List, Tuple
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

class ViewEncoder(nn.Module):

    def __init__(self, input_dim, hidden_dims, latent_dim, dropout=0.0, use_batchnorm=True, activation='relu'):
        raise NotImplementedError('Pending release.')

    def _init_weights(self):
        raise NotImplementedError('Pending release.')

    def forward(self, x):
        raise NotImplementedError('Pending release.')

def entropy(prob, eps=1e-12):
    raise NotImplementedError('Pending release.')

def js_divergence(p, q, eps=1e-12):
    raise NotImplementedError('Pending release.')

def spherical_kmeans(x, n_clusters, max_iter=100, seed=42, tol=1e-05):
    raise NotImplementedError('Pending release.')

class SPARC(nn.Module):

    def __init__(self, feature_dims, n_clusters, cfg):
        raise NotImplementedError('Pending release.')

    def get_prototypes(self):
        raise NotImplementedError('Pending release.')

    def encode_view(self, view_id, x):
        raise NotImplementedError('Pending release.')

    def encode_all(self, x_list):
        raise NotImplementedError('Pending release.')

    def semantic_posterior(self, z, detach_prototypes=False):
        raise NotImplementedError('Pending release.')

    def semantic_posterior_all(self, z_list):
        raise NotImplementedError('Pending release.')

    def anchor_alignment_loss(self, x_list, anchors, anchor_gids=None):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def initialize_prototypes(self, x_list, anchors: Dict[int, List[Tuple[int, int]]], seed=42):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def compute_topk_neighbors(self, z, chunk_size=1024):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def structure_signature(self, q, neighbors):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def compute_relation_max_pair(self, q_a, r_a, q_b, r_b, chunk_size=512):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def compute_relation_max_all(self, q_list, r_list):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def compute_anchor_uncertainty(self, q_list, anchors):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def compute_uncertainty(self, q_list, rel_max, anchors):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def run_estep(self, x_list, anchors):
        raise NotImplementedError('Pending release.')

    def prototype_separation_loss(self):
        raise NotImplementedError('Pending release.')

    def forward_mstep_batch(self, view_id, x, local_idx, q_cache, u_cache):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def update_prototypes(self, cache):
        raise NotImplementedError('Pending release.')

    @torch.no_grad()
    def predict(self, x_list):
        raise NotImplementedError('Pending release.')
