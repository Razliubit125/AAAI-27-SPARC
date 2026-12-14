"""SPARC train interfaces."""
import os
import sys
import time
import math
import numpy as np
import torch
import torch.nn.functional as F
from data_loader import get_data
from models import SPARC
from utils import Logger, AverageMeter, init_csv, append_csv, save_json, save_yaml, save_checkpoint, compute_metrics, format_metrics, set_seed, ensure_dir
from visualization import visualize_run_outputs

def build_device(cfg):
    raise NotImplementedError('Pending release.')

def move_batch_to_device(batch, device):
    raise NotImplementedError('Pending release.')

def _build_anchor_batches(anchors, batch_size, rng):
    raise NotImplementedError('Pending release.')

def anchor_contrastive_loss(z, labels, temperature=0.5):
    raise NotImplementedError('Pending release.')

def warmup_encoders(model, x_list, anchors, cfg, device):
    raise NotImplementedError('Pending release.')

def train_one_epoch(model, loaders, optimizer, cache, x_list, anchors, cfg, device, epoch):
    raise NotImplementedError('Pending release.')

def _distribution_summary(values):
    raise NotImplementedError('Pending release.')

@torch.no_grad()
def compute_reliability_diagnostics(cache, cfg, n_clusters):
    raise NotImplementedError('Pending release.')

@torch.no_grad()
def evaluate_from_cache(cache, data, cfg):
    raise NotImplementedError('Pending release.')

@torch.no_grad()
def compute_oracle_entity_diagnostic(cache, data, cfg):
    raise NotImplementedError('Pending release.')

def print_header(cfg, device, data):
    raise NotImplementedError('Pending release.')

def main_train(cfg):
    raise NotImplementedError('Pending release.')
