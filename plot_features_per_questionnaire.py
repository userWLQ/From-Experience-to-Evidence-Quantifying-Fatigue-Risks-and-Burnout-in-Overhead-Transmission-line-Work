import matplotlib.pyplot as plt
import numpy as np
import os


prefixes = ['Mental Health', 'Occupational Psychology']

features = [
    ('age', 'Age', 'Age (years)', 'median'),
    ('degree', 'Degree', 'Degree Level', 'mean'),
    ('timeinpos', 'Time in Position', 'Years', 'median'),
    ('workstart', 'Work Experience', 'Years', 'median')
]


subplot_labels = ['A', 'B', 'C', 'D']


max_groups = 58

for prefix in prefixes:
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle(f'{prefix.capitalize()} questionnaire - high scorers (>130)', fontsize=18)

    axes_flat = axes.flatten()

    for idx, (suffix, title, ylabel, stat) in enumerate(features):
        ax = axes_flat[idx]
        filename = f'boxplot_{prefix}_{suffix}.txt'

       
        if not os.path.exists(filename):
            print(f"警告: 文件 {filename} 不存在，跳过")
            ax.set_title(f"{subplot_labels[idx]}: {title} (No data)", loc='left')
            continue

       
        data = np.loadtxt(filename)
        datasets = [data[i:i+10] for i in range(0, len(data), 10)][:max_groups]
        if not datasets:
            ax.set_title(f"{subplot_labels[idx]}: {title} (No groups)", loc='left')
            continue

        n_groups = len(datasets)
        if stat == 'median':
            line_vals = [np.median(g) for g in datasets]
            line_label = 'Median'
        else:
            line_vals = [np.mean(g) for g in datasets]
            line_label = 'Mean'

       
        bp = ax.boxplot(datasets, positions=range(1, n_groups+1), widths=0.6,
                        patch_artist=True, boxprops=dict(facecolor='lightblue'))
       
        ax.plot(range(1, n_groups+1), line_vals, marker='o', color='red', label=line_label)

        
        ax.set_title(f"{subplot_labels[idx]}: {title}", loc='left')
        ax.set_xlabel('Group (10 persons per group)')
        ax.set_ylabel(ylabel)
        tick_positions = range(1, n_groups+1, 5)
        ax.set_xticks(tick_positions)
        ax.legend()

    plt.tight_layout()
    output_filename = f'{prefix}_all_features.png'
    plt.savefig(output_filename, dpi=330, bbox_inches='tight')
    plt.close()
    print(f'{output_filename} has been saved.')

print("Finished!")