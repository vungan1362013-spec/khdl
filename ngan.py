import os
import sys
import subprocess

# --- GIAI ĐOẠN 1: TỰ ĐỘNG THIẾT LẬP MÔI TRƯỜNG ---
def install_requirements():
    """Tự động cài đặt các thư viện cần thiết nếu chưa có"""
    libraries = ['pandas', 'matplotlib', 'seaborn']
    for lib in libraries:
        try:
            __import__(lib)
        except ImportError:
            print(f"[*] Đang cài đặt thư viện: {lib}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

install_requirements()

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- GIAI ĐOẠN 2: PHÂN TÍCH TÀI CHÍNH CHUYÊN NGHIỆP ---
def run_financial_analysis(csv_file):
    if not os.path.exists(csv_file):
        print(f"[!] Lỗi: Không tìm thấy file {csv_file}")
        return

    # Nạp dữ liệu
    df = pd.read_csv(csv_file)
    print(f"[*] Đã nạp thành công {len(df)} dòng dữ liệu.")

    # Cấu hình giao diện biểu đồ
    sns.set_theme(style="whitegrid")
    plt.rcParams['figure.figsize'] = (16, 8)
    
    # Tạo Dashboard gồm 2 phần
    fig, (ax1, ax2) = plt.subplots(1, 2)

    # Biểu đồ 1: Boxplot kiểm tra biến động lợi nhuận (Net Income)
    sns.boxplot(data=df, x='Financial_Status', y='Net_Income', palette='coolwarm', ax=ax1)
    ax1.set_title('Phân bổ Lợi nhuận ròng theo Nhóm tài chính', fontsize=14)

    # Biểu đồ 2: Scatter plot kiểm tra sự bất thường (Revenue vs Assets)
    sns.scatterplot(data=df, x='Total_Assets', y='Revenue', hue='Financial_Status', alpha=0.5, ax=ax2)
    ax2.set_title('Tương quan Tài sản & Doanh thu', fontsize=14)

    plt.tight_layout()

    # --- GIAI ĐOẠN 3: XUẤT KẾT QUẢ ---
    output_file = "financial_summary_report.png"
    plt.savefig(output_file, dpi=300)
    print(f"[*] Báo cáo hình ảnh đã được tạo: {output_file}")
    
    # Cố gắng mở cửa sổ hiển thị (nếu VS Code hỗ trợ)
    try:
        plt.show()
    except Exception:
        print("[!] Không thể mở cửa sổ hiển thị trực tiếp. Hãy xem file ảnh trong thư mục.")

if __name__ == "__main__":
    DATA_PATH = 'Financial Statement Anomaly Dataset.csv'
    run_financial_analysis(DATA_PATH)
    