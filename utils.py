"""SPARC utils interfaces."""
import os
import sys
import csv
import json
import random
from copy import deepcopy
from datetime import datetime
from types import SimpleNamespace
import numpy as np
import torch
import yaml
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score, f1_score

def ensure_dir(path):
    raise NotImplementedError('Pending release.')

def get_timestamp():
    raise NotImplementedError('Pending release.')

def set_seed(seed):
    raise NotImplementedError('Pending release.')

def load_yaml(path):
    raise NotImplementedError('Pending release.')

def save_yaml(data, path):
    raise NotImplementedError('Pending release.')

def save_json(data, path):
    raise NotImplementedError('Pending release.')

def merge_dict(base, update):
    raise NotImplementedError('Pending release.')

def dict_to_namespace(d):
    raise NotImplementedError('Pending release.')

def to_plain_dict(obj):
    raise NotImplementedError('Pending release.')

def apply_overrides(config, overrides):
    raise NotImplementedError('Pending release.')

def build_output_dir(cfg):
    raise NotImplementedError('Pending release.')

class Logger:

    def __init__(self, log_path):
        raise NotImplementedError('Pending release.')

    def write(self, message):
        raise NotImplementedError('Pending release.')

    def flush(self):
        raise NotImplementedError('Pending release.')

    def close(self):
        raise NotImplementedError('Pending release.')

class AverageMeter:

    def __init__(self):
        raise NotImplementedError('Pending release.')

    def reset(self):
        raise NotImplementedError('Pending release.')

    def update(self, value, n=1):
        raise NotImplementedError('Pending release.')

def init_csv(path, fieldnames):
    raise NotImplementedError('Pending release.')

def append_csv(path, row, fieldnames):
    raise NotImplementedError('Pending release.')

def align_cluster_labels(y_true, y_pred):
    raise NotImplementedError('Pending release.')

def clustering_accuracy(y_true, y_pred):
    raise NotImplementedError('Pending release.')

def compute_metrics(y_true, y_pred):
    raise NotImplementedError('Pending release.')

def save_checkpoint(model, optimizer, epoch, path, metrics=None, config=None, extra=None):
    raise NotImplementedError('Pending release.')

def load_checkpoint(model, path, optimizer=None, device='cpu'):
    raise NotImplementedError('Pending release.')

def format_metrics(prefix, metrics):
    raise NotImplementedError('Pending release.')
