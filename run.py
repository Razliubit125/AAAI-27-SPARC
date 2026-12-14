"""SPARC run interfaces."""
import argparse
import sys
DATASET_ALIASES = {'handwritten': 'handwritten', 'hw': 'handwritten', 'bdgp': 'bdgp', 'scene15': 'scene15', 'scene-15': 'scene15', '100leaves': '100leaves', 'leaves': '100leaves', 'bbc': 'bbc', 'bbcsports': 'bbc', 'caltech101': 'caltech101', 'caltech-101': 'caltech101', 'caltech': 'caltech101', 'reuters': 'reuters_dim10', 'reuters_dim10': 'reuters_dim10', 'reuters-dim10': 'reuters_dim10', 'prokaryotic': 'prokaryotic', 'prok': 'prokaryotic', 'yale': 'yale', 'yale_mtv': 'yale', 'yale-mtv': 'yale'}

def parse_args():
    parser = argparse.ArgumentParser(description='SPARC: Incomplete and Partially Aligned Multi-View Clustering')
    parser.add_argument('--dataset', type=str, default='scene15', help='Dataset name')
    parser.add_argument('--config_dir', type=str, default='configs', help='Configuration directory')
    parser.add_argument('--data_dir', type=str, default=None, help='Directory containing dataset .mat files')
    parser.add_argument('--output_root', type=str, default=None, help='Output directory')
    parser.add_argument('--align_rate', type=float, default=None, help='Proportion of anchors with known correspondences')
    parser.add_argument('--complete_rate', type=float, default=None, help='Proportion of complete non-anchor entities')
    parser.add_argument('--missing_mode', type=str, choices=['fixed', 'random'], default=None)
    parser.add_argument('--missing_views', type=int, default=None, help='Number of removed views in fixed missing mode')
    parser.add_argument('--random_missing_min', type=int, default=None)
    parser.add_argument('--random_missing_max', type=int, default=None)
    parser.add_argument('--seed', type=int, default=None)
    parser.add_argument('--epochs', type=int, default=None)
    parser.add_argument('--batch_size', type=int, default=None)
    parser.add_argument('--lr', type=float, default=None)
    parser.add_argument('--weight_decay', type=float, default=None)
    parser.add_argument('--device', type=str, default=None)
    parser.add_argument('--gpu_id', type=int, default=None)
    parser.add_argument('--e_step_interval', type=int, default=None)
    parser.add_argument('--warmup_epochs', type=int, default=None)
    parser.add_argument('--freeze_proto_epochs', type=int, default=None)
    parser.add_argument('--proto_update_interval', type=int, default=None)
    parser.add_argument('--latent_dim', type=int, default=None)
    parser.add_argument('--tau', type=float, default=None)
    parser.add_argument('--tau_r', type=float, default=None)
    parser.add_argument('--topk', type=int, default=None)
    parser.add_argument('--lambda_align', type=float, default=None)
    parser.add_argument('--lambda_geo', type=float, default=None)
    parser.add_argument('--proto_momentum', type=float, default=None)
    parser.add_argument('--reliability_threshold', type=float, default=None, help='Minimum observation reliability for prototype refinement')
    parser.add_argument('--reliability_power', type=float, default=None)
    parser.add_argument('--anchor_refinement_weight', type=float, default=None)
    parser.add_argument('--prototype_sep_weight', type=float, default=None)
    parser.add_argument('--prototype_margin', type=float, default=None)
    parser.add_argument('--no_visualize', action='store_true', help='Disable visualization')
    parser.add_argument('--list', action='store_true', help='List available datasets')
    return parser.parse_args()

def load_config(args):
    raise NotImplementedError('Pending release.')

def validate_config(cfg):
    raise NotImplementedError('Pending release.')

def main():
    args = parse_args()
    if args.list:
        print('Available dataset interfaces:')
        for name in sorted(set(DATASET_ALIASES.values())):
            print(f'  - {name}')
        return 0
    print('The complete code will be made available when the paper is publicly released.\nFor further requests, please contact Yu Shao: python@mail.dlut.edu.cn', file=sys.stderr)
    return 2
if __name__ == '__main__':
    raise SystemExit(main())
