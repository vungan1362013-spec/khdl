import os
from datetime import datetime
from flask import Flask, render_template, redirect, url_for, flash, send_from_directory
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

app = Flask(__name__)
app.secret_key = 'khdl_secret_key'

DATA_FILE = 'Financial Statement Anomaly Dataset.csv'
REPORT_FILE = 'Financial_Analysis_Report.txt'
IMAGE_DIR = os.path.join('static', 'images')

if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR, exist_ok=True)

sns.set_palette('husl')
plt.style.use('seaborn-v0_8-darkgrid')


def load_data():
    return pd.read_csv(DATA_FILE)


def compute_summary(df):
    status_counts = df['Financial_Status'].value_counts().to_dict()
    status_pct = (df['Financial_Status'].value_counts(normalize=True) * 100).round(1).to_dict()
    total = len(df)
    return {
        'total': total,
        'status_counts': status_counts,
        'status_pct': status_pct,
        'columns': list(df.columns),
        'numeric_columns': list(df.select_dtypes(include=[np.number]).columns),
    }


def compute_descriptive_stats(df):
    numeric = df.select_dtypes(include=[np.number])
    stats = numeric.describe().round(4)
    return stats.to_dict()


def compute_correlations(df, top_n=10):
    numeric = df.select_dtypes(include=[np.number])
    corr = numeric.corr()
    pairs = []
    columns = corr.columns
    for i in range(len(columns)):
        for j in range(i + 1, len(columns)):
            a = columns[i]
            b = columns[j]
            pairs.append({'x': a, 'y': b, 'value': corr.at[a, b]})
    pairs.sort(key=lambda item: abs(item['value']), reverse=True)
    return pairs[:top_n]


def compute_anomaly_insights(df):
    anomalies = df[df['Financial_Status'] == 'Anomaly']
    normals = df[df['Financial_Status'] == 'Normal']
    high_risk = df[df['Financial_Status'] == 'High Risk']
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    anomaly_mean = anomalies[numeric_cols].mean()
    normal_mean = normals[numeric_cols].mean()
    diff = (anomaly_mean - normal_mean).abs()
    top_diff = diff.sort_values(ascending=False).head(8)
    comparisons = []
    for col in top_diff.index:
        normal_val = normal_mean[col]
        anomaly_val = anomaly_mean[col]
        pct = (top_diff[col] / abs(normal_val) * 100) if normal_val != 0 else 0
        comparisons.append({
            'feature': col,
            'anomaly': round(anomaly_val, 4),
            'normal': round(normal_val, 4),
            'pct_diff': round(pct, 1),
        })
    return {
        'counts': {
            'Normal': len(normals),
            'Anomaly': len(anomalies),
            'High Risk': len(high_risk),
        },
        'comparisons': comparisons,
    }


def save_charts(df):
    status_counts = df['Financial_Status'].value_counts()
    colors = ['#FF6B6B', '#FFA500', '#4ECDC4']
    chart_files = []

    # Overview chart
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Financial Statement Anomaly Dataset - Dashboard', fontsize=16, fontweight='bold')
    axes[0, 0].pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
    axes[0, 0].set_title('Phân phối trạng thái tài chính')
    axes[0, 1].bar(status_counts.index, status_counts.values, color=colors, edgecolor='black')
    axes[0, 1].set_title('Số lượng theo trạng thái')
    axes[0, 1].set_ylabel('Số lượng')
    axes[0, 1].grid(axis='y', alpha=0.3)
    df.boxplot(column='Return_on_Assets', by='Financial_Status', ax=axes[1, 0])
    axes[1, 0].set_title('Return on Assets theo trạng thái')
    axes[1, 1].remove()
    fig.tight_layout()
    overview_path = os.path.join(IMAGE_DIR, 'overview.png')
    fig.savefig(overview_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    chart_files.append('overview.png')

    # Correlation matrix
    fig, ax = plt.subplots(figsize=(10, 8))
    corr = df.select_dtypes(include=[np.number]).corr()
    sns.heatmap(corr, cmap='coolwarm', center=0, square=True, linewidths=0.5, cbar_kws={'shrink': 0.8}, ax=ax)
    ax.set_title('Ma trận tương quan')
    correlation_path = os.path.join(IMAGE_DIR, 'correlation.png')
    fig.tight_layout()
    fig.savefig(correlation_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    chart_files.append('correlation.png')

    # Distribution chart
    key_cols = ['Revenue', 'Net_Income', 'Return_on_Assets', 'Return_on_Equity', 'Debt_to_Equity', 'Current_Ratio']
    fig, axes = plt.subplots(2, 3, figsize=(15, 8))
    for idx, col in enumerate(key_cols):
        ax = axes[idx // 3, idx % 3]
        ax.hist(df[col], bins=30, color='steelblue', edgecolor='black', alpha=0.7)
        ax.set_title(col)
        ax.grid(axis='y', alpha=0.3)
    fig.tight_layout()
    distribution_path = os.path.join(IMAGE_DIR, 'distribution.png')
    fig.savefig(distribution_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    chart_files.append('distribution.png')

    # Anomaly comparison
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    comparison_cols = ['Return_on_Assets', 'Return_on_Equity', 'Current_Ratio', 'Debt_to_Equity']
    for idx, col in enumerate(comparison_cols):
        ax = axes[idx // 2, idx % 2]
        anomaly_data = df[df['Financial_Status'] == 'Anomaly'][col]
        normal_data = df[df['Financial_Status'] == 'Normal'][col]
        ax.hist(anomaly_data, bins=20, alpha=0.6, label='Anomaly', color='red', edgecolor='black')
        ax.hist(normal_data, bins=20, alpha=0.6, label='Normal', color='green', edgecolor='black')
        ax.set_title(col)
        ax.legend()
        ax.grid(axis='y', alpha=0.3)
    fig.tight_layout()
    anomaly_path = os.path.join(IMAGE_DIR, 'anomaly_comparison.png')
    fig.savefig(anomaly_path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    chart_files.append('anomaly_comparison.png')

    return chart_files


def save_report(summary, correlations, anomaly_insights):
    lines = []
    lines.append('=' * 80)
    lines.append('BÁO CÁO QUẢN LÝ DỮ LIỆU TÀI CHÍNH')
    lines.append('=' * 80)
    lines.append(f'Ngày tạo: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
    lines.append('')
    lines.append('Tổng quan:')
    lines.append(f"- Tổng số bản ghi: {summary['total']}")
    for status, count in summary['status_counts'].items():
        lines.append(f"- {status}: {count} ({summary['status_pct'][status]}%)")
    lines.append('')
    lines.append('Top tương quan:')
    for item in correlations:
        lines.append(f"- {item['x']} <-> {item['y']}: {item['value']:.4f}")
    lines.append('')
    lines.append('Phân tích Anomaly so với Normal:')
    for item in anomaly_insights['comparisons']:
        lines.append(f"- {item['feature']}: Anomaly={item['anomaly']}, Normal={item['normal']}, Khác biệt={item['pct_diff']}%")
    lines.append('')
    lines.append('Kết luận:')
    lines.append(f"- Anomaly: {anomaly_insights['counts']['Anomaly']}")
    lines.append(f"- High Risk: {anomaly_insights['counts']['High Risk']}")
    lines.append(f"- Normal: {anomaly_insights['counts']['Normal']}")
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    return '\n'.join(lines)


def run_analysis():
    df = load_data()
    summary = compute_summary(df)
    correlations = compute_correlations(df)
    anomaly_insights = compute_anomaly_insights(df)
    chart_files = save_charts(df)
    report_text = save_report(summary, correlations, anomaly_insights)
    return {
        'summary': summary,
        'correlations': correlations,
        'anomaly_insights': anomaly_insights,
        'charts': chart_files,
        'report_text': report_text,
        'last_updated': datetime.fromtimestamp(os.path.getmtime(REPORT_FILE)).strftime('%Y-%m-%d %H:%M:%S') if os.path.exists(REPORT_FILE) else None,
    }


@app.route('/')
def index():
    df = load_data()
    summary = compute_summary(df)
    correlations = compute_correlations(df)
    anomaly_insights = compute_anomaly_insights(df)
    latest_report = None
    if os.path.exists(REPORT_FILE):
        latest_report = datetime.fromtimestamp(os.path.getmtime(REPORT_FILE)).strftime('%Y-%m-%d %H:%M:%S')
    return render_template('index.html',
                           summary=summary,
                           correlations=correlations,
                           anomaly_insights=anomaly_insights,
                           latest_report=latest_report)


@app.route('/charts')
def charts():
    files = sorted(os.listdir(IMAGE_DIR))
    return render_template('charts.html', images=files)


@app.route('/report')
def report():
    text = ''
    if os.path.exists(REPORT_FILE):
        with open(REPORT_FILE, 'r', encoding='utf-8') as f:
            text = f.read()
    return render_template('report.html', report_text=text)


@app.route('/data')
def data_page():
    df = load_data()
    head = df.head(20).to_dict(orient='records')
    columns = df.columns.tolist()
    return render_template('data.html', head=head, columns=columns)


@app.route('/run-analysis')
def run_analysis_route():
    run_analysis()
    flash('Đã tái tạo toàn bộ báo cáo và biểu đồ thành công.', 'success')
    return redirect(url_for('index'))


@app.route('/download/report')
def download_report():
    if os.path.exists(REPORT_FILE):
        return send_from_directory(os.getcwd(), REPORT_FILE, as_attachment=True)
    return redirect(url_for('report'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
