"""
Financial Statement Anomaly Dataset Analysis
=============================================
Script phân tích chi tiết bộ dữ liệu bất thường trong báo cáo tài chính
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Sử dụng backend không cần GUI
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

# Thiết lập style cho các biểu đồ
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class FinancialAnomalyAnalyzer:
    """Lớp phân tích bất thường trong báo cáo tài chính"""
    
    def __init__(self, data_path):
        """Khởi tạo analyzer với đường dẫn tệp dữ liệu"""
        self.data = None
        self.data_path = data_path
        self.report_lines = []
        self.load_data()
    
    def load_data(self):
        """Đọc dữ liệu từ file CSV"""
        try:
            self.data = pd.read_csv(self.data_path)
            print(f"✓ Dữ liệu đã được tải thành công: {len(self.data)} hàng")
            print(f"✓ Số cột: {len(self.data.columns)}\n")
        except Exception as e:
            print(f"✗ Lỗi khi tải dữ liệu: {e}")
            return False
        return True
    
    def basic_statistics(self):
        """Thống kê cơ bản về dữ liệu"""
        print("="*80)
        print("1. THỐNG KÊ CƠ BẢN")
        print("="*80)
        
        print("\n📊 Kích thước dữ liệu:")
        print(f"   - Số dòng: {self.data.shape[0]}")
        print(f"   - Số cột: {self.data.shape[1]}")
        
        print("\n📋 Tên các cột:")
        for i, col in enumerate(self.data.columns, 1):
            print(f"   {i}. {col}")
        
        print("\n📈 Kiểu dữ liệu:")
        print(self.data.dtypes)
        
        print("\n❌ Giá trị thiếu:")
        missing = self.data.isnull().sum()
        if missing.sum() == 0:
            print("   Không có giá trị thiếu")
        else:
            print(missing)
        
        self.report_lines.append("1. THỐNG KÊ CƠ BẢN")
        self.report_lines.append(f"   - Số dòng: {self.data.shape[0]}")
        self.report_lines.append(f"   - Số cột: {self.data.shape[1]}")
        self.report_lines.append(f"   - Giá trị thiếu: {missing.sum()}\n")
    
    def financial_status_analysis(self):
        """Phân tích trạng thái tài chính"""
        print("\n" + "="*80)
        print("2. PHÂN TÍCH TRẠNG THÁI TÀI CHÍNH")
        print("="*80)
        
        status_counts = self.data['Financial_Status'].value_counts()
        status_pct = self.data['Financial_Status'].value_counts(normalize=True) * 100
        
        print("\n📊 Phân phối trạng thái tài chính:")
        for status in status_counts.index:
            count = status_counts[status]
            pct = status_pct[status]
            print(f"   {status:12s}: {count:3d} ({pct:5.1f}%)")
        
        self.report_lines.append("2. PHÂN TÍCH TRẠNG THÁI TÀI CHÍNH")
        self.report_lines.append("   Phân phối trạng thái:")
        for status in status_counts.index:
            count = status_counts[status]
            pct = status_pct[status]
            self.report_lines.append(f"   - {status}: {count} ({pct:.1f}%)")
        self.report_lines.append("")
    
    def descriptive_statistics(self):
        """Thống kê mô tả chi tiết"""
        print("\n" + "="*80)
        print("3. THỐNG KÊ MÔ TẢ CHI TIẾT")
        print("="*80)
        
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        stats_df = self.data[numeric_cols].describe()
        
        print("\n" + stats_df.to_string())
        
        self.report_lines.append("3. THỐNG KÊ MÔ TẢ CHI TIẾT")
        self.report_lines.append(stats_df.to_string())
        self.report_lines.append("")
    
    def correlation_analysis(self):
        """Phân tích tương quan giữa các biến"""
        print("\n" + "="*80)
        print("4. PHÂN TÍCH TƯƠNG QUAN")
        print("="*80)
        
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        correlation_matrix = self.data[numeric_cols].corr()
        
        # Tìm các tương quan cao nhất (khác đường chéo)
        print("\n🔗 Top 10 tương quan cao nhất:")
        
        # Lấy các cặp tương quan
        corr_pairs = []
        for i in range(len(correlation_matrix.columns)):
            for j in range(i+1, len(correlation_matrix.columns)):
                corr_pairs.append((
                    correlation_matrix.columns[i],
                    correlation_matrix.columns[j],
                    correlation_matrix.iloc[i, j]
                ))
        
        corr_pairs_sorted = sorted(corr_pairs, key=lambda x: abs(x[2]), reverse=True)
        
        for idx, (col1, col2, corr_val) in enumerate(corr_pairs_sorted[:10], 1):
            print(f"   {idx:2d}. {col1:25s} <-> {col2:25s}: {corr_val:7.4f}")
        
        self.report_lines.append("4. PHÂN TÍCH TƯƠNG QUAN")
        self.report_lines.append("Top 10 tương quan cao nhất:")
        for idx, (col1, col2, corr_val) in enumerate(corr_pairs_sorted[:10], 1):
            self.report_lines.append(f"   {idx}. {col1} <-> {col2}: {corr_val:.4f}")
        self.report_lines.append("")
        
        return correlation_matrix
    
    def group_analysis(self):
        """Phân tích theo nhóm trạng thái tài chính"""
        print("\n" + "="*80)
        print("5. PHÂN TÍCH THEO NHÓM TRẠNG THÁI TÀI CHÍNH")
        print("="*80)
        
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        
        for status in self.data['Financial_Status'].unique():
            subset = self.data[self.data['Financial_Status'] == status][numeric_cols]
            print(f"\n📊 {status}:")
            print(f"   Trung bình (Mean):")
            means = subset.mean()
            for col in numeric_cols[:5]:  # Hiển thị 5 cột đầu tiên
                print(f"      {col:25s}: {means[col]:8.4f}")
            print(f"      ...")
        
        self.report_lines.append("5. PHÂN TÍCH THEO NHÓM TRẠNG THÁI TÀI CHÍNH")
        for status in self.data['Financial_Status'].unique():
            subset = self.data[self.data['Financial_Status'] == status][numeric_cols]
            self.report_lines.append(f"\n{status}:")
            self.report_lines.append(f"   Trung bình: {subset.mean().to_dict()}")
        self.report_lines.append("")
    
    def anomaly_insights(self):
        """Phân tích chi tiết về các anomaly"""
        print("\n" + "="*80)
        print("6. PHÂN TÍCH CHI TIẾT VỀ CÁC ANOMALY")
        print("="*80)
        
        anomalies = self.data[self.data['Financial_Status'] == 'Anomaly']
        normals = self.data[self.data['Financial_Status'] == 'Normal']
        high_risk = self.data[self.data['Financial_Status'] == 'High Risk']
        
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        
        print(f"\n⚠️  Tổng số anomaly: {len(anomalies)}")
        print(f"   Anomaly: {len(anomalies)} ({len(anomalies)/len(self.data)*100:.1f}%)")
        print(f"   High Risk: {len(high_risk)} ({len(high_risk)/len(self.data)*100:.1f}%)")
        print(f"   Normal: {len(normals)} ({len(normals)/len(self.data)*100:.1f}%)")
        
        print("\n🔍 So sánh Anomaly vs Normal (các chỉ số khác nhau lớn nhất):")
        anomaly_mean = anomalies[numeric_cols].mean()
        normal_mean = normals[numeric_cols].mean()
        diff = (anomaly_mean - normal_mean).abs().sort_values(ascending=False)
        
        for idx, (col, diff_val) in enumerate(diff.head(8).items(), 1):
            anomaly_val = anomaly_mean[col]
            normal_val = normal_mean[col]
            pct_diff = (diff_val / abs(normal_val) * 100) if normal_val != 0 else 0
            print(f"   {idx}. {col:25s}: {pct_diff:6.1f}% khác biệt")
            print(f"      Anomaly: {anomaly_val:8.4f}, Normal: {normal_val:8.4f}")
        
        self.report_lines.append("6. PHÂN TÍCH CHI TIẾT VỀ CÁC ANOMALY")
        self.report_lines.append(f"   Anomaly: {len(anomalies)} ({len(anomalies)/len(self.data)*100:.1f}%)")
        self.report_lines.append(f"   High Risk: {len(high_risk)} ({len(high_risk)/len(self.data)*100:.1f}%)")
        self.report_lines.append(f"   Normal: {len(normals)} ({len(normals)/len(self.data)*100:.1f}%)")
        self.report_lines.append("")
    
    def create_visualizations(self):
        """Tạo các biểu đồ phân tích"""
        print("\n" + "="*80)
        print("7. TẠO CÁC BIỂU ĐỒ")
        print("="*80)
        
        # 1. Biểu đồ phân phối trạng thái tài chính
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Financial Statement Anomaly Dataset - Phân tích Toàn Diện', 
                     fontsize=16, fontweight='bold', y=0.995)
        
        # Biểu đồ 1: Phân phối trạng thái
        status_counts = self.data['Financial_Status'].value_counts()
        colors = ['#FF6B6B', '#FFA500', '#4ECDC4']
        axes[0, 0].pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%',
                       colors=colors, startangle=90, textprops={'fontsize': 10})
        axes[0, 0].set_title('Phân Phối Trạng Thái Tài Chính', fontweight='bold')
        
        # Biểu đồ 2: Biểu đồ cột trạng thái
        axes[0, 1].bar(status_counts.index, status_counts.values, color=colors, edgecolor='black', linewidth=1.5)
        axes[0, 1].set_title('Số Lượng Theo Trạng Thái', fontweight='bold')
        axes[0, 1].set_ylabel('Số lượng')
        axes[0, 1].grid(axis='y', alpha=0.3)
        
        # Biểu đồ 3: Phân phối Return_on_Assets theo trạng thái
        self.data.boxplot(column='Return_on_Assets', by='Financial_Status', ax=axes[1, 0])
        axes[1, 0].set_title('Return on Assets Theo Trạng Thái', fontweight='bold')
        axes[1, 0].set_xlabel('Trạng Thái Tài Chính')
        axes[1, 0].set_ylabel('Return on Assets')
        plt.sca(axes[1, 0])
        plt.xticks(rotation=0)
        
        # Biểu đồ 4: Phân phối Debt_to_Equity theo trạng thái
        self.data.boxplot(column='Debt_to_Equity', by='Financial_Status', ax=axes[1, 1])
        axes[1, 1].set_title('Debt to Equity Theo Trạng Thái', fontweight='bold')
        axes[1, 1].set_xlabel('Trạng Thái Tài Chính')
        axes[1, 1].set_ylabel('Debt to Equity')
        plt.sca(axes[1, 1])
        plt.xticks(rotation=0)
        
        plt.tight_layout()
        plt.savefig('Financial_Analysis_1.png', dpi=300, bbox_inches='tight')
        print("   ✓ Lưu biểu đồ 1: Financial_Analysis_1.png")
        plt.close()
        
        # 2. Ma trận tương quan
        fig, ax = plt.subplots(figsize=(12, 10))
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        correlation_matrix = self.data[numeric_cols].corr()
        
        sns.heatmap(correlation_matrix, annot=False, cmap='coolwarm', center=0, 
                    square=True, linewidths=0.5, cbar_kws={"shrink": 0.8}, ax=ax)
        ax.set_title('Ma Trận Tương Quan Các Biến', fontweight='bold', fontsize=14)
        plt.tight_layout()
        plt.savefig('Correlation_Matrix.png', dpi=300, bbox_inches='tight')
        print("   ✓ Lưu biểu đồ 2: Correlation_Matrix.png")
        plt.close()
        
        # 3. Phân phối các biến chính
        fig, axes = plt.subplots(2, 3, figsize=(15, 8))
        fig.suptitle('Phân Phối Các Chỉ Số Tài Chính Chính', fontsize=14, fontweight='bold')
        
        key_columns = ['Revenue', 'Net_Income', 'Return_on_Assets', 
                       'Return_on_Equity', 'Debt_to_Equity', 'Current_Ratio']
        
        for idx, col in enumerate(key_columns):
            ax = axes[idx // 3, idx % 3]
            ax.hist(self.data[col], bins=30, color='steelblue', edgecolor='black', alpha=0.7)
            ax.set_title(f'Phân Phối {col}', fontweight='bold')
            ax.set_ylabel('Tần suất')
            ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('Distribution_Analysis.png', dpi=300, bbox_inches='tight')
        print("   ✓ Lưu biểu đồ 3: Distribution_Analysis.png")
        plt.close()
        
        # 4. Biểu đồ so sánh Anomaly vs Normal
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('So Sánh Anomaly vs Normal', fontsize=14, fontweight='bold')
        
        comparison_cols = ['Return_on_Assets', 'Return_on_Equity', 'Current_Ratio', 'Debt_to_Equity']
        
        for idx, col in enumerate(comparison_cols):
            ax = axes[idx // 2, idx % 2]
            
            anomaly_data = self.data[self.data['Financial_Status'] == 'Anomaly'][col]
            normal_data = self.data[self.data['Financial_Status'] == 'Normal'][col]
            
            ax.hist(anomaly_data, bins=20, alpha=0.6, label='Anomaly', color='red', edgecolor='black')
            ax.hist(normal_data, bins=20, alpha=0.6, label='Normal', color='green', edgecolor='black')
            ax.set_title(f'Phân Phối {col}', fontweight='bold')
            ax.set_ylabel('Tần suất')
            ax.legend()
            ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('Anomaly_Comparison.png', dpi=300, bbox_inches='tight')
        print("   ✓ Lưu biểu đồ 4: Anomaly_Comparison.png")
        plt.close()
        
        self.report_lines.append("7. CÁC BIỂU ĐỒ ĐÃ TẠO")
        self.report_lines.append("   - Financial_Analysis_1.png")
        self.report_lines.append("   - Correlation_Matrix.png")
        self.report_lines.append("   - Distribution_Analysis.png")
        self.report_lines.append("   - Anomaly_Comparison.png\n")
    
    def generate_report(self):
        """Tạo báo cáo toàn diện"""
        print("\n" + "="*80)
        print("8. TẠO BÁO CÁO")
        print("="*80)
        
        report_path = 'Financial_Analysis_Report.txt'
        
        report_content = [
            "="*80,
            "BÁO CÁO PHÂN TÍCH BỘ DỮ LIỆU BẤT THƯỜNG TRONG BÁO CÁO TÀI CHÍNH",
            "="*80,
            f"Ngày tạo báo cáo: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Ngôn ngữ: Tiếng Việt",
            "",
            "TÓMSÁT ĐIỂM CHÍNH:",
            "-" * 80,
        ]
        
        # Tóm tắt điểm chính
        status_counts = self.data['Financial_Status'].value_counts()
        total_records = len(self.data)
        
        report_content.append(f"• Tổng số bản ghi: {total_records}")
        report_content.append(f"• Trạng thái Normal: {status_counts.get('Normal', 0)} ({status_counts.get('Normal', 0)/total_records*100:.1f}%)")
        report_content.append(f"• Trạng thái High Risk: {status_counts.get('High Risk', 0)} ({status_counts.get('High Risk', 0)/total_records*100:.1f}%)")
        report_content.append(f"• Trạng thái Anomaly: {status_counts.get('Anomaly', 0)} ({status_counts.get('Anomaly', 0)/total_records*100:.1f}%)")
        report_content.append("")
        report_content.extend(self.report_lines)
        
        report_content.extend([
            "",
            "="*80,
            "KẾT LUẬN VÀ KHUYẾN NGHỊ",
            "="*80,
            "",
            "1. PHÁT HIỆN BẤT THƯỜNG:",
            f"   - Đã phát hiện {status_counts.get('Anomaly', 0)} bản ghi bất thường ({status_counts.get('Anomaly', 0)/total_records*100:.1f}%)",
            f"   - {status_counts.get('High Risk', 0)} bản ghi có rủi ro cao",
            "",
            "2. KHUYẾN NGHỊ HÀNH ĐỘNG:",
            "   - Tiến hành kiểm tra chi tiết các bản ghi được đánh dấu là Anomaly",
            "   - Phân tích nguyên nhân dẫn đến các chỉ số bất thường",
            "   - Xây dựng quy trình kiểm soát chất lượng dữ liệu",
            "   - Cập nhật mô hình phân tích dự phòng",
            "",
            "3. HƯỚNG PHÁT TRIỂN TIẾP:",
            "   - Ứng dụng máy học để phân loại tự động",
            "   - Xây dựng hệ thống cảnh báo sớm",
            "   - Tích hợp dữ liệu bên ngoài để tăng độ chính xác",
            "",
            "="*80,
        ])
        
        try:
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(report_content))
            print(f"   ✓ Báo cáo đã được lưu: {report_path}")
        except Exception as e:
            print(f"   ✗ Lỗi khi lưu báo cáo: {e}")
    
    def run_full_analysis(self):
        """Thực hiện phân tích hoàn chỉnh"""
        print("\n" + "🚀 "*40)
        print("KHỞI ĐỘNG PHÂN TÍCH BỘ DỮ LIỆU TÀI CHÍNH")
        print("🚀 "*40 + "\n")
        
        self.basic_statistics()
        self.financial_status_analysis()
        self.descriptive_statistics()
        self.correlation_analysis()
        self.group_analysis()
        self.anomaly_insights()
        self.create_visualizations()
        self.generate_report()
        
        print("\n" + "✓ "*40)
        print("PHÂN TÍCH HOÀN THÀNH!")
        print("✓ "*40)
        print("\n📁 Các tệp đã tạo:")
        print("   1. Financial_Analysis_1.png - Biểu đồ phân tích tổng quan")
        print("   2. Correlation_Matrix.png - Ma trận tương quan")
        print("   3. Distribution_Analysis.png - Phân phối các chỉ số")
        print("   4. Anomaly_Comparison.png - So sánh Anomaly vs Normal")
        print("   5. Financial_Analysis_Report.txt - Báo cáo chi tiết")


def main():
    """Hàm chính"""
    # Đường dẫn tệp dữ liệu
    data_file = 'Financial Statement Anomaly Dataset.csv'
    
    # Khởi tạo analyzer
    analyzer = FinancialAnomalyAnalyzer(data_file)
    
    # Thực hiện phân tích hoàn chỉnh
    if analyzer.data is not None:
        analyzer.run_full_analysis()
    else:
        print("Không thể tải dữ liệu. Vui lòng kiểm tra đường dẫn tệp.")


if __name__ == "__main__":
    main()
import os
from dotenv import load_dotenv
from google import genai

# 1. Nạp API key bí mật từ file .env vào hệ thống
load_dotenv()

# 2. Khởi tạo kết nối với Gemini AI (Tự động nhận diện biến GEMINI_API_KEY trong file .env)
client = genai.Client()

print("--- ĐANG GỬI YÊU CẦU ĐẾN GEMINI AI ---")

try:
    # 3. Thử đặt câu hỏi phân tích dữ liệu cho AI
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents='Hãy đóng vai chuyên gia Khoa học dữ liệu, giải thích ngắn gọn thế nào là dữ liệu bị Anomaly (bất thường) trong tài chính?'
    )
    
    # 4. In câu trả lời từ AI ra Terminal
    print("\n[Gemini AI phản hồi]:")
    print(response.text)

except Exception as e:
    print(f"\n Đã xảy ra lỗi: {e}")
    print("Mẹo: Hãy kiểm tra lại xem mã key trong file .env đã chính xác chưa nhé.")
    